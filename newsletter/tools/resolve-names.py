#!/usr/bin/env python3
"""Resolve people's SERVER names (nickname) for the newsletter.

The gatherer stores each author's account display name (global_name) or username.
In the server, people are shown by their per-server nickname when they set one
(for example "N8GRT - M2B2 🐘"). That nickname is only available from the guild
member endpoint, one lookup per person. This tool:

  1. looks up every author_id found in the raw files and caches the result
  2. optionally rewrites account names in a draft to the server name

Display name = server nickname, else global display name, else username. This is
what readers see in the server.

Usage:
  export DISCORD_TOKEN=...            # same token the gatherer uses
  ./resolve-names.py RAW.jsonl [RAW2.jsonl ...]                  # build/refresh cache
  ./resolve-names.py RAW.jsonl --apply issues/2026-11/draft.md --dry-run
  ./resolve-names.py RAW.jsonl --apply issues/2026-11/draft.md   # rewrite in place

Options:
  --cache FILE     cache file (default .state/names.json; keep it out of git)
  --aliases FILE   JSON {"text used in drafts": "account name or user id"} for
                   names that do not match an account name (default: names-aliases.json next to this script)
  --guild ID       guild id (default: first id in discord-guilds.txt)
  --refresh        re-fetch everyone instead of using the cache

Rewrites skip URLs, link targets, #channel names, and HTML comments.
"""
import argparse, datetime, json, os, re, sys, time, unicodedata
import urllib.error, urllib.request

API = "https://discord.com/api/v10"


def api(path, token):
    for _ in range(5):
        req = urllib.request.Request(API + path, headers={"Authorization": token, "User-Agent": "Mozilla/5.0 (newsletter-names)"})
        try:
            return json.load(urllib.request.urlopen(req, timeout=20))
        except urllib.error.HTTPError as e:
            if e.code == 429:
                try:
                    time.sleep(float(json.load(e).get("retry_after", 1)) + 0.3)
                except Exception:
                    time.sleep(2)
                continue
            return {"_err": e.code}
        except Exception:
            time.sleep(1)
    return {"_err": "fail"}


def core(s):
    """Strip emoji and decoration so 'beala 🆎' also matches plain 'beala'."""
    return re.sub(r"[^\w\s\-\.\(\)/&ØøΔ∅]", "", unicodedata.normalize("NFKC", s)).strip()


def load_authors(paths):
    by_id = {}
    for p in paths:
        for line in open(p, encoding="utf-8"):
            line = line.strip()
            if not line:
                continue
            try:
                m = json.loads(line)
            except Exception:
                continue
            if m.get("author_id"):
                by_id.setdefault(str(m["author_id"]), set()).add(m.get("author") or "?")
    return by_id


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("raw", nargs="+")
    ap.add_argument("--cache", default=".state/names.json")
    ap.add_argument("--aliases", default=os.path.join(os.path.dirname(os.path.abspath(__file__)), "names-aliases.json"))
    ap.add_argument("--guild")
    ap.add_argument("--refresh", action="store_true")
    ap.add_argument("--apply", metavar="DRAFT")
    ap.add_argument("--dry-run", action="store_true")
    a = ap.parse_args()

    guild = a.guild
    if not guild and os.path.exists("discord-guilds.txt"):
        for l in open("discord-guilds.txt"):
            m = re.match(r"\s*(\d{15,})", l)
            if m:
                guild = m.group(1)
                break
    if not guild:
        sys.exit("No guild id (use --guild or discord-guilds.txt).")

    by_id = load_authors(a.raw)
    cache = {"guild": guild, "members": {}}
    if os.path.exists(a.cache):
        cache = json.load(open(a.cache, encoding="utf-8"))
    members = cache.setdefault("members", {})

    todo = [i for i in by_id if a.refresh or i not in members]
    if todo:
        token = os.environ.get("DISCORD_TOKEN")
        if not token:
            sys.exit("DISCORD_TOKEN not set (needed to look up %d people)." % len(todo))
        print(f"looking up {len(todo)} people ({len(by_id) - len(todo)} cached)...")
        for n, aid in enumerate(todo, 1):
            mem = api(f"/guilds/{guild}/members/{aid}", token)
            time.sleep(0.35)
            names = sorted(by_id[aid])
            if "_err" in mem:
                members[aid] = {"display": names[0], "missing": mem["_err"], "authors": names}
            else:
                u = mem.get("user", {})
                members[aid] = {
                    "nick": mem.get("nick"), "global_name": u.get("global_name"), "username": u.get("username"),
                    "display": mem.get("nick") or u.get("global_name") or u.get("username"),
                    "authors": names,
                    "fetched": datetime.datetime.now(datetime.timezone.utc).isoformat(timespec="seconds"),
                }
            if n % 50 == 0:
                print(f"  {n}/{len(todo)}")
        os.makedirs(os.path.dirname(a.cache) or ".", exist_ok=True)
        json.dump(cache, open(a.cache, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    for aid, names in by_id.items():  # keep author strings current
        if aid in members:
            members[aid]["authors"] = sorted(set(members[aid].get("authors", [])) | names)

    diff = {i: m for i, m in members.items() if m.get("display") and m["display"] not in m.get("authors", [])}
    print(f"{len(members)} people cached; {len(diff)} are shown in the server under a different name than we gather.")

    if not a.apply:
        for i, m in sorted(diff.items(), key=lambda x: x[1]["display"].lower())[:60]:
            print(f"  {' / '.join(m['authors'])[:34]:<36} -> {m['display']}")
        return

    # text used in drafts -> server display name
    alias = {}
    for aid, m in members.items():
        disp = m.get("display")
        if not disp or m.get("missing"):
            continue
        for s in m.get("authors", []):
            for v in {s, unicodedata.normalize("NFKC", s), core(s), re.sub(r"\s*\(.*?\)\s*$", "", unicodedata.normalize("NFKC", s)).strip()}:
                if len(v) >= 2:
                    alias[v] = (disp, aid)
    if os.path.exists(a.aliases):
        for text, target in json.load(open(a.aliases, encoding="utf-8")).items():
            tid = str(target) if str(target) in members else next((i for i, m in members.items() if target in m.get("authors", [])), None)
            if tid and members[tid].get("display"):
                alias[text] = (members[tid]["display"], tid)
    swaps = {k: v[0] for k, v in alias.items() if k != v[0]}

    text = open(a.apply, encoding="utf-8").read()
    prot = []

    def hide(m):
        prot.append(m.group(0))
        return f"\uE000{len(prot) - 1}\uE001"

    work = re.sub(r"<!--.*?-->", hide, text, flags=re.S)
    work = re.sub(r"\]\([^)]*\)", hide, work)
    work = re.sub(r"https?://[^\s)>\]]+", hide, work)
    work = re.sub(r"(?<![\w])#[\w\-]+", hide, work)

    # One pass with every name at once (longest first), so text we just wrote is never re-matched.
    counts = {}
    pat = re.compile(r"(?<![\w\uE000])(" + "|".join(re.escape(k) for k in sorted(swaps, key=len, reverse=True)) + r")(?![\w\uE001])")

    def swap(m):
        old = m.group(1)
        new = swaps[old]
        counts[old] = (new, counts.get(old, (new, 0))[1] + 1)
        return new

    work = pat.sub(swap, work)
    out = re.sub("\uE000(\\d+)\uE001", lambda m: prot[int(m.group(1))], work)

    if not counts:
        print("No account names in the draft differ from server names.")
        return
    print("rewrites:")
    for old, (new, n) in sorted(counts.items(), key=lambda x: x[0].lower()):
        print(f"  {old!r:<28} -> {new!r}  x{n}")
    if a.dry_run:
        print("(dry run; draft not changed)")
    else:
        open(a.apply, "w", encoding="utf-8").write(out)
        print(f"updated {a.apply}")


if __name__ == "__main__":
    main()
