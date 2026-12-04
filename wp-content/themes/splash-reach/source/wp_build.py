#!/usr/bin/env python3
"""Builds the Splash Reach WordPress block theme from the same source as the static site.
Run: python3 wp_build.py [out_dir]   (default ./wp-theme/splash-reach)"""
import json, os, re, shutil, sys
import build as B
from data import *

HERE = os.path.dirname(os.path.abspath(__file__))
SITE = B.OUT
OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, "wp-theme", "splash-reach")
VERSION = "1.0.0"

SLUG = {"index": "", "services": "services", "pricing": "pricing", "industries": "who-we-help", "about": "about",
        "case-studies": "case-studies", "blog": "blog", "resources": "resources", "contact": "contact", "404": ""}


def php_url(page, frag=""):
    expr = f"esc_url( splash_reach_url( '{SLUG[page]}' ) )"
    return f'<?php echo {expr}; ?>{frag}'


def convert(h):
    """Static HTML -> pattern PHP: page links to WP permalinks, assets to theme URIs."""
    h = re.sub(r'(href)="([a-z0-9-]+)\.html(#[^"]*)?"', lambda m: f'{m.group(1)}="{php_url(m.group(2), m.group(3) or "")}"', h)
    h = re.sub(r'(src|href|poster)="assets/([^"]+)"', lambda m: f'{m.group(1)}="<?php echo esc_url( get_theme_file_uri( \'assets/{m.group(2)}\' ) ); ?>"', h)
    assert "<?xml" not in h
    return h


def html_block(inner):
    return f"<!-- wp:html -->\n{inner.strip()}\n<!-- /wp:html -->\n"


def pattern(slug, title, body, inserter=True, cats="splash-reach", desc="", block_types=""):
    hdr = f"<?php\n/**\n * Title: {title}\n * Slug: splash-reach/{slug}\n * Categories: {cats}\n"
    if desc:
        hdr += f" * Description: {desc}\n"
    if block_types:
        hdr += f" * Block Types: {block_types}\n"
    if not inserter:
        hdr += " * Inserter: no\n"
    hdr += " */\n?>\n"
    return hdr + body


def write(rel, content):
    p = os.path.join(OUT, rel)
    os.makedirs(os.path.dirname(p), exist_ok=True)
    open(p, "w", encoding="utf-8").write(content)


def main_of(page_html):
    return page_html[page_html.index('<main id="main">') + len('<main id="main">'):page_html.index("</main>")]


def split_sections(main):
    """Top-level chunks: <header class="page-hero">, <section>, marquee <div>."""
    parts, i = [], 0
    pat = re.compile(r'\n(?=<(?:section|header|div class="marquee))')
    chunks = [c for c in pat.split(main) if c.strip()]
    return chunks


# ---------------------------------------------------------------- build
if os.path.exists(OUT):
    shutil.rmtree(OUT)
os.makedirs(OUT)

# assets (shared with static site)
shutil.copytree(os.path.join(SITE, "assets"), os.path.join(OUT, "assets"))
os.makedirs(os.path.join(OUT, "assets/data"), exist_ok=True)
json.dump({"starter": STARTER, "tierNames": TIER_NAMES, "discount": {str(k): v for k, v in DISCOUNT.items()},
           "services": [{"key": x["key"], "name": x["name"], "color": x["color"], "icon": x["icon"], "tiers": x["tiers"]} for x in SERVICES]},
          open(os.path.join(OUT, "assets/data/pricing.json"), "w"), ensure_ascii=False)

pages = {name.replace(".html", ""): fn() for name, fn in B.PAGES.items()}

# header + footer patterns (taken from the generated static markup)
idx = pages["index"]
header = idx[idx.index('<div class="wipe"'):idx.index("</nav>") + len("</nav>")]
header = header.replace(' active"', '"').replace('class="nav-link active', 'class="nav-link')
footer = idx[idx.index('<footer class="sr-footer'):idx.index('</a>', idx.index('class="wa-float"')) + 4]
write("patterns/header.php", pattern("header", "Splash Reach header", html_block(convert(header)), inserter=False,
                                     block_types="core/template-part/header"))
write("patterns/footer.php", pattern("footer", "Splash Reach footer", html_block(convert(footer)), inserter=False,
                                     block_types="core/template-part/footer"))

# full-page patterns: each section is its own HTML block so it can be moved, removed or edited
TITLES = {"index": "Home page", "services": "Services page", "pricing": "Pricing page", "industries": "Who we help page",
          "about": "About page", "case-studies": "Case studies page", "resources": "Resources page", "contact": "Contact page",
          "blog": "Blog page (placeholder topics)", "404": "Not found"}
for name, title in TITLES.items():
    chunks = split_sections(main_of(pages[name]))
    body = "".join(html_block(convert(c)) for c in chunks)
    slug = "page-home" if name == "index" else ("page-404" if name == "404" else f"page-{SLUG[name] or name}")
    write(f"patterns/{slug}.php", pattern(slug, f"Splash Reach: {title}", body, cats="splash-reach-pages"))
    if name == "blog":
        write("patterns/blog-hero.php", pattern("blog-hero", "Blog header", html_block(convert(chunks[0])), inserter=False))
        write("patterns/blog-placeholder.php", pattern("blog-placeholder", "Blog: coming-soon topics", html_block(convert(chunks[1])), inserter=False))
        write("patterns/blog-subscribe.php", pattern("blog-subscribe", "Blog: subscribe on WhatsApp", html_block(convert(chunks[2]))))

# reusable section patterns for the inserter
cta = B.cta_block()
write("patterns/cta-free-google-check.php", pattern("cta-free-google-check", "Call to action: free Google check", html_block(convert(cta))))
write("patterns/faq.php", pattern("faq", "FAQ accordion", html_block(convert(
    f'<section class="section-sm"><div class="container"><div class="row g-5"><div class="col-lg-4"><span class="eyebrow">FAQ</span><h2 class="h-section mt-3">Good <span class="serif">questions.</span></h2></div><div class="col-lg-8">{B.faq_block()}</div></div></div></section>'))))

# ---------------------------------------------------------------- templates
HEAD = '<!-- wp:template-part {"slug":"header","tagName":"div","area":"header"} /-->\n'
FOOT = '<!-- wp:template-part {"slug":"footer","tagName":"div","area":"footer"} /-->\n'


def main_group(inner, cls="sr-canvas"):
    return (f'<!-- wp:group {{"tagName":"main","anchor":"main","className":"{cls}","layout":{{"type":"default"}}}} -->\n'
            f'<main id="main" class="wp-block-group {cls}">\n{inner}</main>\n<!-- /wp:group -->\n')


write("parts/header.html", '<!-- wp:pattern {"slug":"splash-reach/header"} /-->\n')
write("parts/footer.html", '<!-- wp:pattern {"slug":"splash-reach/footer"} /-->\n')

canvas = HEAD + main_group('<!-- wp:post-content {"layout":{"type":"default"}} /-->\n') + FOOT
write("templates/page-canvas.html", canvas)
write("templates/front-page.html", canvas)

title_hero = lambda inner: (
    '<!-- wp:group {"tagName":"header","className":"page-hero sr-wp-hero","layout":{"type":"default"}} -->\n'
    '<header class="wp-block-group page-hero sr-wp-hero">'
    '<!-- wp:group {"className":"container","layout":{"type":"default"}} -->\n<div class="wp-block-group container">\n'
    f'{inner}</div>\n<!-- /wp:group --></header>\n<!-- /wp:group -->\n')

write("templates/page.html", HEAD + main_group(
    title_hero('<!-- wp:post-title {"level":1} /-->\n') +
    '<!-- wp:group {"className":"container sr-prose","layout":{"type":"constrained"}} -->\n<div class="wp-block-group container sr-prose">'
    '<!-- wp:post-content {"layout":{"type":"constrained"}} /--></div>\n<!-- /wp:group -->\n', "sr-page") + FOOT)

write("templates/single.html", HEAD + main_group(
    title_hero('<!-- wp:post-terms {"term":"category","className":"eyebrow"} /-->\n<!-- wp:post-title {"level":1} /-->\n'
               '<!-- wp:post-date {"className":"t-slate"} /-->\n') +
    '<!-- wp:group {"className":"container sr-prose","layout":{"type":"constrained"}} -->\n<div class="wp-block-group container sr-prose">'
    '<!-- wp:post-featured-image {"aspectRatio":"16/9","className":"sr-feature"} /-->\n'
    '<!-- wp:post-content {"layout":{"type":"constrained"}} /-->\n'
    '<!-- wp:post-navigation-link {"type":"previous","className":"link-arrow"} /-->\n'
    '<!-- wp:post-navigation-link {"className":"link-arrow"} /-->\n'
    '</div>\n<!-- /wp:group -->\n'
    '<!-- wp:pattern {"slug":"splash-reach/cta-free-google-check"} /-->\n', "sr-single") + FOOT)


def query_loop(no_results_slug="splash-reach/blog-placeholder"):
    return (
        '<!-- wp:group {"className":"section-sm pt-0","layout":{"type":"default"}} -->\n<div class="wp-block-group section-sm pt-0">'
        '<!-- wp:group {"className":"container","layout":{"type":"default"}} -->\n<div class="wp-block-group container">'
        '<!-- wp:query {"queryId":1,"query":{"perPage":9,"pages":0,"offset":0,"postType":"post","order":"desc","orderBy":"date","inherit":true},"className":"sr-query"} -->\n'
        '<div class="wp-block-query sr-query">'
        '<!-- wp:post-template {"className":"sr-post-grid","layout":{"type":"grid","columnCount":3}} -->\n'
        '<!-- wp:group {"className":"work-card sr-post-card","layout":{"type":"default"}} -->\n<div class="wp-block-group work-card sr-post-card">'
        '<!-- wp:post-featured-image {"isLink":true,"aspectRatio":"16/10","className":"work-art"} /-->\n'
        '<!-- wp:group {"className":"work-body","layout":{"type":"default"}} -->\n<div class="wp-block-group work-body">'
        '<!-- wp:post-terms {"term":"category","className":"tags"} /-->\n'
        '<!-- wp:post-title {"level":3,"isLink":true} /-->\n'
        '<!-- wp:post-excerpt {"excerptLength":22} /-->\n'
        '<!-- wp:post-date {"className":"t-slate small"} /-->\n'
        '</div>\n<!-- /wp:group --></div>\n<!-- /wp:group -->\n'
        '<!-- /wp:post-template -->\n'
        '<!-- wp:query-pagination {"className":"sr-pagination","layout":{"type":"flex","justifyContent":"center"}} -->\n'
        '<!-- wp:query-pagination-previous /--><!-- wp:query-pagination-numbers /--><!-- wp:query-pagination-next /-->\n'
        '<!-- /wp:query-pagination -->\n'
        '<!-- wp:query-no-results -->\n'
        f'<!-- wp:pattern {{"slug":"{no_results_slug}"}} /-->\n'
        '<!-- /wp:query-no-results --></div>\n<!-- /wp:query --></div>\n<!-- /wp:group --></div>\n<!-- /wp:group -->\n')


blog_body = '<!-- wp:pattern {"slug":"splash-reach/blog-hero"} /-->\n' + query_loop() + '<!-- wp:pattern {"slug":"splash-reach/blog-subscribe"} /-->\n'
write("templates/home.html", HEAD + main_group(blog_body) + FOOT)
write("templates/index.html", HEAD + main_group(blog_body) + FOOT)
arch = (title_hero('<!-- wp:query-title {"type":"archive","level":1} /-->\n<!-- wp:term-description /-->\n') + query_loop())
write("templates/archive.html", HEAD + main_group(arch) + FOOT)
write("templates/search.html", HEAD + main_group(
    title_hero('<!-- wp:query-title {"type":"search","level":1} /-->\n<!-- wp:search {"label":"Search","showLabel":false,"buttonText":"Search","className":"sr-search"} /-->\n') + query_loop()) + FOOT)
write("templates/404.html", HEAD + main_group('<!-- wp:pattern {"slug":"splash-reach/page-404"} /-->\n') + FOOT)

# ---------------------------------------------------------------- theme.json
palette = [("Navy", "navy", "#101827"), ("Slate", "slate", "#5B6475"), ("Digital Cyan", "cyan", "#08BBD5"),
           ("Impact Orange", "orange", "#FF5638"), ("Energy Pink", "pink", "#F52F67"), ("Creative Purple", "purple", "#753DE6"),
           ("Vibrant Yellow", "yellow", "#FFB52E"), ("Paper", "paper", "#FAF8F5"), ("Paper 2", "paper-2", "#F2EEE8"), ("White", "white", "#FFFFFF")]
font = lambda w, style="normal": {"fontFamily": "Poppins", "fontWeight": str(w), "fontStyle": style, "fontDisplay": "swap", "src": [f"file:./assets/vendor/fonts/poppins-latin-{w}-normal.woff2"]}
theme = {
    "$schema": "https://schemas.wp.org/trunk/theme.json",
    "version": 3,
    "settings": {
        "appearanceTools": True,
        "useRootPaddingAwareAlignments": False,
        "color": {"defaultPalette": False, "defaultGradients": False, "defaultDuotone": False,
                  "palette": [{"name": n, "slug": s, "color": c} for n, s, c in palette],
                  "gradients": [{"name": "Splash", "slug": "splash", "gradient": "linear-gradient(90deg,#08BBD5,#753DE6,#F52F67,#FF5638,#FFB52E)"}]},
        "layout": {"contentSize": "760px", "wideSize": "1320px"},
        "spacing": {"units": ["px", "rem", "em", "%", "vw", "vh"]},
        "typography": {
            "defaultFontSizes": False, "fluid": True,
            "fontFamilies": [
                {"name": "Poppins", "slug": "poppins", "fontFamily": "Poppins, system-ui, -apple-system, 'Segoe UI', sans-serif",
                 "fontFace": [font(w) for w in (400, 500, 600, 700, 800)]},
                {"name": "Instrument Serif", "slug": "instrument-serif", "fontFamily": "'Instrument Serif', Georgia, serif",
                 "fontFace": [{"fontFamily": "Instrument Serif", "fontWeight": "400", "fontStyle": "italic", "fontDisplay": "swap",
                               "src": ["file:./assets/vendor/fonts/instrument-serif-latin-400-italic.woff2"]}]}],
            "fontSizes": [{"name": "Small", "slug": "small", "size": "0.9rem"}, {"name": "Medium", "slug": "medium", "size": "1.0625rem"},
                          {"name": "Large", "slug": "large", "size": "1.35rem", "fluid": {"min": "1.2rem", "max": "1.35rem"}},
                          {"name": "X-Large", "slug": "x-large", "size": "2.4rem", "fluid": {"min": "1.8rem", "max": "2.4rem"}},
                          {"name": "Huge", "slug": "huge", "size": "4.2rem", "fluid": {"min": "2.4rem", "max": "4.2rem"}}]},
    },
    "styles": {
        "color": {"background": "var(--wp--preset--color--paper)", "text": "var(--wp--preset--color--navy)"},
        "typography": {"fontFamily": "var(--wp--preset--font-family--poppins)", "fontSize": "var(--wp--preset--font-size--medium)", "lineHeight": "1.65"},
        "spacing": {"blockGap": "1.5rem", "padding": {"top": "0", "bottom": "0", "left": "0", "right": "0"}},
        "elements": {
            "heading": {"typography": {"fontWeight": "800", "lineHeight": "1.08", "letterSpacing": "-0.025em"}},
            "link": {"color": {"text": "var(--wp--preset--color--navy)"}, ":hover": {"color": {"text": "var(--wp--preset--color--pink)"}}},
            "button": {"color": {"background": "var(--wp--preset--color--pink)", "text": "#fff"}, "border": {"radius": "999px"},
                       "typography": {"fontWeight": "600"}, "spacing": {"padding": {"top": "0.9rem", "bottom": "0.9rem", "left": "1.5rem", "right": "1.5rem"}},
                       ":hover": {"color": {"background": "var(--wp--preset--color--navy)", "text": "#fff"}}},
        },
        "blocks": {"core/quote": {"border": {"left": {"color": "var(--wp--preset--color--pink)", "width": "4px"}}}},
    },
    "customTemplates": [{"name": "page-canvas", "title": "Splash full width (no title)", "postTypes": ["page"]}],
    "templateParts": [{"name": "header", "title": "Header", "area": "header"}, {"name": "footer", "title": "Footer", "area": "footer"}],
}
write("theme.json", json.dumps(theme, indent="\t", ensure_ascii=False) + "\n")

# ---------------------------------------------------------------- style.css + functions.php + readme
write("style.css", f"""/*
Theme Name: Splash Reach
Theme URI: https://splashreach.com
Author: Tresundios Software Products and Services Pvt. Ltd.
Author URI: https://tresundios.in
Description: Block theme for Splash Reach, the digital marketing vertical of Tresundios. Make a Splash. Reach Beyond. Includes full-page patterns (home, services, pricing with bundle builder, who we help, about, case studies, resources, contact), a blog with real post loops, and GSAP-powered motion that respects reduced-motion settings.
Requires at least: 6.6
Tested up to: 7.1
Requires PHP: 7.4
Version: {VERSION}
License: GNU General Public License v2 or later
License URI: https://www.gnu.org/licenses/gpl-2.0.html
Text Domain: splash-reach
Tags: block-patterns, full-site-editing, custom-colors, editor-style, one-column, wide-blocks
*/

/* Visual styles live in assets/css/splash.css (shared with the static site) and wp.css (WordPress-only tweaks). */
""")

write("assets/css/wp.css", """/* WordPress-only adjustments */
body.admin-bar .sr-nav { top: 32px; }
@media (max-width: 782px) { body.admin-bar .sr-nav { top: 46px; } }
body.admin-bar .scroll-progress { top: 32px; }
.wp-site-blocks { padding: 0 !important; }
.wp-site-blocks > * + *, .sr-canvas > * + *, .sr-canvas .entry-content > * + *, .wp-block-template-part + * { margin-block-start: 0 !important; }
.sr-canvas .entry-content { margin: 0; }
.wp-block-template-part { margin: 0; }

/* hero for normal pages and posts */
.sr-wp-hero { padding-bottom: 2.5rem; }
.sr-wp-hero .wp-block-post-title, .sr-wp-hero .wp-block-query-title { font-size: clamp(2.4rem, 6vw, 5rem); letter-spacing: -.04em; line-height: 1; margin: 1rem 0; }
.sr-wp-hero .eyebrow a { color: inherit; }
.sr-prose { padding-bottom: 5rem; font-size: 1.1rem; }
.sr-prose .is-layout-constrained > :where(:not(.alignfull):not(.alignwide)) { margin-left: 0 !important; }
.sr-prose > .wp-block-post-featured-image { max-width: 1000px; }
.sr-prose h2 { font-size: 2rem; margin-top: 2.5rem; } .sr-prose h3 { font-size: 1.5rem; margin-top: 2rem; }
.sr-prose a { color: var(--pink); text-decoration: underline; text-underline-offset: 3px; }
.sr-prose img { border-radius: var(--r); }
.sr-feature img { border-radius: var(--r-lg); margin-bottom: 2rem; }
.sr-prose .wp-block-post-navigation-link { display: inline-block; margin: 2rem 2rem 0 0; font-weight: 600; }

/* blog query loop as cards */
.sr-post-grid { gap: 1.5rem !important; }
@media (max-width: 991.98px) { .sr-post-grid { grid-template-columns: repeat(2, minmax(0, 1fr)) !important; } }
@media (max-width: 599.98px) { .sr-post-grid { grid-template-columns: minmax(0, 1fr) !important; } }
.sr-post-card { height: 100%; }
.sr-post-card .work-art { aspect-ratio: 16/10; margin: 0; background: linear-gradient(135deg, var(--cyan), var(--purple) 55%, var(--pink)); }
.sr-post-card .work-art img { width: 100%; height: 100%; object-fit: cover; transition: transform 1s var(--ease); }
.sr-post-card:hover .work-art img { transform: scale(1.05); }
.sr-post-card .work-body > * + * { margin-top: .5rem; }
.sr-post-card .wp-block-post-title { font-size: 1.3rem; letter-spacing: -.02em; margin: .3rem 0; }
.sr-post-card .wp-block-post-title a { color: var(--navy); }
.sr-post-card .wp-block-post-excerpt { color: var(--slate); font-size: .93rem; }
.sr-post-card .tags a { font-size: .72rem; font-weight: 600; padding: .25rem .6rem; border-radius: 999px; background: var(--paper-2); color: var(--slate); }
.sr-pagination { margin-top: 3rem; gap: .5rem; font-weight: 600; }
.sr-pagination .page-numbers { padding: .5rem .9rem; border-radius: 999px; border: 1px solid var(--line); }
.sr-pagination .page-numbers.current { background: var(--navy); color: #fff; border-color: var(--navy); }
.sr-search .wp-block-search__input { border-radius: 999px; padding: .8rem 1.2rem; border: 1.5px solid var(--line); }
.sr-search .wp-block-search__button { border-radius: 999px; background: var(--navy); color: #fff; border: 0; padding: .8rem 1.4rem; }
""")

write("functions.php", r"""<?php
/**
 * Splash Reach block theme.
 *
 * @package splash-reach
 */

if ( ! defined( 'ABSPATH' ) ) {
	exit;
}

define( 'SPLASH_REACH_VERSION', wp_get_theme()->get( 'Version' ) );

/**
 * URL of a Splash Reach page by slug ('' = home). Works with any permalink setting.
 */
function splash_reach_url( $slug = '' ) {
	if ( '' === $slug ) {
		return home_url( '/' );
	}
	if ( 'blog' === $slug ) {
		$posts_page = (int) get_option( 'page_for_posts' );
		if ( $posts_page ) {
			return get_permalink( $posts_page );
		}
	}
	$page = get_page_by_path( $slug );
	return $page ? get_permalink( $page ) : home_url( '/' . $slug . '/' );
}

add_action(
	'after_setup_theme',
	function () {
		add_theme_support( 'wp-block-styles' );
		add_theme_support( 'editor-styles' );
		add_theme_support( 'post-thumbnails' );
		add_editor_style( array( 'assets/vendor/bootstrap.min.css', 'assets/vendor/bootstrap-icons/bootstrap-icons.min.css', 'assets/css/splash.css', 'assets/css/wp.css' ) );
	}
);

add_action(
	'init',
	function () {
		register_block_pattern_category( 'splash-reach', array( 'label' => __( 'Splash Reach: sections', 'splash-reach' ) ) );
		register_block_pattern_category( 'splash-reach-pages', array( 'label' => __( 'Splash Reach: full pages', 'splash-reach' ) ) );
	}
);

/**
 * Styles and scripts.
 */
add_action(
	'wp_enqueue_scripts',
	function () {
		$v   = SPLASH_REACH_VERSION;
		$uri = get_theme_file_uri( 'assets/' );

		wp_enqueue_style( 'bootstrap', $uri . 'vendor/bootstrap.min.css', array(), '5.3.3' );
		wp_enqueue_style( 'bootstrap-icons', $uri . 'vendor/bootstrap-icons/bootstrap-icons.min.css', array(), '1.11.3' );
		wp_enqueue_style( 'splash-reach', $uri . 'css/splash.css', array( 'bootstrap' ), $v );
		wp_enqueue_style( 'splash-reach-wp', $uri . 'css/wp.css', array( 'splash-reach' ), $v );

		$defer = array( 'strategy' => 'defer', 'in_footer' => true );
		wp_enqueue_script( 'bootstrap', $uri . 'vendor/bootstrap.bundle.min.js', array(), '5.3.3', $defer );
		wp_enqueue_script( 'gsap', $uri . 'vendor/gsap.min.js', array(), '3.13.0', $defer );
		wp_enqueue_script( 'gsap-scrolltrigger', $uri . 'vendor/ScrollTrigger.min.js', array( 'gsap' ), '3.13.0', $defer );
		wp_enqueue_script( 'splash-reach', $uri . 'js/splash.js', array( 'bootstrap', 'gsap-scrolltrigger' ), $v, $defer );

		// Bundle builder: load only where the pricing builder is on the page.
		$content = is_singular() ? (string) get_post_field( 'post_content', get_queried_object_id() ) : '';
		if ( is_page( 'pricing' ) || false !== strpos( $content, 'page-pricing' ) || false !== strpos( $content, 'id="builder"' ) ) {
			$data = file_get_contents( get_theme_file_path( 'assets/data/pricing.json' ) ); // phpcs:ignore WordPress.WP.AlternativeFunctions
			wp_enqueue_script( 'splash-reach-pricing', $uri . 'js/pricing.js', array( 'splash-reach' ), $v, $defer );
			wp_add_inline_script( 'splash-reach-pricing', 'window.SR_DATA=' . $data . ';', 'before' );
		}
	}
);

/**
 * Before first paint: mark JS on, and show the splash loader on first visit / page transitions.
 */
add_action(
	'wp_head',
	function () {
		?>
<script>
(function(d){d.classList.add('js');
if(window.matchMedia('(prefers-reduced-motion: reduce)').matches||document.body&&document.body.classList.contains('wp-admin'))return;
try{if(!sessionStorage.getItem('sr-seen')||sessionStorage.getItem('sr-trans')){d.classList.add('is-loading');}
sessionStorage.setItem('sr-seen','1');sessionStorage.removeItem('sr-trans');}catch(e){}})(document.documentElement);
</script>
<meta name="theme-color" content="#101827">
<link rel="icon" type="image/png" sizes="32x32" href="<?php echo esc_url( get_theme_file_uri( 'assets/brand/favicon-32.png' ) ); ?>">
<link rel="apple-touch-icon" href="<?php echo esc_url( get_theme_file_uri( 'assets/brand/favicon-180.png' ) ); ?>">
		<?php
	},
	1
);

/**
 * On activation: create the Splash Reach pages (once), set the home and blog pages.
 * Each page holds a reference to its full-page pattern, so it renders from the theme until you edit it.
 */
function splash_reach_setup_pages() {
	if ( get_option( 'splash_reach_pages_created' ) ) {
		return;
	}
	$pages = array(
		'home'         => array( 'Home', 'page-home' ),
		'services'     => array( 'Services', 'page-services' ),
		'pricing'      => array( 'Pricing', 'page-pricing' ),
		'who-we-help'  => array( 'Who we help', 'page-who-we-help' ),
		'about'        => array( 'About', 'page-about' ),
		'case-studies' => array( 'Case studies', 'page-case-studies' ),
		'resources'    => array( 'Resources', 'page-resources' ),
		'contact'      => array( 'Contact', 'page-contact' ),
		'blog'         => array( 'Blog', '' ),
	);
	$ids = array();
	foreach ( $pages as $slug => $def ) {
		$existing = get_page_by_path( $slug );
		if ( $existing ) {
			$ids[ $slug ] = $existing->ID;
			continue;
		}
		$content      = $def[1] ? '<!-- wp:pattern {"slug":"splash-reach/' . $def[1] . '"} /-->' : '';
		$ids[ $slug ] = wp_insert_post(
			array(
				'post_type'     => 'page',
				'post_status'   => 'publish',
				'post_title'    => $def[0],
				'post_name'     => $slug,
				'post_content'  => $content,
				'page_template' => $def[1] ? 'page-canvas' : '',
			)
		);
	}
	if ( ! empty( $ids['home'] ) && ! is_wp_error( $ids['home'] ) ) {
		update_option( 'show_on_front', 'page' );
		update_option( 'page_on_front', $ids['home'] );
	}
	if ( ! empty( $ids['blog'] ) && ! is_wp_error( $ids['blog'] ) ) {
		update_option( 'page_for_posts', $ids['blog'] );
	}
	update_option( 'splash_reach_pages_created', 1 );
}
add_action( 'after_switch_theme', 'splash_reach_setup_pages' );
""")

write("readme.txt", f"""=== Splash Reach ===
Contributors: tresundios
Requires at least: 6.6
Tested up to: 7.1
Requires PHP: 7.4
Stable tag: {VERSION}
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
""")

# source for regeneration
os.makedirs(os.path.join(OUT, "source"), exist_ok=True)
for f in ("build.py", "wp_build.py", "data.py", "icon_inner.svg"):
    shutil.copy(os.path.join(HERE, f), os.path.join(OUT, "source", f))
# drop static-only files the theme doesn't need
shutil.rmtree(os.path.join(OUT, "assets/vendor/fonts/fonts.css"), ignore_errors=True)
if os.path.exists(os.path.join(OUT, "assets/vendor/fonts/fonts.css")):
    os.remove(os.path.join(OUT, "assets/vendor/fonts/fonts.css"))

# screenshot.png (1200x900) is added by the test script
print("theme written to", OUT)
