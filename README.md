# website
Cloud Consultancies Website crated with Cloude


## How it is organised

- `pages/<language>/` holds the content: one file per page (home, engineering, each project, experience, contact) and `text.json` for the menu and footer. The languages are American English (`en-us`, the default), British English (`en-gb`), German (`de`), Serbian in Cyrillic (`sr`) and Croatian (`hr`). Change the text in all five.
- `pages/layout.html` is the frame around every page: header, menu and footer.
- `site/` holds the styles, images, fonts, the PDF and the German legal pages, which are copied as they are.
- `scripts/build.py` puts it all together. To add a project page, add its file in every language, its name to `PAGES` and `PROJECTS` there, and its entry to the menu in `pages/layout.html`.
- `main` is the approved version. New work goes to `draft` first.
- `.github/workflows/publish.yml` builds the website and publishes it to GitHub Pages when `main` changes. It adds the postal address from the repository secret `IMPRESSUM_ADDRESS` to the legal pages, so the address is not in this repository, and stops if a blank is left.

To preview it locally, run `python3 scripts/build.py _site && python3 -m http.server -d _site` and open http://localhost:8000.

Fonts: Manrope and Inter, both under the SIL Open Font License (see `site/fonts/`). Flags: flag-icons, MIT License (see `site/flags/`). E-mail and phone icons: Lucide, ISC License (see `site/icons/`). Messenger icons: Simple Icons, CC0; the logos are trademarks of their owners.

`site/demoOTA-presentation.pdf` is a copy of `demo-ota-presentation_1_R1.0.3.pdf` from the demoOTA release R1.0.3. Replace it, and the title slide `site/demoota-presentation.png`, when a new release changes the presentation.

`site/Goran-Pavlovic-CV.pdf` is the CV offered on the experience page (version of December 23, 2026). Replace the file to update it.
