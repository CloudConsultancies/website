# website
Cloud Consultancies Website crated with Cloude


## How it is organised

- `site/` holds everything that is served at https://consultancies.cloud: plain HTML and CSS, no build step.
- `site/index.html` is American English, `site/en-gb/` British English, `site/de/` German, `site/sr/` Serbian (Cyrillic) and `site/hr/` Croatian. Change the text in all five.
- `main` is the approved version. New work goes to `draft` first.
- `.github/workflows/publish.yml` publishes `site/` to GitHub Pages when `main` changes. It adds the postal address from the repository secret `IMPRESSUM_ADDRESS` to the legal pages, so the address is not in this repository, and stops if a blank is left.

To preview it locally, run `python3 -m http.server -d site` and open http://localhost:8000.

Fonts: Manrope and Inter, both under the SIL Open Font License (see `site/fonts/`). Flags: flag-icons, MIT License (see `site/flags/`). E-mail and phone icons: Lucide, ISC License (see `site/icons/`). Messenger icons: Simple Icons, CC0; the logos are trademarks of their owners.

`site/demoOTA-presentation.pdf` is a copy of `demo-ota-presentation_1_R1.0.3.pdf` from the demoOTA release R1.0.3. Replace it, and the title slide `site/demoota-presentation.png`, when a new release changes the presentation.
