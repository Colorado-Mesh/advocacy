#!/usr/bin/env python3
"""Export a newsletter draft (markdown) to other formats. The markdown is the source.

  html     one standalone page (images embedded, readable on a phone, no scripts)
  epub     an e-book, one chapter per section
  discord  the issue split into messages under Discord's length limit, ready to paste
  blog     a Jekyll post for the blog (front matter + body), matching earlier posts

Plain text has its own tool (md-to-text.py) and the PDF is build-pdf.py.

Usage:
  ./export-formats.py issues/2026-11/draft.md                 # all four, next to the draft
  ./export-formats.py issues/2026-11/draft.md --only html epub
  ./export-formats.py issues/2026-11/draft.md --date 2026-12-05   # blog post date

Needs:  pip install markdown ebooklib
"""
import argparse, base64, datetime, html as H, mimetypes, os, re, uuid
import markdown

BRAND_DIRS = ("brand", os.path.join("..", "brand"))
SECTION_RE = re.compile(r"^## +(.*)$", re.M)
IMG_RE = re.compile(r"!\[([^\]]*)\]\(([^)\s]+)\)")
LINK_RE = re.compile(r"(?<!!)\[([^\]]+)\]\(([^)\s]+)\)")
BARE_URL_RE = re.compile(r"(?<![\(<\"'\[=])(https?://[^\s<>\)\]\"']+)")


def read_draft(path):
    t = open(path, encoding="utf-8").read()
    return re.sub(r"<!--.*?-->\s*", "", t, flags=re.S).strip() + "\n"


def meta(md):
    m = re.search(r"^# +(.*)$", md, re.M)
    title = m.group(1).strip() if m else "Colorado Mesh Monthly"
    mm = re.search(r"([A-Z][a-z]+) (\d{4})\s*$", title)
    month, year = (mm.group(1), mm.group(2)) if mm else ("", "")
    num = datetime.datetime.strptime(month, "%B").month if month else 0
    return title, month, year, num


def autolink(md):
    """Wrap bare URLs in <> so markdown links them (trailing punctuation stays outside)."""
    def f(m):
        u = m.group(1)
        tail = ""
        while u and u[-1] in ".,;:!?":
            tail = u[-1] + tail
            u = u[:-1]
        return f"<{u}>{tail}"
    return BARE_URL_RE.sub(f, md)


def to_html(md_text, toc=False):
    exts = ["sane_lists"] + (["toc"] if toc else [])
    cfg = {"toc": {"toc_depth": "2", "permalink": False}} if toc else {}
    mk = markdown.Markdown(extensions=exts, extension_configs=cfg, output_format="xhtml")
    body = mk.convert(autolink(md_text))
    return body, (getattr(mk, "toc_tokens", []) if toc else [])


def find_file(draft_dir, rel):
    for base in (draft_dir, os.getcwd()):
        p = os.path.join(base, rel)
        if os.path.exists(p):
            return p
    return None


def brand_logo(script_dir):
    for d in BRAND_DIRS:
        for n in ("logo_256.png", "logo_400.png"):
            p = os.path.normpath(os.path.join(script_dir, d, n))
            if os.path.exists(p):
                return p
    return None


def data_uri(path):
    mime = mimetypes.guess_type(path)[0] or "application/octet-stream"
    return f"data:{mime};base64," + base64.b64encode(open(path, "rb").read()).decode()


CSS = """
:root{--navy:#011033;--blue:#16538E;--green:#2f8f5b;--gold:#F2B138;--text:#1b2733;--dim:#4d6074}
*{box-sizing:border-box}
body{margin:0;background:#eef2f6;color:var(--text);font:17px/1.65 system-ui,-apple-system,"Segoe UI",Roboto,Helvetica,Arial,sans-serif}
a{color:#0a5cad}a:visited{color:#5a3fa0}a:hover{text-decoration-thickness:2px}
.skip{position:absolute;left:-999px}.skip:focus{left:8px;top:8px;background:#fff;padding:.5rem;z-index:9}
header.site{background:var(--navy);color:#fff;border-bottom:5px solid var(--green)}
header .in{max-width:48rem;margin:0 auto;padding:1.1rem 1rem;display:flex;gap:1rem;align-items:center}
header img{height:64px;width:auto;flex:none}
header h1{margin:0;font-size:1.55rem;line-height:1.2;color:#fff}
header p{margin:.15rem 0 0;color:#cfe0f2;font-size:.95rem}
main,nav.toc,footer{max-width:48rem;margin:0 auto;background:#fff;padding:1rem 1.25rem}
nav.toc{margin-top:1rem;border-radius:8px 8px 0 0;border-bottom:1px solid #dde5ee}
nav.toc h2{font-size:1rem;margin:.2rem 0 .4rem;color:var(--navy);border:0}
nav.toc ul{columns:2;margin:0;padding-left:1.1rem;font-size:.95rem}
main{padding-top:.5rem}
h2{color:var(--navy);border-bottom:3px solid var(--green);padding-bottom:.25rem;margin:2.2rem 0 .8rem;font-size:1.4rem}
blockquote{margin:1rem 0;padding:.7rem 1rem;background:#fff8e8;border-left:5px solid var(--gold);border-radius:0 6px 6px 0}
blockquote p{margin:.2rem 0}
li{margin:.5rem 0}ul{padding-left:1.25rem}
img{max-width:100%;height:auto;border-radius:6px}
img[alt^="QR code"]{width:190px;background:#fff;padding:6px;border:1px solid #ccd5df;display:block;margin:.6rem 0}
footer{border-radius:0 0 8px 8px;color:var(--dim);font-size:.9rem;margin-bottom:2rem;border-top:1px solid #dde5ee}
@media (max-width:560px){nav.toc ul{columns:1}header h1{font-size:1.3rem}}
@media print{body{background:#fff}header.site{border-bottom:2px solid #000;background:#fff;color:#000}header h1{color:#000}a{color:#000}nav.toc{display:none}}
"""


def embed_images(html_text, draft_dir):
    def f(m):
        src = m.group(1)
        p = None if re.match(r"^(https?:|data:)", src) else find_file(draft_dir, src)
        return f'src="{data_uri(p)}"' if p else m.group(0)
    return re.sub(r'src="([^"]+)"', f, html_text)


def build_html(md, draft_dir, script_dir):
    title, month, year, _ = meta(md)
    body_md = re.sub(r"^# .*\n", "", md, count=1, flags=re.M)
    intro = ""
    m = re.match(r"\s*((?:>.*\n?)+)", body_md)
    if m:
        intro = m.group(1)
        body_md = body_md[m.end():]
    body, tokens = to_html(body_md, toc=True)
    intro_html, _ = to_html(intro)
    nav = "".join(f'<li><a href="#{t["id"]}">{H.escape(t["name"])}</a></li>' for t in tokens)
    logo = brand_logo(script_dir)
    logo_html = f'<img src="{data_uri(logo)}" alt="Colorado Mesh logo">' if logo else ""
    desc = re.sub(r"<[^>]+>", "", intro_html).strip().replace("\n", " ")[:200]
    page = f"""<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{H.escape(title)}</title><meta name="description" content="{H.escape(desc)}">
<style>{CSS}</style></head><body>
<a class="skip" href="#content">Skip to the issue</a>
<header class="site"><div class="in">{logo_html}<div><h1>{H.escape(title)}</h1><p>The monthly newsletter of the Colorado mesh community</p></div></div></header>
<nav class="toc" aria-label="Sections"><h2>In this issue</h2><ul>{nav}</ul></nav>
<main id="content">{intro_html}{body}</main>
<footer>Colorado Mesh Monthly, {H.escape(month)} {H.escape(year)}. Plain text, e-book, and PDF versions are available alongside this page.</footer>
</body></html>
"""
    return embed_images(page, draft_dir)


# ---------------------------------------------------------------- EPUB
def build_epub(md, draft_dir, out):
    from ebooklib import epub
    title, month, year, num = meta(md)
    book = epub.EpubBook()
    book.set_identifier(str(uuid.uuid5(uuid.NAMESPACE_URL, f"coloradomesh.org/newsletter/{year}-{num:02d}")))
    book.set_title(title); book.set_language("en"); book.add_author("Colorado Mesh")
    book.add_metadata("DC", "description", "Monthly newsletter of the Colorado mesh community")
    css = epub.EpubItem(uid="style", file_name="style/style.css", media_type="text/css", content="""
body{font-family:serif;line-height:1.45}h1,h2{font-family:sans-serif;color:#011033}
h2{border-bottom:2px solid #2f8f5b;padding-bottom:.15em}blockquote{border-left:4px solid #F2B138;margin:1em 0;padding:.2em .8em}
img{max-width:100%;height:auto}img.qr{width:9em}li{margin:.4em 0}
""")
    book.add_item(css)
    images = {}

    def add_images(frag):
        def f(m):
            src = m.group(1)
            if re.match(r"^(https?:|data:)", src):
                return m.group(0)
            p = find_file(draft_dir, src)
            if not p:
                return m.group(0)
            name = "images/" + os.path.basename(p)
            if name not in images:
                it = epub.EpubItem(uid="img%d" % len(images), file_name=name,
                                   media_type=mimetypes.guess_type(p)[0] or "image/jpeg", content=open(p, "rb").read())
                book.add_item(it); images[name] = it
            return f'src="{name}"'
        out_ = re.sub(r'src="([^"]+)"', f, frag)
        return re.sub(r'<img ([^>]*alt="QR code[^>]*)/>', r'<img class="qr" \1/>', out_)

    parts = SECTION_RE.split(md)
    head, rest = parts[0], parts[1:]
    chapters = []
    first_html, _ = to_html(head)
    c0 = epub.EpubHtml(title="Welcome", file_name="intro.xhtml", lang="en")
    c0.content = add_images(first_html); c0.add_item(css); chapters.append(c0)
    for i in range(0, len(rest), 2):
        name, text = rest[i].strip(), rest[i + 1]
        frag, _ = to_html(f"## {name}\n{text}")
        c = epub.EpubHtml(title=name, file_name=f"sec{i // 2 + 1:02d}.xhtml", lang="en")
        c.content = add_images(frag); c.add_item(css); chapters.append(c)
    for c in chapters:
        book.add_item(c)
    book.toc = tuple(chapters)
    book.add_item(epub.EpubNcx()); book.add_item(epub.EpubNav())
    book.spine = ["nav"] + chapters
    epub.write_epub(out, book)
    return len(chapters), len(images)


# ---------------------------------------------------------------- Discord
LIMIT = 1850  # Discord's cap is 2000; leave room for the 'continued' label


def u16(s):
    return len(s.encode("utf-16-le")) // 2


def to_discord_text(md):
    notes = []

    def img(m):
        notes.append((m.group(1), m.group(2)))
        return f"*(attach image: {os.path.basename(m.group(2))})*"
    md = IMG_RE.sub(img, md)

    def link(m):
        text, url = m.group(1).strip(), m.group(2).strip()
        mc = re.match(r"^https://discord\.com/channels/\d+/(\d+)$", url)
        if text.startswith("#") and mc:
            return f"<#{mc.group(1)}>"
        return f"<{url}>" if text == url else f"{text} (<{url}>)"
    md = LINK_RE.sub(link, md)
    md = autolink(md)
    return md, notes


def split_message(text):
    if u16(text) <= LIMIT:
        return [text]
    out, cur = [], ""
    for line in text.split("\n"):
        pieces = [line]
        if u16(line) > LIMIT:  # a single long line: split at sentence ends, never inside <url>
            pieces, buf = [], ""
            for s in re.split(r"(?<=[.!?])\s+(?![^<]*>)", line):
                if u16(buf + " " + s) > LIMIT and buf:
                    pieces.append(buf); buf = s
                else:
                    buf = (buf + " " + s).strip()
            pieces.append(buf)
        for p in pieces:
            cand = (cur + "\n" + p) if cur else p
            if u16(cand) > LIMIT and cur:
                out.append(cur); cur = p
            else:
                cur = cand
    if cur:
        out.append(cur)
    return out


def build_discord(md, title):
    text, notes = to_discord_text(md)
    blocks = [b.strip("\n") for b in re.split(r"\n\s*\n", text) if b.strip()]
    units, i = [], 0
    while i < len(blocks):  # keep a heading with the block that follows it
        b = blocks[i]
        if re.match(r"^#{1,3} ", b) and i + 1 < len(blocks):
            b = b + "\n\n" + blocks[i + 1]; i += 1
        units.append(b); i += 1
    msgs, cur = [], ""
    for u in units:
        cand = (cur + "\n\n" + u) if cur else u
        if u16(cand) <= LIMIT:
            cur = cand
        else:
            if cur:
                msgs.append(cur)
            cur = ""
            parts = split_message(u)
            msgs.extend(parts[:-1]); cur = parts[-1]
    if cur:
        msgs.append(cur)
    # a message that starts mid-section gets a label so it reads on its own
    section = ""
    for k, m in enumerate(msgs):
        first = m.split("\n", 1)[0]
        if first.startswith("## "):
            section = first[3:].strip()
        elif first.startswith("# "):
            section = ""
        elif section:
            msgs[k] = f"*{section} (continued)*\n\n{m}"
        for h in re.findall(r"^## (.*)$", m, re.M):
            section = h.strip()
    n = len(msgs)
    head = [f"PASTE KIT: {title}", f"{n} messages. Post them in order. Each is under 1,900 characters (Discord's limit is 2,000).",
            "Links are wrapped in <> so Discord does not unfurl every one. #channel links are mentions that become clickable.",
            "Images cannot be pasted. Attach these files to the matching message:"]
    for k, m in enumerate(msgs, 1):
        for alt, src in notes:
            if f"attach image: {os.path.basename(src)}" in m:
                head.append(f"  - message {k}: {src}  ({alt})")
    body = []
    for k, m in enumerate(msgs, 1):
        body.append(f"\n==== MESSAGE {k} of {n}  ({u16(m):,} characters) ====\n{m}")
    return "\n".join(head) + "\n" + "\n".join(body) + "\n", msgs


# ---------------------------------------------------------------- Blog
def build_blog(md, date, base_url, slug):
    title, month, year, _ = meta(md)
    desc = "Protocol updates, events, gear, and more from across the Colorado mesh, in our monthly community newsletter."
    body = IMG_RE.sub(lambda m: f"![{m.group(1)}](/assets/{os.path.basename(m.group(2))})", md)
    body = autolink(body)
    ft = f"""---
layout: post
title: "{title.replace('—', '-')}"
date: {date}
description: {desc}
tags:
  - newsletter
  - community
---

"""
    foot = f"""
### Prefer another format?

This issue is also available as a
[PDF]({base_url}/assets/{slug}.pdf),
[plain text]({base_url}/assets/{slug}.txt),
[e-book (EPUB)]({base_url}/assets/{slug}.epub), and
[standalone web page]({base_url}/assets/{slug}.html).
"""
    return ft + body.rstrip() + "\n" + foot


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("draft")
    ap.add_argument("--only", nargs="+", choices=["html", "epub", "discord", "blog"])
    ap.add_argument("--date", default=datetime.date.today().isoformat(), help="blog post date (YYYY-MM-DD)")
    ap.add_argument("--blog-url", default="https://blog.coloradomesh.org")
    a = ap.parse_args()
    draft_dir = os.path.dirname(os.path.abspath(a.draft))
    script_dir = os.path.dirname(os.path.abspath(__file__))
    md = read_draft(a.draft)
    title, month, year, num = meta(md)
    slug = f"newsletter-{month.lower()}-{year}"
    want = a.only or ["html", "epub", "discord", "blog"]
    if "html" in want:
        p = os.path.join(draft_dir, slug + ".html")
        open(p, "w", encoding="utf-8").write(build_html(md, draft_dir, script_dir)); print("wrote", p)
    if "epub" in want:
        p = os.path.join(draft_dir, slug + ".epub")
        ch, im = build_epub(md, draft_dir, p); print(f"wrote {p} ({ch} chapters, {im} images)")
    if "discord" in want:
        p = os.path.join(draft_dir, slug + ".discord.txt")
        txt, msgs = build_discord(md, title)
        open(p, "w", encoding="utf-8").write(txt); print(f"wrote {p} ({len(msgs)} messages, longest {max(u16(m) for m in msgs)} chars)")
    if "blog" in want:
        p = os.path.join(draft_dir, f"blog-post-{slug}.md")
        open(p, "w", encoding="utf-8").write(build_blog(md, a.date, a.blog_url, slug)); print("wrote", p)


if __name__ == "__main__":
    main()
