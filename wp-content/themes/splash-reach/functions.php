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
