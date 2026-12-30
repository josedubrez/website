# Personal website – Jose Luis Dubrez

Static, bilingual (EN/ES) personal site with light/dark theme. No build step.

## Run locally

```bash
python -m http.server 8000   # then open http://localhost:8000
```

## Structure

- `index.html` – content (English is the default text; `data-i18n` keys mark translatable nodes)
- `assets/main.js` – Spanish dictionary, language and theme switches (persisted in `localStorage`)
- `assets/styles.css` – design tokens and layout
- `cv/` – downloadable CV PDFs

## Deploy

Any static host works (GitHub Pages, Netlify, Cloudflare Pages). Publish the repository root.

## Pending

- [ ] Link the project cards (Grafo, Claims Classifier, Vendor Inbox) to a repo or demo once available.
