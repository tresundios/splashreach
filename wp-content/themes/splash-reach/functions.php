<?php
/**
 * Splash Reach block theme.
 *
 * @package splash-reach
 */

if ( ! defined( 'ABSPATH' ) ) {
	exit;
}

define( 'SPLASH_REACH_VERSION', wp_get_theme()->get( 'Version' ) );

require get_theme_file_path( 'inc/post-types.php' );
require get_theme_file_path( 'inc/seed-content.php' );

/**
 * URL of a Splash Reach page by slug ('' = home). Works with any permalink setting.
 */
function splash_reach_url( $slug = '' ) {
	if ( '' === $slug ) {
		return home_url( '/' );
	}
	if ( 'blog' === $slug ) {
		$slug = 'insights';
	}
	if ( 'insights' === $slug ) {
		$posts_page = (int) get_option( 'page_for_posts' );
		if ( $posts_page ) {
			return get_permalink( $posts_page );
		}
	}
	$page = get_page_by_path( $slug );
	if ( ! $page && 'work' === $slug ) {
		$page = get_page_by_path( 'case-studies' );
	}
	if ( ! $page && 'insights' === $slug ) {
		$page = get_page_by_path( 'blog' );
	}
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
 * On activation: create the Splash Reach pages (once), and set Home as front page.
 *
 * Services, Pricing, Who we help, Work and Resources each hold a reference to
 * their full-page pattern, which in turn queries the matching custom post
 * type (see inc/post-types.php) — so the page always reflects whatever is
 * added/edited in wp-admin. Insights has no content of its own: it is set as
 * the site's posts page, so it lists real WordPress posts.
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
		'work'         => array( 'Work', 'page-case-studies' ),
		'insights'     => array( 'Insights', '' ),
		'resources'    => array( 'Resources', 'page-resources' ),
		'contact'      => array( 'Contact', 'page-contact' ),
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
	if ( ! empty( $ids['insights'] ) && ! is_wp_error( $ids['insights'] ) ) {
		update_option( 'page_for_posts', $ids['insights'] );
	}
	update_option( 'splash_reach_pages_created', 1 );
}
add_action( 'after_switch_theme', 'splash_reach_setup_pages' );

/**
 * Keep Services/Pricing/Who we help/Work/Resources wired to their live
 * pattern (so the custom-post-type content shows up), align older slugs
 * (case-studies -> work, blog -> insights) and make Insights the posts page.
 */
function splash_reach_migrate_dynamic_pages() {
	if ( get_option( 'splash_reach_dynamic_cpt_migrated_v1' ) ) {
		return;
	}

	$rename_map = array(
		'case-studies' => array(
			'slug'  => 'work',
			'title' => 'Work',
		),
		'blog'         => array(
			'slug'  => 'insights',
			'title' => 'Insights',
		),
	);

	foreach ( $rename_map as $old_slug => $new_page ) {
		$existing_old = get_page_by_path( $old_slug );
		$existing_new = get_page_by_path( $new_page['slug'] );

		if ( $existing_old && ! $existing_new ) {
			wp_update_post(
				array(
					'ID'         => $existing_old->ID,
					'post_name'  => $new_page['slug'],
					'post_title' => $new_page['title'],
				)
			);
		}
	}

	$pattern_pages = array(
		'services'    => array( 'Services', 'splash-reach/page-services' ),
		'pricing'     => array( 'Pricing', 'splash-reach/page-pricing' ),
		'who-we-help' => array( 'Who we help', 'splash-reach/page-who-we-help' ),
		'work'        => array( 'Work', 'splash-reach/page-case-studies' ),
		'resources'   => array( 'Resources', 'splash-reach/page-resources' ),
	);

	foreach ( $pattern_pages as $slug => $page_def ) {
		$page        = get_page_by_path( $slug );
		$pattern_ref = '<!-- wp:pattern {"slug":"' . $page_def[1] . '"} /-->';

		if ( ! $page ) {
			wp_insert_post(
				array(
					'post_type'     => 'page',
					'post_status'   => 'publish',
					'post_title'    => $page_def[0],
					'post_name'     => $slug,
					'post_content'  => $pattern_ref,
					'page_template' => 'page-canvas',
				)
			);
			continue;
		}

		wp_update_post(
			array(
				'ID'            => $page->ID,
				'post_content'  => $pattern_ref,
				'page_template' => 'page-canvas',
			)
		);
	}

	$insights = get_page_by_path( 'insights' );
	if ( ! $insights ) {
		$insights_id = wp_insert_post(
			array(
				'post_type'   => 'page',
				'post_status' => 'publish',
				'post_title'  => 'Insights',
				'post_name'   => 'insights',
			)
		);
		if ( ! is_wp_error( $insights_id ) ) {
			$insights = get_post( $insights_id );
		}
	}
	if ( $insights ) {
		wp_update_post(
			array(
				'ID'            => $insights->ID,
				'post_content'  => '',
				'page_template' => '',
			)
		);
		update_option( 'page_for_posts', $insights->ID );
	}

	update_option( 'splash_reach_dynamic_cpt_migrated_v1', 1 );
}
add_action( 'init', 'splash_reach_migrate_dynamic_pages', 30 );
