# Free Zone Doctor diagnosis quiz

Static quiz page served at https://freezones.thehabitat.ae/ from a Docker project on the Hostinger VPS.
The container downloads this repo's `main` branch on start, so to update the live site: push here, then restart the `free-zone-doctor-quiz` project in Hostinger's Docker Manager.

Settings (booking link, WhatsApp, guide link, webhook) are at the top of the script in `index.html`.

## Result pages
After the contact step the quiz sends the webhook, then opens `/qualified/` or `/not-qualified/` (only "In 3–6 months" is not qualified). Both pages show the same diagnosis, read from the visitor's browser session, so each outcome counts as its own page view. Opening either page directly sends the visitor back to the quiz.

`qualified/index.html` and `not-qualified/index.html` are generated: edit `index.html`, then run `./build-pages.sh`.

## GoHighLevel funnel
Live on info.thehabitat.ae (`/diagnosis-page`, `/qualified-page`, `/not-qualified-page`) in the "UAE Setup Diagnosis Quiz" funnel, Habitat Dubai sub-account. Each step holds the matching `ghl/loader-*.html`, which loads `ghl/app.html` from jsDelivr at a pinned commit. To ship a change: edit `index.html`, run `python3 build-ghl.py`, commit and push, run `python3 build-ghl.py <new short sha>`, then paste the new loaders into the three steps and publish.
