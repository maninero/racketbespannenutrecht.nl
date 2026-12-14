# racketbespannenutrecht.nl

Source of the static website at https://racketbespannenutrecht.nl/ (NL at `/`, EN at `/en/`).

## Layout

| Path | What it is |
| --- | --- |
| `site/` | Exact copy of the live docroot (`/domains/racketbespannenutrecht.nl/public_html` on the Vimexx/DirectAdmin server). This is what gets deployed. |
| `generator/` | Python script that writes the 33 subpages (each with an EN twin) and `sitemap.xml` into `site/`. |

Hand-edited files in `site/` (the generator never touches these): `index.html`, `en/index.html`,
`404.html`, `.htaccess`, `robots.txt`, `google2bc03bc8c0ea458a.html` (Search Console verification, keep it),
and everything in `assets/`.

## Changing a subpage

1. Edit the content in `generator/`:
   - `content.py`: area pages, price, same-day, strings overview and the per-string pages
   - `content_guides.py`: guides (hybrid, tension, tennis elbow, how often, broken string, beginners)
   - `content_trust.py`: Werkwijze/How it works (with Google reviews) and Over Mike/About Mike
   - `photos.py`: header photo, alt text and Unsplash credit per page
   - `build.py`: shared layout, `<head>` tags, JSON-LD (LocalBusiness `#bespanservice` on every page)
2. Build: `python3 generator/build.py` (writes into `site/`).
3. Check `git diff`: only the pages you meant to change should differ.
4. Upload the changed files from `site/` to the docroot via DirectAdmin File Manager, then commit.

A fresh build with no content changes produces no diff: that is how to tell the generator and the live site are in sync.

## If someone edits the live server directly

Download the changed files into `site/`, commit them, and carry the change back into `generator/` so the next build does not undo it.

## Not in this repo

Server-side backups (`*.bak-*`, `/domains/racketbespannenutrecht.nl/seo-backups/`) and anything outside `public_html`.
