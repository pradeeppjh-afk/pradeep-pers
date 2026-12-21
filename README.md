# Bapun's Center for Academic Excellence

This repository contains two versions of the center's website:

- The existing public static site is [`index.html`](index.html), deployed to
  [GitHub Pages](https://pradeeppjh-afk.github.io/pradeep-pers/).
- The Flask version is in `src/pradeep_pers/`; its editable introduction and
  programs are in [`profile.py`](src/pradeep_pers/profile.py). The Flask
  version omits contact details until they are confirmed.

## Preview the static site

From the repository root, run:

```bash
python3 -m http.server 8000
```

Then open <http://localhost:8000/>. Tailwind CSS and Google Fonts load from
external CDNs, so an internet connection is needed for those styles and fonts.

The [Pages workflow](.github/workflows/pages.yml) deploys the root static site
when `main` is updated or the workflow is run manually.

## Run the Flask version

```bash
python -m pip install -e .
pradeep-pers
```

Then open <http://127.0.0.1:8000>. To choose a different address:

```bash
pradeep-pers --host 0.0.0.0 --port 8080
```

## Test

```bash
python -m unittest discover -s tests -v
```

## Deploy the Flask version to Render

The included [`render.yaml`](render.yaml) configures a free public web service.
Connect this GitHub repository in Render and create a Blueprint from the
repository to deploy the Flask version. This will be a separate deployment
from the existing GitHub Pages site.
