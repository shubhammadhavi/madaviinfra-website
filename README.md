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
