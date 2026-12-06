# Madavi Infra Project Pvt. Ltd. – Website

Redesign of [madaviinfra.com](https://madaviinfra.com) – Civil, PEB, road, fabrication, and turnkey infrastructure contractor in MIDC Taloja, Navi Mumbai (est. 1997).

## Structure

- `src/` – Source templates, data, calculators, `send.php`, and `build.py` generator.
- `site/` – Built `.php` directory-URL output ready for Hostinger deployment (`sitemap.xml`, `robots.txt`, `.htaccess`, `send.php`, `img/`).

## Build

```bash
cd src
python3 build.py deploy    # builds ../site/ (.php directory URLs for hosting)
python3 build.py preview   # builds ../preview/ (.html files for local viewing)
```

## SEO Preservation

- Preserves all 10 `/services/<slug>/` URLs, 6 root-level blog URLs, 2 `/projects/<slug>/` URLs, `/about-us-infrastructure-developers-navi-mumbai/`, `/madavi-infra-blog/`, `/careers/`, and `/contact-us/`.
- 301-redirects all 20 legacy `/extra/*.php` pages + `/extra/link.php` to their matching canonical pages via `.htaccess`.
- Adds missing `robots.txt`, `sitemap.xml`, self-referencing canonicals, Open Graph tags, `<h1>` tags, meta descriptions, and JSON-LD (`GeneralContractor`, `Service`, `BreadcrumbList`, `FAQPage`, `Article`).

## Next Steps Before / After Go-Live

- [ ] Replace representative stock images in `src/img/photos/` with real site & project photos.
- [ ] Add CIN, GSTIN, PWD/MIDC/PESO registration numbers to `REG_ROWS` in `src/build.py`.
- [ ] Verify `madaviinfra.com` in Google Search Console and submit `https://madaviinfra.com/sitemap.xml`.
- [ ] Configure GitHub Secrets (`FTP_SERVER`, `FTP_USERNAME`, `FTP_PASSWORD`) for `.github/workflows/deploy.yml` auto-deploy.

## GitHub Pages Hosting (`ghpages` mode)

1. Make the repository **Public** (Settings → Danger Zone → Change visibility), or use GitHub Pro for private Pages.
2. In **Settings → Pages**, set Source to **GitHub Actions**.
3. The workflow [`.github/workflows/gh-pages.yml`](.github/workflows/gh-pages.yml) builds `dist/` via `python3 build.py ghpages`:
   - Without a custom domain (`GHPAGES_CNAME = ""`), it automatically uses `SITE_BASE="/madaviinfra-website/"` so it works at `https://shubhammadhavi.github.io/madaviinfra-website/`.
   - With a custom domain, set `GHPAGES_CNAME = "madaviinfra.com"` in `src/pages.py`, point DNS to GitHub Pages, and put **Cloudflare** (free plan) in front if you want 301 redirects for the legacy `/extra/*.php` URLs.
4. For email delivery on GitHub Pages (where `send.php` does not run), set `WEB3FORMS_KEY` in `src/pages.py` (otherwise the form opens the pre-filled WhatsApp message directly).
