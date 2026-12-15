# ColorWorks Vinyl website

Hand-coded static site for GitHub Pages at https://colorworksvinyl.com/. The 27 content pages are indexable and robots.txt allows crawling with a Sitemap line; 404.html and the 3 moved-page stubs stay noindex (batch 2026-12-14).

- Edit pages in src/pages, shared parts in src/partials, styles in assets/css/styles.css, script in assets/js/main.js.
- Build: `python3 tools/build.py` (writes index.html, the page folders, 404.html, robots.txt, sitemap.xml, .nojekyll).
- Assets: `python3 tools/prep_assets.py` regenerates fonts, images and icons from the brand kit sources.
- QA: serve a copy at a github.io-like path, then run `tools/qa/run_all.sh`:
  `mkdir -p /tmp/serve && ln -sfn "$PWD" /tmp/serve/colorworksvinyl.github.io && (cd /tmp/serve && python3 -m http.server 8765)`
  QA needs the Node tools in /workspace/colorworks/website/qa-tools (puppeteer-core, lighthouse, axe-core, linkinator), or set QA_TOOLS.
- Products: src/data/products.py (16 pages, template src/partials/product.html). Examples: src/data/examples.py, EXAMPLES_APPROVED = True (COO - CW approved 2026-11-03 10:37 CT, text as in e3d634c); 5 per product page, gradient icon tiles until each ex-<slug>-<n> photo lands. `python3 tools/examples_md.py` regenerates the approved text record. QA extras: tools/qa/final_data.py (business-days, Fast turn-around, breadcrumb/JSON-LD tables), tools/qa/shots_phone_full.mjs (WebKit 390 full-page shots).
- Robots meta is set per page in tools/build.py (render_page: noindex only for 404 and moved stubs). Category FAQ prices live in src/data/cat_faq.py with their source files; update them when a source price changes. Footer social icons: src/social/ (from /home/box/shared/colorworks/website/social-icons/).
