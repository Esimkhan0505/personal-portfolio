# Learning log — TSIS 01
Static three-language personal portfolio. No build dependencies or database.

## Run
`python -m http.server 8000 --directory site` then open http://localhost:8000.

## Public profile
The three translations use the first name Yessimkhan and a public GitHub profile. The school name is withheld and unverified study focus, interests and goals are explicitly illustrative. Confirm or replace these details before final submission. Do not publish private identifiers. The form prepares a local draft and does not send it.

## Deploy
Upload the four files inside `site/` to InfinityFree `htdocs/`. Enable HTTPS, test the actual public URL, and update the report/demo file. Do not upload docs or tests to htdocs. No credentials are included.

## Test
Install Playwright (`pip install playwright`), install Chromium or set CHROMIUM to an executable path, run `python tests/check.py` from this directory. Results describe local automated tests only. Manual testing and deployment remain required.

## Structure
`site/` runnable website; `docs/` diagrams, sitemap, wireframes and first usable output; `tests/` test script and evidence. No third-party assets or frontend packages. Source is supplied for the student's review and academic submission; see LICENSE-NOTES.md.
