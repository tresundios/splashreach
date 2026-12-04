<?php
/**
 * Splash Reach custom content types.
 *
 * Registers one admin-manageable "category" (custom post type) for each
 * dynamic section of the site: Services, Pricing Plans, Who We Help,
 * Work and Resources. Insights reuses WordPress' built-in Posts.
 *
 * @package splash-reach
 */

if ( ! defined( 'ABSPATH' ) ) {
	exit;
}

/**
 * Register the custom post types.
 */
function splash_reach_register_post_types() {
	register_post_type(
		'sr_service',
		array(
			'label'        => __( 'Services', 'splash-reach' ),
			'labels'       => array(
				'name'          => __( 'Services', 'splash-reach' ),
				'singular_name' => __( 'Service', 'splash-reach' ),
				'add_new_item'  => __( 'Add New Service', 'splash-reach' ),
				'edit_item'     => __( 'Edit Service', 'splash-reach' ),
			),
			'public'              => false,
			'show_ui'             => true,
			'show_in_menu'        => true,
			'show_in_rest'        => true,
			'publicly_queryable'  => false,
			'exclude_from_search' => true,
			'menu_icon'           => 'dashicons-admin-tools',
			'menu_position'       => 25,
			'supports'            => array( 'title', 'editor', 'excerpt', 'page-attributes' ),
		)
	);

	register_post_type(
		'sr_pricing',
		array(
			'label'        => __( 'Pricing Plans', 'splash-reach' ),
			'labels'       => array(
				'name'          => __( 'Pricing Plans', 'splash-reach' ),
				'singular_name' => __( 'Pricing Plan', 'splash-reach' ),
				'add_new_item'  => __( 'Add New Pricing Plan', 'splash-reach' ),
				'edit_item'     => __( 'Edit Pricing Plan', 'splash-reach' ),
			),
			'public'              => false,
			'show_ui'             => true,
			'show_in_menu'        => true,
			'show_in_rest'        => true,
			'publicly_queryable'  => false,
			'exclude_from_search' => true,
			'menu_icon'           => 'dashicons-tag',
			'menu_position'       => 26,
			'supports'            => array( 'title', 'editor', 'page-attributes' ),
		)
	);

	register_post_type(
		'sr_audience',
		array(
			'label'        => __( 'Who We Help', 'splash-reach' ),
			'labels'       => array(
				'name'          => __( 'Who We Help', 'splash-reach' ),
				'singular_name' => __( 'Audience', 'splash-reach' ),
				'add_new_item'  => __( 'Add New Audience', 'splash-reach' ),
				'edit_item'     => __( 'Edit Audience', 'splash-reach' ),
			),
			'public'              => false,
			'show_ui'             => true,
			'show_in_menu'        => true,
			'show_in_rest'        => true,
			'publicly_queryable'  => false,
			'exclude_from_search' => true,
			'menu_icon'           => 'dashicons-groups',
			'menu_position'       => 27,
			'supports'            => array( 'title', 'editor', 'page-attributes' ),
		)
	);

	register_post_type(
		'sr_work',
		array(
			'label'        => __( 'Work', 'splash-reach' ),
			'labels'       => array(
				'name'          => __( 'Work', 'splash-reach' ),
				'singular_name' => __( 'Project', 'splash-reach' ),
				'add_new_item'  => __( 'Add New Project', 'splash-reach' ),
				'edit_item'     => __( 'Edit Project', 'splash-reach' ),
			),
			'public'              => false,
			'show_ui'             => true,
			'show_in_menu'        => true,
			'show_in_rest'        => true,
			'publicly_queryable'  => false,
			'exclude_from_search' => true,
			'menu_icon'           => 'dashicons-portfolio',
			'menu_position'       => 28,
			'supports'            => array( 'title', 'editor', 'excerpt', 'page-attributes' ),
		)
	);

	register_post_type(
		'sr_resource',
		array(
			'label'        => __( 'Resources', 'splash-reach' ),
			'labels'       => array(
				'name'          => __( 'Resources', 'splash-reach' ),
				'singular_name' => __( 'Resource', 'splash-reach' ),
				'add_new_item'  => __( 'Add New Resource', 'splash-reach' ),
				'edit_item'     => __( 'Edit Resource', 'splash-reach' ),
			),
			'public'              => false,
			'show_ui'             => true,
			'show_in_menu'        => true,
			'show_in_rest'        => true,
			'publicly_queryable'  => false,
			'exclude_from_search' => true,
			'menu_icon'           => 'dashicons-media-document',
			'menu_position'       => 29,
			'supports'            => array( 'title', 'editor', 'excerpt', 'page-attributes' ),
		)
	);

	register_taxonomy(
		'sr_pricing_group',
		'sr_pricing',
		array(
			'label'             => __( 'Pricing Group', 'splash-reach' ),
			'hierarchical'      => true,
			'show_in_rest'      => true,
			'show_admin_column' => true,
			'rewrite'           => false,
		)
	);
}
add_action( 'init', 'splash_reach_register_post_types' );

/**
 * Pricing group taxonomy terms used to place plans into the right section.
 */
function splash_reach_pricing_groups() {
	return array(
		'website-packages' => __( 'Website Packages (one-time)', 'splash-reach' ),
		'growth-plans'      => __( 'All-in-One Growth Plans (monthly)', 'splash-reach' ),
		'seo-tiers'         => __( 'SEO Tiers', 'splash-reach' ),
		'smm-tiers'         => __( 'Social Media Tiers', 'splash-reach' ),
		'ppc-tiers'         => __( 'PPC Ads Tiers', 'splash-reach' ),
		'content-tiers'     => __( 'Content Marketing Tiers', 'splash-reach' ),
	);
}

/**
 * Create the default pricing-group terms once.
 */
function splash_reach_register_pricing_terms() {
	foreach ( splash_reach_pricing_groups() as $slug => $label ) {
		if ( ! term_exists( $slug, 'sr_pricing_group' ) ) {
			wp_insert_term( $label, 'sr_pricing_group', array( 'slug' => $slug ) );
		}
	}
}
add_action( 'init', 'splash_reach_register_pricing_terms', 20 );

/**
 * Field definitions per post type, rendered and saved by a single generic meta box.
 */
function splash_reach_cpt_field_groups() {
	return array(
		'sr_service'  => array(
			array(
				'key'         => 'price_label',
				'label'       => __( 'Price label', 'splash-reach' ),
				'type'        => 'text',
				'placeholder' => 'from ₹6,999/mo',
			),
			array(
				'key'         => 'icon',
				'label'       => __( 'Bootstrap icon name (without the bi- prefix)', 'splash-reach' ),
				'type'        => 'text',
				'placeholder' => 'search',
			),
			array(
				'key'     => 'accent',
				'label'   => __( 'Accent color', 'splash-reach' ),
				'type'    => 'color',
				'default' => '#08BBD5',
			),
			array(
				'key'         => 'anchor',
				'label'       => __( 'Section anchor on the Services page (leave blank to link to Contact)', 'splash-reach' ),
				'type'        => 'text',
				'placeholder' => 'seo',
			),
			array(
				'key'   => 'features',
				'label' => __( 'Feature list (one per line)', 'splash-reach' ),
				'type'  => 'textarea',
			),
		),
		'sr_pricing'  => array(
			array(
				'key'         => 'price',
				'label'       => __( 'Price', 'splash-reach' ),
				'type'        => 'text',
				'placeholder' => '₹14,999',
			),
			array(
				'key'         => 'period',
				'label'       => __( 'Billing period', 'splash-reach' ),
				'type'        => 'text',
				'placeholder' => 'one-time or /month',
			),
			array(
				'key'         => 'badge',
				'label'       => __( 'Badge (optional, e.g. "Most chosen")', 'splash-reach' ),
				'type'        => 'text',
				'placeholder' => 'Most chosen',
			),
			array(
				'key'   => 'featured',
				'label' => __( 'Highlight this plan', 'splash-reach' ),
				'type'  => 'checkbox',
			),
			array(
				'key'         => 'icon',
				'label'       => __( 'Bootstrap icon name (service tiers only, without the bi- prefix)', 'splash-reach' ),
				'type'        => 'text',
				'placeholder' => 'search',
			),
			array(
				'key'     => 'accent',
				'label'   => __( 'Accent color (service tiers only)', 'splash-reach' ),
				'type'    => 'color',
				'default' => '#08BBD5',
			),
			array(
				'key'     => 'cta_label',
				'label'   => __( 'Button label', 'splash-reach' ),
				'type'    => 'text',
				'default' => 'Get started',
			),
			array(
				'key'         => 'cta_url',
				'label'       => __( 'Button URL (leave blank to link to Contact)', 'splash-reach' ),
				'type'        => 'url',
				'placeholder' => 'https://',
			),
			array(
				'key'   => 'features',
				'label' => __( 'Feature list (one per line)', 'splash-reach' ),
				'type'  => 'textarea',
			),
		),
		'sr_audience' => array(
			array(
				'key'         => 'eyebrow',
				'label'       => __( 'Eyebrow label', 'splash-reach' ),
				'type'        => 'text',
				'placeholder' => 'Healthcare clinics',
			),
			array(
				'key'         => 'index_label',
				'label'       => __( 'Index label', 'splash-reach' ),
				'type'        => 'text',
				'placeholder' => '01 · HEALTHCARE CLINICS',
			),
			array(
				'key'     => 'accent',
				'label'   => __( 'Accent color', 'splash-reach' ),
				'type'    => 'color',
				'default' => '#08BBD5',
			),
			array(
				'key'         => 'anchor',
				'label'       => __( 'Section anchor', 'splash-reach' ),
				'type'        => 'text',
				'placeholder' => 'health',
			),
			array(
				'key'   => 'tags',
				'label' => __( 'Feature tags (one per line)', 'splash-reach' ),
				'type'  => 'textarea',
			),
			array(
				'key'         => 'bundle_name',
				'label'       => __( 'Suggested bundle name', 'splash-reach' ),
				'type'        => 'text',
				'placeholder' => 'Clinic Care',
			),
			array(
				'key'         => 'bundle_price',
				'label'       => __( 'Suggested bundle price', 'splash-reach' ),
				'type'        => 'text',
				'placeholder' => '₹12,599/month + Splash Starter ₹7,999',
			),
			array(
				'key'         => 'cta_label',
				'label'       => __( 'Button label (optional override, defaults to "See the [bundle] bundle")', 'splash-reach' ),
				'type'        => 'text',
				'placeholder' => '',
			),
			array(
				'key'   => 'dark_text',
				'label' => __( 'Use dark text on the accent panel (for light accent colors)', 'splash-reach' ),
				'type'  => 'checkbox',
			),
		),
		'sr_work'     => array(
			array(
				'key'     => 'accent',
				'label'   => __( 'Accent color', 'splash-reach' ),
				'type'    => 'color',
				'default' => '#08BBD5',
			),
			array(
				'key'         => 'monogram',
				'label'       => __( 'Monogram (1-2 letters shown on the card art)', 'splash-reach' ),
				'type'        => 'text',
				'placeholder' => 'MB',
			),
			array(
				'key'         => 'tags_label',
				'label'       => __( 'Tag label shown on the card', 'splash-reach' ),
				'type'        => 'text',
				'placeholder' => 'Web · Branding',
			),
			array(
				'key'         => 'filter_tags',
				'label'       => __( 'Filter tags, comma separated (web, ecommerce, branding, leads, health, edu, events)', 'splash-reach' ),
				'type'        => 'text',
				'placeholder' => 'web, branding',
			),
			array(
				'key'     => 'credit',
				'label'   => __( 'Credit label', 'splash-reach' ),
				'type'    => 'text',
				'default' => 'Tresundios',
			),
			array(
				'key'     => 'badge',
				'label'   => __( 'Badge text on the card art', 'splash-reach' ),
				'type'    => 'text',
				'default' => 'Full story soon',
			),
			array(
				'key'         => 'url',
				'label'       => __( 'Project URL', 'splash-reach' ),
				'type'        => 'url',
				'placeholder' => 'https://',
			),
		),
		'sr_resource' => array(
			array(
				'key'         => 'badge',
				'label'       => __( 'Badge', 'splash-reach' ),
				'type'        => 'text',
				'placeholder' => 'CHECKLIST · 3 MIN READ',
			),
			array(
				'key'         => 'icon',
				'label'       => __( 'Bootstrap icon name (without the bi- prefix)', 'splash-reach' ),
				'type'        => 'text',
				'placeholder' => 'list-check',
			),
			array(
				'key'     => 'accent',
				'label'   => __( 'Accent color', 'splash-reach' ),
				'type'    => 'color',
				'default' => '#FFB52E',
			),
			array(
				'key'         => 'url',
				'label'       => __( 'Link URL', 'splash-reach' ),
				'type'        => 'url',
				'placeholder' => 'https://',
			),
			array(
				'key'     => 'cta_label',
				'label'   => __( 'Link label', 'splash-reach' ),
				'type'    => 'text',
				'default' => 'Read more',
			),
		),
	);
}

/**
 * Register the single generic meta box for each post type.
 */
function splash_reach_add_meta_boxes() {
	foreach ( splash_reach_cpt_field_groups() as $post_type => $fields ) {
		add_meta_box(
			'splash_reach_fields',
			__( 'Splash Reach details', 'splash-reach' ),
			'splash_reach_render_meta_box',
			$post_type,
			'normal',
			'high',
			array( 'fields' => $fields )
		);
	}
}
add_action( 'add_meta_boxes', 'splash_reach_add_meta_boxes' );

/**
 * Render the meta box fields.
 */
function splash_reach_render_meta_box( $post, $box ) {
	wp_nonce_field( 'splash_reach_save_meta', 'splash_reach_meta_nonce' );

	foreach ( $box['args']['fields'] as $field ) {
		$value = get_post_meta( $post->ID, '_sr_' . $field['key'], true );
		if ( '' === $value && isset( $field['default'] ) ) {
			$value = $field['default'];
		}
		$name = 'sr_field_' . $field['key'];

		echo '<p><label style="display:block;font-weight:600;margin-bottom:4px" for="' . esc_attr( $name ) . '">' . esc_html( $field['label'] ) . '</label>';

		switch ( $field['type'] ) {
			case 'textarea':
				echo '<textarea id="' . esc_attr( $name ) . '" name="' . esc_attr( $name ) . '" rows="4" class="widefat">' . esc_textarea( $value ) . '</textarea>';
				break;
			case 'checkbox':
				echo '<input type="checkbox" id="' . esc_attr( $name ) . '" name="' . esc_attr( $name ) . '" value="1" ' . checked( $value, '1', false ) . ' />';
				break;
			case 'color':
				echo '<input type="text" id="' . esc_attr( $name ) . '" name="' . esc_attr( $name ) . '" value="' . esc_attr( $value ) . '" class="widefat" placeholder="#000000" />';
				break;
			case 'url':
				echo '<input type="url" id="' . esc_attr( $name ) . '" name="' . esc_attr( $name ) . '" value="' . esc_attr( $value ) . '" class="widefat" placeholder="' . esc_attr( $field['placeholder'] ?? 'https://' ) . '" />';
				break;
			default:
				echo '<input type="text" id="' . esc_attr( $name ) . '" name="' . esc_attr( $name ) . '" value="' . esc_attr( $value ) . '" class="widefat"' . ( isset( $field['placeholder'] ) ? ' placeholder="' . esc_attr( $field['placeholder'] ) . '"' : '' ) . ' />';
		}
		echo '</p>';
	}
}

/**
 * Save the meta box fields.
 */
function splash_reach_save_meta_box( $post_id ) {
	$groups    = splash_reach_cpt_field_groups();
	$post_type = get_post_type( $post_id );

	if ( ! isset( $groups[ $post_type ] ) ) {
		return;
	}
	if ( ! isset( $_POST['splash_reach_meta_nonce'] ) || ! wp_verify_nonce( $_POST['splash_reach_meta_nonce'], 'splash_reach_save_meta' ) ) {
		return;
	}
	if ( defined( 'DOING_AUTOSAVE' ) && DOING_AUTOSAVE ) {
		return;
	}
	if ( ! current_user_can( 'edit_post', $post_id ) ) {
		return;
	}

	foreach ( $groups[ $post_type ] as $field ) {
		$name     = 'sr_field_' . $field['key'];
		$meta_key = '_sr_' . $field['key'];

		if ( 'checkbox' === $field['type'] ) {
			update_post_meta( $post_id, $meta_key, isset( $_POST[ $name ] ) ? '1' : '0' );
			continue;
		}
		if ( ! isset( $_POST[ $name ] ) ) {
			continue;
		}
		$raw = wp_unslash( $_POST[ $name ] );

		if ( 'textarea' === $field['type'] ) {
			update_post_meta( $post_id, $meta_key, sanitize_textarea_field( $raw ) );
		} elseif ( 'url' === $field['type'] ) {
			update_post_meta( $post_id, $meta_key, esc_url_raw( $raw ) );
		} else {
			update_post_meta( $post_id, $meta_key, sanitize_text_field( $raw ) );
		}
	}
}
add_action( 'save_post', 'splash_reach_save_meta_box' );

/**
 * Read a Splash Reach meta field with an optional fallback.
 */
function splash_reach_meta( $post_id, $key, $default = '' ) {
	$value = get_post_meta( $post_id, '_sr_' . $key, true );
	return '' !== $value ? $value : $default;
}

/**
 * Turn a newline-separated textarea value into an escaped <li> list.
 */
function splash_reach_feature_list( $text ) {
	$lines = array_filter( array_map( 'trim', explode( "\n", (string) $text ) ) );
	$out   = '';
	foreach ( $lines as $line ) {
		$out .= '<li>' . esc_html( $line ) . '</li>';
	}
	return $out;
}

/**
 * Turn a newline-separated textarea value into escaped pill badges.
 */
function splash_reach_pill_badges( $text ) {
	$lines = array_filter( array_map( 'trim', explode( "\n", (string) $text ) ) );
	$out   = '';
	foreach ( $lines as $line ) {
		$out .= '<span class="me-2 mb-2 d-inline-block px-3 py-2 rounded-pill" style="background:#fff;border:1px solid var(--line);font-size:.85rem;font-weight:600">' . esc_html( $line ) . '</span>';
	}
	return $out;
}

/**
 * Published posts of a given pricing group, ordered for display.
 */
function splash_reach_pricing_group_posts( $group_slug ) {
	return get_posts(
		array(
			'post_type'      => 'sr_pricing',
			'posts_per_page' => -1,
			'orderby'        => 'menu_order',
			'order'          => 'ASC',
			'tax_query'      => array( // phpcs:ignore WordPress.DB.SlowDBQuery.slow_db_query_tax_query
				array(
					'taxonomy' => 'sr_pricing_group',
					'field'    => 'slug',
					'terms'    => $group_slug,
				),
			),
		)
	);
}

/**
 * Render one tier/plan card ("tier" style, used for service tiers).
 */
function splash_reach_render_tier_card( $post ) {
	$icon     = splash_reach_meta( $post->ID, 'icon', 'check2-circle' );
	$accent   = splash_reach_meta( $post->ID, 'accent', '#08BBD5' );
	$price    = splash_reach_meta( $post->ID, 'price' );
	$period   = splash_reach_meta( $post->ID, 'period', '/month' );
	$badge    = splash_reach_meta( $post->ID, 'badge' );
	$featured = '1' === splash_reach_meta( $post->ID, 'featured', '0' );
	$features = splash_reach_feature_list( splash_reach_meta( $post->ID, 'features' ) );

	$badge_html = $badge ? ' <span class="guess" style="background:#101827;color:#fff">' . esc_html( $badge ) . '</span>' : '';

	return '<div class="col-md-4"><div class="tier' . ( $featured ? ' pop' : '' ) . '"><h4><i class="bi bi-' . esc_attr( $icon ) . '" style="color:' . esc_attr( $accent ) . '"></i>' . esc_html( get_the_title( $post ) ) . $badge_html . '</h4>'
		. '<div class="p">' . esc_html( $price ) . '<small> ' . esc_html( $period ) . '</small></div><ul>' . $features . '</ul></div></div>';
}

/**
 * Render a row of tier cards for a pricing group (SEO / SMM / PPC / Content tiers).
 */
function splash_reach_render_tier_row( $group_slug, $panel_classes = 'row g-3 svc-tiers', $data_reveal = ' data-reveal="stagger"' ) {
	$posts = splash_reach_pricing_group_posts( $group_slug );
	if ( ! $posts ) {
		return '';
	}
	$out = '<div class="' . esc_attr( $panel_classes ) . '"' . $data_reveal . '>';
	foreach ( $posts as $post ) {
		$out .= splash_reach_render_tier_card( $post );
	}
	$out .= '</div>';
	return $out;
}

/**
 * Render one price-card style plan (used for website packages / growth plans).
 */
function splash_reach_render_price_card( $post ) {
	$price      = splash_reach_meta( $post->ID, 'price' );
	$period     = splash_reach_meta( $post->ID, 'period', 'one-time' );
	$badge      = splash_reach_meta( $post->ID, 'badge' );
	$featured   = '1' === splash_reach_meta( $post->ID, 'featured', '0' );
	$features   = splash_reach_feature_list( splash_reach_meta( $post->ID, 'features' ) );
	$cta_label  = splash_reach_meta( $post->ID, 'cta_label', 'Get started' );
	$cta_url    = splash_reach_meta( $post->ID, 'cta_url' ) ?: splash_reach_url( 'contact' );
	$btn_class  = $featured ? 'btn-splash pink' : 'btn-ghost';
	$tag_html   = $badge ? '<span class="tag">' . esc_html( $badge ) . '</span>' : '';

	return '<div class="col-md-6 col-lg-4"><div class="price-card' . ( $featured ? ' feature' : '' ) . '" data-tilt>' . $tag_html
		. '<h3>' . esc_html( get_the_title( $post ) ) . '</h3><div class="price">' . esc_html( $price ) . '<small> ' . esc_html( $period ) . '</small></div>'
		. '<ul>' . $features . '</ul>'
		. '<a class="' . esc_attr( $btn_class ) . '" href="' . esc_url( $cta_url ) . '">' . esc_html( $cta_label ) . ' <i class="bi bi-arrow-right"></i></a></div></div>';
}

/**
 * Render a row of price cards for a pricing group (website packages / growth plans).
 */
function splash_reach_render_price_row( $group_slug ) {
	$posts = splash_reach_pricing_group_posts( $group_slug );
	if ( ! $posts ) {
		return '';
	}
	$out = '<div class="row g-4" data-reveal="stagger">';
	foreach ( $posts as $post ) {
		$out .= splash_reach_render_price_card( $post );
	}
	$out .= '</div>';
	return $out;
}

/**
 * Decorative blob artwork cycled across Who We Help and Work cards.
 * Purely visual variety; not admin-editable.
 */
function splash_reach_blob_paths() {
	return array(
		'<path d="M196.3,98.6 C198.5,110.5 172.5,132.9 159.4,142.6 C146.4,152.4 132.0,156.3 117.9,156.9 C103.7,157.5 87.4,150.5 74.6,146.1 C61.9,141.7 52.6,143.5 41.3,130.4 C30.0,117.3 1.2,80.6 6.7,67.5 C12.3,54.4 58.4,57.0 74.5,51.8 C90.6,46.7 91.3,33.6 103.2,36.8 C115.1,40.0 130.2,60.7 145.8,71.0 C161.3,81.3 194.0,86.7 196.3,98.6Z"/><circle cx="155.1" cy="16.3" r="7.5"/><circle cx="113.8" cy="195.0" r="4.0"/><circle cx="59.1" cy="205.8" r="5.8"/><circle cx="215.0" cy="92.1" r="4.3"/><circle cx="14.4" cy="138.1" r="6.5"/>',
		'<path d="M177.0,96.8 C176.2,110.0 154.3,137.8 143.1,148.3 C131.8,158.8 122.6,157.9 109.4,159.7 C96.2,161.5 78.9,165.8 63.8,159.0 C48.7,152.2 27.8,132.3 19.0,119.0 C10.1,105.8 3.8,95.7 10.7,79.4 C17.5,63.0 42.6,26.0 59.9,21.0 C77.2,15.9 99.7,41.2 114.3,49.2 C128.9,57.2 137.0,61.0 147.5,68.9 C158.0,76.9 177.7,83.6 177.0,96.8Z"/><circle cx="89.5" cy="5.3" r="7.0"/><circle cx="182.5" cy="181.2" r="7.1"/><circle cx="192.7" cy="88.3" r="4.9"/><circle cx="21.4" cy="26.2" r="4.1"/><circle cx="186.8" cy="26.1" r="4.8"/>',
		'<path d="M170.9,103.5 C168.8,116.7 167.7,130.2 156.2,138.6 C144.8,147.0 114.7,151.4 102.0,153.9 C89.3,156.3 88.5,157.5 80.0,153.2 C71.5,148.8 56.4,140.0 50.9,127.7 C45.4,115.5 42.2,92.3 46.9,79.7 C51.6,67.1 66.9,61.9 78.9,52.3 C91.0,42.7 104.4,21.0 119.4,22.1 C134.4,23.2 160.3,45.3 168.8,58.9 C177.4,72.4 173.0,90.2 170.9,103.5Z"/><circle cx="193.6" cy="165.1" r="6.6"/><circle cx="139.0" cy="-3.9" r="6.2"/><circle cx="200.4" cy="82.9" r="6.3"/><circle cx="151.7" cy="5.1" r="8.2"/><circle cx="2.5" cy="48.5" r="3.3"/>',
		'<path d="M189.7,85.4 C190.0,99.4 164.0,125.9 151.7,142.3 C139.4,158.6 129.6,181.7 116.1,183.5 C102.7,185.2 84.6,163.0 71.1,152.8 C57.6,142.6 41.8,134.0 35.1,122.4 C28.5,110.8 25.3,94.8 31.2,83.5 C37.2,72.1 57.5,62.9 70.9,54.4 C84.4,45.8 98.8,31.3 111.9,32.0 C125.0,32.7 136.7,49.7 149.6,58.6 C162.6,67.5 189.4,71.5 189.7,85.4Z"/><circle cx="189.2" cy="128.3" r="8.7"/><circle cx="152.9" cy="15.5" r="8.3"/><circle cx="6.2" cy="86.8" r="8.1"/><circle cx="-0.3" cy="41.2" r="7.1"/><circle cx="189.8" cy="160.3" r="7.7"/>',
		'<path d="M165.9,101.6 C165.8,113.6 164.7,129.5 154.0,138.6 C143.3,147.6 116.4,153.6 101.8,156.1 C87.2,158.5 76.3,159.2 66.3,153.3 C56.2,147.4 45.1,133.2 41.7,120.6 C38.3,107.9 40.6,88.5 45.9,77.4 C51.2,66.3 61.7,60.1 73.4,54.0 C85.0,47.9 102.0,38.6 115.6,40.6 C129.2,42.7 146.4,56.3 154.8,66.5 C163.2,76.7 166.0,89.6 165.9,101.6Z"/><circle cx="169.2" cy="162.8" r="8.9"/><circle cx="79.1" cy="195.3" r="8.4"/><circle cx="99.9" cy="4.8" r="4.9"/><circle cx="104.6" cy="199.0" r="3.0"/><circle cx="1.3" cy="84.6" r="5.4"/>',
		'<path d="M188.0,90.7 C186.7,103.4 151.3,128.4 137.5,141.9 C123.8,155.4 117.9,169.9 105.7,171.7 C93.6,173.6 75.7,160.3 64.7,153.1 C53.6,146.0 46.7,142.3 39.5,128.9 C32.3,115.4 16.5,86.3 21.7,72.5 C26.8,58.7 55.5,53.4 70.4,46.1 C85.4,38.8 98.9,25.3 111.4,28.6 C123.9,31.9 132.6,55.4 145.4,65.7 C158.1,76.1 189.3,78.1 188.0,90.7Z"/><circle cx="195.3" cy="66.3" r="4.0"/><circle cx="29.4" cy="164.7" r="8.0"/><circle cx="53.9" cy="13.6" r="8.7"/><circle cx="2.9" cy="126.5" r="8.3"/><circle cx="153.1" cy="183.3" r="5.5"/>',
		'<path d="M163.0,105.7 C164.2,125.2 182.5,152.8 174.2,164.0 C165.9,175.2 130.3,171.7 113.1,173.2 C95.9,174.7 86.8,180.5 71.0,172.9 C55.3,165.2 23.0,143.5 18.6,127.5 C14.2,111.4 37.9,91.7 44.8,76.6 C51.7,61.5 47.3,43.2 60.1,36.8 C72.9,30.3 103.6,36.2 121.5,38.0 C139.3,39.7 160.2,36.1 167.1,47.4 C174.1,58.7 161.9,86.3 163.0,105.7Z"/><circle cx="89.8" cy="-9.3" r="8.2"/><circle cx="9.3" cy="117.5" r="5.2"/><circle cx="-5.5" cy="79.9" r="4.8"/><circle cx="28.8" cy="174.7" r="8.4"/><circle cx="168.4" cy="166.6" r="8.6"/>',
		'<path d="M164.3,98.9 C163.5,114.9 156.6,129.7 148.9,140.0 C141.1,150.3 131.2,160.1 117.8,160.7 C104.3,161.4 81.5,148.4 68.3,143.8 C55.1,139.2 45.2,142.6 38.5,133.0 C31.7,123.4 24.1,104.8 27.7,86.2 C31.3,67.5 47.8,33.1 59.9,21.1 C72.1,9.1 84.8,10.3 100.4,14.1 C116.1,17.9 142.9,30.0 153.6,44.1 C164.2,58.3 165.1,83.0 164.3,98.9Z"/><circle cx="-0.8" cy="123.2" r="8.1"/><circle cx="-7.9" cy="87.0" r="6.0"/><circle cx="45.7" cy="11.4" r="4.7"/><circle cx="217.9" cy="98.3" r="8.0"/><circle cx="73.7" cy="3.3" r="4.4"/>',
		'<path d="M166.8,94.4 C162.1,111.6 160.0,145.3 151.7,155.4 C143.3,165.4 130.8,150.4 116.7,154.4 C102.6,158.5 79.1,184.3 67.0,179.4 C54.8,174.5 49.3,142.8 43.9,125.1 C38.5,107.4 32.4,87.0 34.6,73.4 C36.8,59.7 43.0,50.0 57.1,43.2 C71.3,36.4 98.9,31.2 119.5,32.6 C140.0,34.0 172.5,41.4 180.4,51.7 C188.3,62.0 171.6,77.1 166.8,94.4Z"/><circle cx="161.5" cy="15.3" r="7.5"/><circle cx="5.1" cy="59.5" r="5.2"/><circle cx="9.4" cy="142.7" r="3.7"/><circle cx="147.8" cy="-2.1" r="8.9"/><circle cx="61.4" cy="0.8" r="7.5"/>',
	);
}

/**
 * Markup for one decorative blob, cycled by index, filled with the given color.
 */
function splash_reach_blob_svg( $index, $fill = '#ffffff', $class = 'blob' ) {
	$paths = splash_reach_blob_paths();
	$path  = $paths[ $index % count( $paths ) ];
	return '<svg class="' . esc_attr( $class ) . '" viewBox="-30 -30 260 260" aria-hidden="true" fill="' . esc_attr( $fill ) . '">' . $path . '</svg>';
}