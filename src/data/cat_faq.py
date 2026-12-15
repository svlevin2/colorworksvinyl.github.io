"""Category page FAQ blocks with real prices (Steven order 17, Nov 17 2026: "FAQ blocks with real prices on each category page";
batch spec /home/box/shared/colorworks/website/specs/2026-12-14_website-batch-spec.md item 7).
Each price is the live listing price (lowest option) from a saved no-cache read. Sources:
  D1 = /home/box/shared/colorworks/handoffs/data/2026-12-01_package-defaults-apply/coo-verify-2026-12-01-1707/coo-readback.csv
       (COO no-cache GET /listings/batch, Dec 1 2026 5:09 PM CT, live_price column; 60/60 price_ok)
  N23 = /home/box/shared/colorworks/cro/2026-11-23_post-reprice-read.csv (GET /listings/batch Nov 23 2026 10:12 AM CT, listing_price_now)
Prices were not re-read live for this batch. Any price change on the source listings must be copied here before the next deploy.
Not verifiable from files (left out, quoted by email instead): vinyl banners, lobby logo decals, wayfinding decals, custom vinyl decals.
Dollar amounts are allowed only inside these blocks (tools/qa/check_text.py)."""

CAT_FAQ = {
    'storefront-signage': [
        # SH 4605937336 $58.99 (D1)
        ('How much does a vinyl store hours decal cost?',
         'Our custom store hours decals start at $58.99. Bigger sizes cost more. Send us your hours and the size of the glass, and we send a quote by email.'),
        # BS-C1 4607340368 $59.99 (D1); NP-26 4606421608 $73.91, 18 x 24 inch (D1; Steven order 18, Nov 23)
        ('How much do storefront window decals cost?',
         'A business contact window decal with your phone number, website and email starts at $59.99. A full-color perforated storefront window graphic starts at $73.91 for 18 x 24 inch.'),
    ],
    'vehicle-graphics': [
        # AU-08 4607377081 $57.99 (D1); AU-02B 4606347028 $80.99 (D1)
        ('How much does vehicle door lettering cost?',
         'Business car door lettering, a set of 2 with your company name, phone and website, starts at $57.99. A truck door lettering kit with your company name, city and state and USDOT number starts at $80.99.'),
        # AU-09 4607377431 $67.99; AU-03A 4606356094 $54.99; AU-01 4606313059 $56.99 (all D1)
        ('How much do vehicle logo and fleet number decals cost?',
         'Full-color logo decals for vehicle doors start at $67.99 for a set of 2. Fleet unit number decals start at $54.99 for a set of 2, and USDOT number decals start at $56.99 for a set of 2.'),
    ],
    'banners-large-format': [
        # NP-26 4606421608 $73.91, 18 x 24 inch (D1; Steven order 18, Nov 23)
        ('How much does a full-color vinyl print cost?',
         'A full-color printed perforated window graphic starts at $73.91 for 18 x 24 inch. Bigger prints cost more, and we send a quote by email for your exact size.'),
        # No banner price in any file: no amount given.
        ('How are vinyl banners priced?',
         'Each banner is priced by its size. Email us the size, how many and your artwork, and we send a quote by email.'),
    ],
    'decals-stickers': [
        # DC 4605955948 $67.99; LS 4605958764 $67.99 (both D1)
        ('How much do custom stickers cost?',
         'Custom die-cut stickers and custom logo stickers both start at $67.99. The price depends on the size and how many you order.'),
        # Standing order 8 (Nov 14): bigger sizes cost more. No amount.
        ('Do bigger decals cost more?',
         'Yes. Decals are priced by size, so a larger decal costs more than a smaller one. Tell us the size and how many, and we send a quote by email.'),
    ],
    'event-decals': [
        # Wedding dance floor monogram listings, lowest listing_price_now $49.88 (listing 1665186889, N23). Weddings were excluded from
        # the Nov 14 reprice and are not in the Dec 1 read (D1), so N23 is the newest saved read.
        ('How much does a dance floor monogram decal cost?',
         'Our custom dance floor monogram decals start at $49.88. The price depends on the design and the size.'),
        ('How do I order a dance floor decal for my event?',
         'Email us your names or initials, the date, your colors and the size. We send a quote by email.'),
    ],
    'indoor-wall-graphics': [
        # NP-30 4606411955 $55.99; KR-08 4606483900 $113.99 (both D1)
        ('How much does a vinyl wall decal cost?',
         'Custom wall quote decals start at $55.99, and large wall mural decals start at $113.99. Larger walls cost more.'),
        # No lobby logo or wayfinding price in any file: no amount given.
        ('How are lobby logo and wayfinding decals priced?',
         'By size and how many you need. Send us your logo or sign list and the sizes, and we send a quote by email.'),
    ],
}
