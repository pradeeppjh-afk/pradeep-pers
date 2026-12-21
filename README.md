# pradeep-pers

Bapun's Center for Academic Excellence website. The public site is a single-page, static HTML application in [`index.html`](index.html); it uses Tailwind CSS through its CDN and embedded JavaScript for navigation, program filters, portal previews, and the admissions email draft.

## Preview locally

No package installation or build step is required. From the repository root, start a local static server:

```bash
python3 -m http.server 8000
```

Then open <http://localhost:8000/>. Refresh the page after editing `index.html`.

Tailwind CSS and Google Fonts are loaded from external CDNs, so an internet connection is needed for those styles and fonts to render fully.

## Repository layout

- `index.html` — the complete page markup, styles, structured data, and client-side behavior.
- `.github/workflows/pages.yml` — deploys the repository contents to GitHub Pages when `main` is updated or the workflow is run manually.

## Deployment

Push changes to `main` (or choose **Run workflow** for **Deploy static site to GitHub Pages** from the Actions tab). The Pages workflow uploads the repository root as a static artifact and deploys it; there is no generated `dist` directory or separate build command.

The deployed site is available at <https://pradeeppjh-afk.github.io/pradeep-pers/>.