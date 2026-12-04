<?php
/**
 * One-time seed data for the Splash Reach custom post types.
 *
 * Populates Services, Pricing Plans, Who We Help and Work/Resources with
 * the studio's existing content so the site looks unchanged the moment the
 * custom post types go live, while becoming fully editable from wp-admin.
 *
 * @package splash-reach
 */

if ( ! defined( 'ABSPATH' ) ) {
	exit;
}

/**
 * Insert one CPT post with its Splash Reach meta fields.
 */
function splash_reach_seed_post( $post_type, $title, $excerpt, $meta, $order, $term = null ) {
	$post_id = wp_insert_post(
		array(
			'post_type'    => $post_type,
			'post_status'  => 'publish',
			'post_title'   => $title,
			'post_excerpt' => $excerpt,
			'menu_order'   => $order,
		)
	);

	if ( is_wp_error( $post_id ) || ! $post_id ) {
		return;
	}

	foreach ( $meta as $key => $value ) {
		update_post_meta( $post_id, '_sr_' . $key, $value );
	}

	if ( $term ) {
		wp_set_object_terms( $post_id, $term, 'sr_pricing_group' );
	}
}

/**
 * Seed Services.
 */
function splash_reach_seed_services() {
	$items = array(
		array( 'Website + Business Email', 'Your starter pack: a fast, mobile-first website and professional email on your own domain, live in a week.', array( 'price_label' => 'from ₹11,999', 'icon' => 'window-stack', 'accent' => '#FFB52E', 'anchor' => 'starter', 'features' => "5-page website\n5 email IDs @yourbusiness\nDomain, hosting, SSL" ) ),
		array( 'SEO & local search', 'Be the first name customers see on Google, Maps and now AI search, for the words they actually type.', array( 'price_label' => 'from ₹6,999/mo', 'icon' => 'search', 'accent' => '#08BBD5', 'anchor' => 'seo', 'features' => "Google Business Profile\nKeyword and on-page SEO\nAI search optimisation" ) ),
		array( 'Social media marketing', 'Consistent, local-first content in Tamil and English that builds trust before customers call.', array( 'price_label' => 'from ₹6,999/mo', 'icon' => 'chat-heart', 'accent' => '#F52F67', 'anchor' => 'smm', 'features' => "Content calendar\nReels and carousels\nCommunity replies" ) ),
		array( 'PPC: Google & Meta ads', "Tracking-first campaigns that turn ad clicks into qualified enquiries, calls and WhatsApp chats.", array( 'price_label' => 'from ₹6,999/mo', 'icon' => 'cursor', 'accent' => '#FF5638', 'anchor' => 'ppc', 'features' => "Google Search & Maps ads\nInstagram & Facebook ads\nConversion tracking" ) ),
		array( 'Content marketing', "Blogs, newsletters and guides that answer your customers' questions and rank for them.", array( 'price_label' => 'from ₹4,999/mo', 'icon' => 'pen', 'accent' => '#753DE6', 'anchor' => 'content', 'features' => "SEO articles\nEmail newsletters\nLead magnets" ) ),
		array( 'WhatsApp & automation', "Instant replies, reminders and follow-ups, so no enquiry goes cold while you're busy.", array( 'price_label' => 'from ₹9,999', 'icon' => 'whatsapp', 'accent' => '#101827', 'anchor' => '', 'features' => "WhatsApp Business setup\nAuto-replies and broadcasts\nCRM and lead tracking" ) ),
	);

	foreach ( $items as $i => $item ) {
		splash_reach_seed_post( 'sr_service', $item[0], $item[1], $item[2], $i );
	}
}

/**
 * Seed Pricing Plans (one card per plan/tier, grouped by pricing-group term).
 */
function splash_reach_seed_pricing() {
	$plans = array(
		// Website packages (one-time).
		array( 'website-packages', 'Starter', array( 'price' => '₹14,999', 'period' => 'one-time', 'features' => "Up to 5 pages\nWhatsApp button and form\nLive in 10 days" ) ),
		array( 'website-packages', 'Growth', array( 'price' => '₹29,999', 'period' => 'one-time', 'badge' => 'Most chosen', 'featured' => '1', 'features' => "Up to 10 pages\nSEO for 10 keywords\nLive in 15 days" ) ),
		array( 'website-packages', 'Premium', array( 'price' => '₹59,999', 'period' => 'one-time', 'features' => "15 pages, content written\n3 months of SEO\nLive in 25 days" ) ),
		// All-in-one growth plans (monthly).
		array( 'growth-plans', 'Local Visibility', array( 'price' => '₹9,999', 'period' => '/month', 'features' => "Google Business Profile\nDirectory listings\nMore Google reviews" ) ),
		array( 'growth-plans', 'Growth', array( 'price' => '₹19,999', 'period' => '/month', 'badge' => 'Popular', 'featured' => '1', 'features' => "All of Local Visibility\nTamil + English posts\nMeta ads management" ) ),
		array( 'growth-plans', 'Performance', array( 'price' => '₹39,999', 'period' => '/month', 'features' => "All of Growth\nGoogle Ads + SEO\nWhatsApp automation" ) ),
		// SEO tiers.
		array( 'seo-tiers', 'Spark', array( 'price' => '₹6,999', 'period' => '/month', 'icon' => 'search', 'accent' => '#08BBD5', 'features' => "Local SEO for 1 location\n10 target keywords\nGoogle Business Profile posts weekly\nMonthly ranking report" ) ),
		array( 'seo-tiers', 'Wave', array( 'price' => '₹12,999', 'period' => '/month', 'icon' => 'search', 'accent' => '#08BBD5', 'badge' => 'best value', 'featured' => '1', 'features' => "Up to 25 keywords\nOn-page and technical SEO fixes\n4 quality backlinks a month\nReview-generation system" ) ),
		array( 'seo-tiers', 'Surge', array( 'price' => '₹21,999', 'period' => '/month', 'icon' => 'search', 'accent' => '#08BBD5', 'features' => "Up to 50 keywords, 3 locations\nAI search (ChatGPT, Gemini) optimisation\nDigital PR and 8 links a month\nFortnightly strategy call" ) ),
		// Social media tiers.
		array( 'smm-tiers', 'Spark', array( 'price' => '₹6,999', 'period' => '/month', 'icon' => 'chat-heart', 'accent' => '#F52F67', 'features' => "2 platforms (Instagram + Facebook)\n12 designed posts a month\nTamil or English captions\nMonthly insights report" ) ),
		array( 'smm-tiers', 'Wave', array( 'price' => '₹11,999', 'period' => '/month', 'icon' => 'chat-heart', 'accent' => '#F52F67', 'badge' => 'best value', 'featured' => '1', 'features' => "3 platforms incl. LinkedIn or YouTube\n16 posts + 4 reels a month\nTamil + English\nComment and DM replies" ) ),
		array( 'smm-tiers', 'Surge', array( 'price' => '₹18,999', 'period' => '/month', 'icon' => 'chat-heart', 'accent' => '#F52F67', 'features' => "4 platforms\n24 posts + 8 reels + stories\nMonthly shoot-day plan\nInfluencer outreach (5 a month)" ) ),
		// PPC tiers.
		array( 'ppc-tiers', 'Spark', array( 'price' => '₹6,999', 'period' => '/month', 'icon' => 'cursor', 'accent' => '#FF5638', 'features' => "Google or Meta (1 platform)\nAd spend up to ₹25,000/mo\nConversion and call tracking\nMonthly report" ) ),
		array( 'ppc-tiers', 'Wave', array( 'price' => '₹11,999', 'period' => '/month', 'icon' => 'cursor', 'accent' => '#FF5638', 'badge' => 'best value', 'featured' => '1', 'features' => "Google + Meta\nAd spend up to ₹75,000/mo\n2 new ad creatives a month\nWhatsApp lead tracking" ) ),
		array( 'ppc-tiers', 'Surge', array( 'price' => '₹18,999', 'period' => '/month', 'icon' => 'cursor', 'accent' => '#FF5638', 'features' => "Google + Meta + remarketing\nAd spend up to ₹2,00,000/mo\nLanding page A/B tests\nWeekly optimisation" ) ),
		// Content tiers.
		array( 'content-tiers', 'Spark', array( 'price' => '₹4,999', 'period' => '/month', 'icon' => 'pen', 'accent' => '#753DE6', 'features' => "2 SEO blog articles a month\nTopic and keyword plan\nBasic images\nPublished on your site" ) ),
		array( 'content-tiers', 'Wave', array( 'price' => '₹8,999', 'period' => '/month', 'icon' => 'pen', 'accent' => '#753DE6', 'badge' => 'best value', 'featured' => '1', 'features' => "4 SEO articles a month\n1 email newsletter\nArticle to social carousel repurposing\nTamil or English" ) ),
		array( 'content-tiers', 'Surge', array( 'price' => '₹14,999', 'period' => '/month', 'icon' => 'pen', 'accent' => '#753DE6', 'features' => "8 articles (Tamil + English)\n2 newsletters a month\n1 lead magnet a quarter (guide or checklist)\nContent calendar and analytics" ) ),
	);

	$order_by_group = array();
	foreach ( $plans as $plan ) {
		list( $group, $title, $meta ) = $plan;
		$order_by_group[ $group ] = isset( $order_by_group[ $group ] ) ? $order_by_group[ $group ] + 1 : 0;
		splash_reach_seed_post( 'sr_pricing', $title, '', $meta, $order_by_group[ $group ], $group );
	}
}

/**
 * Seed Who We Help audiences.
 */
function splash_reach_seed_audiences() {
	$items = array(
		array( 'Patients search before they call.', 'Dental, physio, skin, diagnostics and multi-speciality clinics. We make sure you show up for "near me" searches, look trustworthy on Google, and make booking an appointment one tap away.', array( 'eyebrow' => 'Healthcare clinics', 'index_label' => '01 · HEALTHCARE CLINICS', 'accent' => '#08BBD5', 'anchor' => 'health', 'tags' => "Google Business Profile\nReviews\nAppointment booking\nLocal SEO\nWhatsApp reminders\nPolicy-safe ads", 'bundle_name' => 'Clinic Care', 'bundle_price' => '₹12,599/month + Splash Starter ₹7,999' ) ),
		array( 'Your portfolio is your pitch.', 'Wedding photographers, event planners, studios and decorators. Reels that stop the scroll, a portfolio site that loads fast, and Meta lead ads timed for the wedding and festival seasons.', array( 'eyebrow' => 'Event & photography', 'index_label' => '02 · EVENT & PHOTOGRAPHY', 'accent' => '#F52F67', 'anchor' => 'events', 'tags' => "Instagram reels\nPortfolio website\nMeta lead ads\nSeasonal campaigns\nInfluencer collabs", 'bundle_name' => 'Shutter & Stage', 'bundle_price' => '₹17,099/month + Splash Starter ₹7,999' ) ),
		array( "Win parents' trust before admissions open.", "Schools, colleges, coaching centres and study-abroad consultants. Admission-season campaigns, course landing pages and content that answers parents' and students' questions in Tamil and English.", array( 'eyebrow' => 'Education', 'index_label' => '03 · EDUCATION', 'accent' => '#753DE6', 'anchor' => 'edu', 'tags' => "Admissions campaigns\nCourse landing pages\nGoogle Ads\nYouTube\nParent newsletters", 'bundle_name' => 'Admissions Season', 'bundle_price' => '₹20,399/month' ) ),
		array( 'Small business. Big-brand presence.', 'Restaurants, salons, retailers, builders and local services. A proper website with your own business email, a Google profile that gets found, and ads that bring enquiries, not just clicks.', array( 'eyebrow' => 'Small business owners', 'index_label' => '04 · SMALL BUSINESS OWNERS', 'accent' => '#FFB52E', 'anchor' => 'smb', 'tags' => "Website + email\nGoogle Maps\nWhatsApp catalogue\nLocal ads\nFestival offers", 'bundle_name' => 'Local Hero', 'bundle_price' => '₹12,599/month + Splash Starter ₹7,999', 'dark_text' => '1' ) ),
	);

	foreach ( $items as $i => $item ) {
		splash_reach_seed_post( 'sr_audience', $item[0], $item[1], $item[2], $i );
	}
}

/**
 * Seed Work / case studies.
 */
function splash_reach_seed_work() {
	$url   = 'https://tresundios.in/work/';
	$items = array(
		array( 'Maria Beauty Care', 'Salon website with online appointment booking and a portfolio gallery. Nagercoil.', array( 'accent' => '#F52F67', 'monogram' => 'MB', 'tags_label' => 'Web · Branding', 'filter_tags' => 'web,branding', 'url' => $url ) ),
		array( 'The Delightful Pantry', 'Logo, brochure, merch and a WooCommerce store for a botanical syrup brand. Australia.', array( 'accent' => '#FFB52E', 'monogram' => 'DP', 'tags_label' => 'E-commerce · Brand', 'filter_tags' => 'ecommerce,branding', 'url' => $url ) ),
		array( "St. Anne's Church", 'Bilingual Tamil and English parish website with live-streamed Mass, since 1910.', array( 'accent' => '#753DE6', 'monogram' => 'SA', 'tags_label' => 'Web · Tamil + English', 'filter_tags' => 'web', 'url' => $url ) ),
		array( 'RoboMed Innovations', 'B2B medical device website redesign with device portfolio pages. Six weeks.', array( 'accent' => '#08BBD5', 'monogram' => 'RM', 'tags_label' => 'Web · Healthcare', 'filter_tags' => 'web,health', 'url' => $url ) ),
		array( 'LàmViệc360', 'Brand identity with a 33-page brand guideline for a Vietnamese job portal.', array( 'accent' => '#FF5638', 'monogram' => 'LV', 'tags_label' => 'Branding', 'filter_tags' => 'branding', 'url' => $url ) ),
		array( 'Life Insurance NI', 'Lead-generation landing page for a UK insurance adviser. Ongoing.', array( 'accent' => '#101827', 'monogram' => 'NI', 'tags_label' => 'Lead generation', 'filter_tags' => 'leads,web', 'url' => $url ) ),
		array( 'Beyon Education', 'Study-abroad web platform for a Netherlands education consultancy. Five months.', array( 'accent' => '#753DE6', 'monogram' => 'BE', 'tags_label' => 'Web · Education', 'filter_tags' => 'web,edu', 'url' => $url ) ),
		array( 'TEF Kuwait Walkathon', 'Flutter app with step tracking and live leaderboards for a 30-day community challenge.', array( 'accent' => '#F52F67', 'monogram' => 'TW', 'tags_label' => 'Events · App', 'filter_tags' => 'events,app', 'url' => $url ) ),
		array( 'UptownIndia UK', 'Tea e-commerce store built in three months.', array( 'accent' => '#FF5638', 'monogram' => 'UI', 'tags_label' => 'E-commerce', 'filter_tags' => 'ecommerce', 'url' => $url ) ),
	);

	foreach ( $items as $i => $item ) {
		splash_reach_seed_post( 'sr_work', $item[0], $item[1], $item[2], $i );
	}
}

/**
 * Seed Resources.
 */
function splash_reach_seed_resources() {
	$url   = 'https://tresundios.com/resources/';
	$items = array(
		array( 'Website launch checklist', 'Everything to check before a new site goes live: content, SEO, speed, forms, analytics and security.', array( 'badge' => 'CHECKLIST · 3 MIN READ', 'icon' => 'list-check', 'accent' => '#FFB52E', 'url' => $url, 'cta_label' => 'Read on tresundios.com' ) ),
		array( 'From launch to leads: a 90-day marketing plan', 'A week-by-week plan for your first three months: brand, local search, content and first paid campaigns.', array( 'badge' => 'WHITEPAPER · DOWNLOAD', 'icon' => 'journal-richtext', 'accent' => '#753DE6', 'url' => $url, 'cta_label' => 'Read on tresundios.com' ) ),
		array( 'Set up and optimise your Google Business Profile', 'A step-by-step guide to claiming, completing and keeping your profile current.', array( 'badge' => 'GUIDE · 6 MIN READ', 'icon' => 'geo-alt', 'accent' => '#08BBD5', 'url' => $url, 'cta_label' => 'Read on tresundios.com' ) ),
		array( 'How much does a website cost?', 'What drives the price, what each type of site costs, and the running costs to plan for.', array( 'badge' => 'GUIDE · 5 MIN READ', 'icon' => 'currency-rupee', 'accent' => '#F52F67', 'url' => $url, 'cta_label' => 'Read on tresundios.com' ) ),
		array( 'Digital presence for SMEs: a practical playbook', 'Building a brand, website and marketing engine on an SME budget.', array( 'badge' => 'WHITEPAPER · DOWNLOAD', 'icon' => 'book', 'accent' => '#FF5638', 'url' => $url, 'cta_label' => 'Read on tresundios.com' ) ),
		array( 'Monthly social media calendar (Tamil + English)', 'A fill-in calendar with festival dates for Tamil Nadu businesses.', array( 'badge' => 'TEMPLATE · COMING SOON', 'icon' => 'calendar3', 'accent' => '#101827', 'url' => $url, 'cta_label' => 'Read on tresundios.com' ) ),
	);

	foreach ( $items as $i => $item ) {
		splash_reach_seed_post( 'sr_resource', $item[0], $item[1], $item[2], $i );
	}
}

/**
 * Run every seeder once, each independently gated so re-running is harmless.
 */
function splash_reach_seed_content() {
	if ( ! get_option( 'splash_reach_seeded_services' ) && 0 === count( get_posts( array( 'post_type' => 'sr_service', 'posts_per_page' => 1, 'post_status' => 'any' ) ) ) ) {
		splash_reach_seed_services();
		update_option( 'splash_reach_seeded_services', 1 );
	}
	if ( ! get_option( 'splash_reach_seeded_pricing' ) && 0 === count( get_posts( array( 'post_type' => 'sr_pricing', 'posts_per_page' => 1, 'post_status' => 'any' ) ) ) ) {
		splash_reach_seed_pricing();
		update_option( 'splash_reach_seeded_pricing', 1 );
	}
	if ( ! get_option( 'splash_reach_seeded_audiences' ) && 0 === count( get_posts( array( 'post_type' => 'sr_audience', 'posts_per_page' => 1, 'post_status' => 'any' ) ) ) ) {
		splash_reach_seed_audiences();
		update_option( 'splash_reach_seeded_audiences', 1 );
	}
	if ( ! get_option( 'splash_reach_seeded_work' ) && 0 === count( get_posts( array( 'post_type' => 'sr_work', 'posts_per_page' => 1, 'post_status' => 'any' ) ) ) ) {
		splash_reach_seed_work();
		update_option( 'splash_reach_seeded_work', 1 );
	}
	if ( ! get_option( 'splash_reach_seeded_resources' ) && 0 === count( get_posts( array( 'post_type' => 'sr_resource', 'posts_per_page' => 1, 'post_status' => 'any' ) ) ) ) {
		splash_reach_seed_resources();
		update_option( 'splash_reach_seeded_resources', 1 );
	}
}
add_action( 'init', 'splash_reach_seed_content', 25 );
