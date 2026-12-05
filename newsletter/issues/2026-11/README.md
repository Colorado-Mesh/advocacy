# November 2026 issue

The issue is written once, in `draft.md` (markdown). Everything else is generated from it.

| File | What it is |
|---|---|
| `draft.md` | The source. Edit this. |
| `newsletter-november-2026.txt` | Plain text, wrapped at 78 columns. |
| `newsletter-november-2026.html` | One standalone page with the images embedded. |
| `newsletter-november-2026.epub` | E-book. |
| `newsletter-november-2026.pdf` | Designed PDF (optional). |
| `newsletter-november-2026.discord.txt` | Messages split under Discord's length limit, in order, with notes on which image to attach where. |
| `blog-post-newsletter-november-2026.md` | Jekyll post for the blog. Set the `date:`, rename it `YYYY-MM-DD-colorado-mesh-monthly-november-2026.md`, and copy `photos/patches_square_web.jpg`, `photos/donate_qr_web.png`, and the four `newsletter-november-2026.*` files (pdf, txt, epub, html) into the blog's `assets/`. |
| `photos/` | Images used (only the `*_web.*` files are committed). |

After any edit to `draft.md`, regenerate everything so the formats stay in step:

```
tools/md-to-text.py issues/2026-11/draft.md
tools/export-formats.py issues/2026-11/draft.md --date YYYY-MM-DD
tools/build-pdf.py issues/2026-11/draft.md
```
