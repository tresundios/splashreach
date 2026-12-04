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
2. Activate it. The theme creates Home, Services, Pricing, Who we help, About, Case studies, Resources, Contact and Blog pages
   (skipping any that already exist), sets Home as the front page and Blog as the posts page.
3. Write posts as usual: they appear on the Blog page as cards. With no posts, the Blog shows the planned topics.

== Editing ==
* Site Editor (Appearance > Editor): change the header, footer and templates.
* Each page starts as a reference to its full-page pattern, so it follows the theme. Open the page in the editor to
  edit it; every section is its own HTML block you can move, delete or edit (Edit as HTML).
* Insert sections anywhere from the block inserter: Patterns > "Splash Reach: sections" / "Splash Reach: full pages".
* Prices: assets/data/pricing.json feeds the bundle builder; the price text on the pages is in the page patterns.
  Regenerate both from source/data.py with source/build.py and source/wp_build.py.

== Credits ==
Bootstrap 5.3.3 (MIT), Bootstrap Icons 1.11.3 (MIT), GSAP 3.13 (free standard licence), Poppins and Instrument Serif (SIL OFL 1.1).
