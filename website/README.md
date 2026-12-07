# website

Static site for this study, built with Vite and TypeScript. Every number on the page comes from ../claims.json display values or claims-allow.txt.

- `npm ci`, then `npm run build` (runs build/project_data.py, then writes dist/).
- `npm run check`: build/check_projection.py compares dist/data.json back to the results files.
- `npm run preview`: serves dist/ on 127.0.0.1.
- `SITE_BASE`: the path the host serves the site under (default `./`).
- `tools/check_export.py <card.json> dist/data.json`: checks an exported split card.
