# Roofstead — roofstead.us

Nationwide roofing local-services website (static HTML, Cloudflare Pages).

- Build: `python3 tools/build.py` (writes the HTML pages, sitemap.xml and robots.txt)
- Audit: `python3 tools/audit.py`
- Progress: see `STATUS.md` and `RECORD_REGISTER.md`

Cloudflare Pages: no build command, output directory `dist`. Run `python3 tools/build.py` to regenerate `dist/` before committing.
