=== Splash Reach ===
Contributors: tresundios
Requires at least: 6.6
Tested up to: 7.1
Requires PHP: 7.4
Stable tag: 1.0.0
License: GPLv2 or later

Block theme for splashreach.com. Make a Splash. Reach Beyond.

== Installation ==
1. Zip the splash-reach folder (or use splash-reach.zip) and upload it in Appearance > Themes > Add New > Upload Theme.
2. Activate it. The theme creates Home, Services, Pricing, Who we help, About, Work, Insights, Resources and Contact pages
   (skipping any that already exist), and sets Home as the front page. Insights is set as the site's Posts page.
3. Write blog posts as usual (Posts > Add New): they appear on Insights. The first run also seeds Services,
   Pricing Plans, Who We Help, Work and Resources with the studio's current content.

== Editing content (add/update in wp-admin) ==
Services, Pricing, Who we help, Work and Resources are each a dedicated content type in the admin sidebar, so you can
add, edit, reorder (Page Attributes > Order) or delete individual entries without touching any code:
* Services - the six cards on the Services page.
* Pricing Plans - every plan/tier card (grouped by Pricing Group: Website Packages, Growth Plans, SEO/Social/PPC/
  Content Tiers). The same SEO/Social/PPC/Content tiers also populate the matching section on the Services page.
* Who We Help - the four audience sections.
* Work - the project/case-study cards.
* Resources - the resource cards.
Insights uses WordPress' built-in Posts screen; set it as the Reading > "Posts page" if it ever changes.
Each entry has a "Splash Reach details" box for its price, icon, accent color, links and feature list; the Services,
Pricing, Who we help, Work and Resources pages themselves just reference a pattern that queries these entries live,
so no page content needs to be edited for everyday updates.

== Editing design/layout ==
* Site Editor (Appearance > Editor): change the header, footer and templates.
* Insert sections anywhere from the block inserter: Patterns > "Splash Reach: sections" / "Splash Reach: full pages".
* Prices: assets/data/pricing.json feeds the interactive bundle builder/calculator on the Pricing page only; it is
  separate from the Pricing Plans content type above. Regenerate both from source/data.py with source/build.py and
  source/wp_build.py.

== Credits ==
Bootstrap 5.3.3 (MIT), Bootstrap Icons 1.11.3 (MIT), GSAP 3.13 (free standard licence), Poppins and Instrument Serif (SIL OFL 1.1).
