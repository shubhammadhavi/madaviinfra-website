# Madavi Infra Project Pvt. Ltd. – Website

Static redesign of [madaviinfra.com](https://madaviinfra.com) – Civil, PEB, road, fabrication, and turnkey infrastructure contractor in MIDC Taloja, Navi Mumbai (est. 1997). Hosted on GitHub Pages with zero server/PHP dependencies.

## Structure

- `src/` – Source templates, data, calculators, and `build.py` generator.
- `dist/` – Built static output for GitHub Pages (`index.html`, `404.html`, `.nojekyll`, `sitemap.xml`, `robots.txt`).
- `preview/` – Local preview output (`python3 build.py preview`).

## Build

```bash
cd src
python3 build.py ghpages   # builds ../dist/ for GitHub Pages
python3 build.py preview   # builds ../preview/ for local viewing
```

## GitHub Pages Hosting

1. Make the repository **Public** (Settings → Danger Zone → Change visibility), or use GitHub Pro for private Pages.
2. In **Settings → Pages**, set Source to **GitHub Actions**.
3. The workflow [`.github/workflows/gh-pages.yml`](.github/workflows/gh-pages.yml) builds `dist/` via `python3 build.py ghpages` on every push to `main`:
   - Without a custom domain (`GHPAGES_CNAME = ""`), it automatically uses `SITE_BASE="/madaviinfra-website/"` so it works at `https://shubhammadhavi.github.io/madaviinfra-website/`.
   - With a custom domain, set `GHPAGES_CNAME = "madaviinfra.com"` in `src/pages.py`, point DNS to GitHub Pages, and use **Cloudflare** (free plan) Redirect Rules for any legacy `/extra/*.php` 301s.
4. For email delivery from the enquiry form, set `WEB3FORMS_KEY` in `src/pages.py` (otherwise the form opens a pre-filled WhatsApp message directly).

## Next Steps Before / After Go-Live

- [ ] Replace representative stock images in `src/img/photos/` with real site & project photos.
- [ ] Add CIN, GSTIN, PWD/MIDC/PESO registration numbers to `REG_ROWS` in `src/build.py`.
- [ ] Verify `madaviinfra.com` in Google Search Console and submit `https://madaviinfra.com/sitemap.xml`.
