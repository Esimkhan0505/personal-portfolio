# Learning log — TSIS 01
Static three-language personal portfolio. No build dependencies or database.

## Run
`python -m http.server 8000 --directory site` then open http://localhost:8000.

## Personalize before publishing
Edit all three dictionaries and the public email in `site/content.js`; confirm name, KBTU major, school, interests, achievements, activities and plans. Do not use private identifiers. If desired add a verified public project link. The form prepares a local draft; it does not transmit data. Review translations personally.

## Deploy
Upload the four files inside `site/` to InfinityFree `htdocs/`. Enable HTTPS, test the actual public URL, and update the report/demo file. Do not upload docs or tests to htdocs. No credentials are included.

## Test
Install Playwright (`pip install playwright`), install Chromium or set CHROMIUM to an executable path, run `python tests/check.py` from this directory. Results describe local automated tests only. Manual testing and deployment remain required.

## Structure
`site/` runnable website; `docs/` diagrams, sitemap, wireframes and first usable output; `tests/` test script and evidence. No third-party assets or frontend packages. Source is supplied for the student's review and academic submission; see LICENSE-NOTES.md.
