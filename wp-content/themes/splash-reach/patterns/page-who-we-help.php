<?php
/**
 * Title: Splash Reach: Who we help page
 * Slug: splash-reach/page-who-we-help
 * Categories: splash-reach-pages
 */
?>
<!-- wp:html -->
<header class="page-hero">
  <svg class="paint" data-speed="1" data-rot="60" viewBox="-30 -30 260 260" aria-hidden="true" fill="#753DE6"><path d="M165.9,101.6 C165.8,113.6 164.7,129.5 154.0,138.6 C143.3,147.6 116.4,153.6 101.8,156.1 C87.2,158.5 76.3,159.2 66.3,153.3 C56.2,147.4 45.1,133.2 41.7,120.6 C38.3,107.9 40.6,88.5 45.9,77.4 C51.2,66.3 61.7,60.1 73.4,54.0 C85.0,47.9 102.0,38.6 115.6,40.6 C129.2,42.7 146.4,56.3 154.8,66.5 C163.2,76.7 166.0,89.6 165.9,101.6Z"/><circle cx="169.2" cy="162.8" r="8.9"/><circle cx="79.1" cy="195.3" r="8.4"/><circle cx="99.9" cy="4.8" r="4.9"/><circle cx="104.6" cy="199.0" r="3.0"/><circle cx="1.3" cy="84.6" r="5.4"/></svg>
  <div class="container">
    <nav class="crumbs" aria-label="Breadcrumb" data-reveal><a href="<?php echo esc_url( splash_reach_url( '' ) ); ?>">Home</a> / Who we help</nav>
    <span class="eyebrow mt-4" data-reveal>Who we help</span>
    <h1 data-split>Made for clinics, studios, <span class="serif t-purple">schools</span> and shops.</h1>
    <p class="lead-lg" data-reveal data-delay=".15">Built for SMEs from the ground up: clinics, schools, coaching centres, photographers, event planners, salons, restaurants and local service businesses.</p>
  </div>
</header>
<!-- /wp:html -->
<?php
$sr_audiences = get_posts( array( 'post_type' => 'sr_audience', 'posts_per_page' => -1, 'orderby' => 'menu_order', 'order' => 'ASC' ) );
foreach ( $sr_audiences as $sr_i => $sr_audience ) :
	$sr_anchor    = splash_reach_meta( $sr_audience->ID, 'anchor' );
	$sr_accent    = splash_reach_meta( $sr_audience->ID, 'accent', '#08BBD5' );
	$sr_dark_text = '1' === splash_reach_meta( $sr_audience->ID, 'dark_text', '0' );
	$sr_reversed  = 0 !== $sr_i % 2;
	$sr_bundle    = splash_reach_meta( $sr_audience->ID, 'bundle_name' );
	$sr_cta       = splash_reach_meta( $sr_audience->ID, 'cta_label' ) ?: ( 'See the ' . $sr_bundle . ' bundle' );
	?>
<!-- wp:html -->
<section class="section-sm"<?php echo $sr_anchor ? ' id="' . esc_attr( $sr_anchor ) . '"' : ''; ?>>
  <div class="container"><div class="row g-5 align-items-center">
    <div class="col-lg-6<?php echo $sr_reversed ? ' order-lg-2' : ' '; ?>" data-reveal="<?php echo $sr_reversed ? 'right' : 'left'; ?>">
      <div class="aud-panel w-100<?php echo $sr_dark_text ? ' dark-text' : ''; ?>" style="--c:<?php echo esc_attr( $sr_accent ); ?>;min-height:440px">
        <?php echo splash_reach_blob_svg( $sr_i, $sr_dark_text ? '#101827' : '#ffffff' ); // phpcs:ignore WordPress.Security.EscapeOutput.OutputNotEscaped ?>
        <span class="idx"><?php echo esc_html( splash_reach_meta( $sr_audience->ID, 'index_label' ) ); ?></span><h2 class="big"><?php echo esc_html( get_the_title( $sr_audience ) ); ?></h2>
        <div class="mt-auto"><span class="small" style="opacity:.8">Suggested bundle</span><div style="font-size:2.4rem;font-weight:800;letter-spacing:-.04em"><?php echo esc_html( $sr_bundle ); ?></div>
        <div style="opacity:.85"><?php echo esc_html( splash_reach_meta( $sr_audience->ID, 'bundle_price' ) ); ?></div></div>
      </div>
    </div>
    <div class="col-lg-6">
      <span class="eyebrow" data-reveal><?php echo esc_html( splash_reach_meta( $sr_audience->ID, 'eyebrow' ) ); ?></span>
      <h3 class="mt-3 mb-3" style="font-size:clamp(1.8rem,3.4vw,2.8rem)" data-split><?php echo esc_html( get_the_title( $sr_audience ) ); ?></h3>
      <p class="t-slate" data-reveal><?php echo esc_html( $sr_audience->post_excerpt ); ?></p>
      <div class="my-4" data-reveal><?php echo splash_reach_pill_badges( splash_reach_meta( $sr_audience->ID, 'tags' ) ); // phpcs:ignore WordPress.Security.EscapeOutput.OutputNotEscaped ?></div>
      <a class="btn-splash" href="<?php echo esc_url( splash_reach_url( 'pricing' ) ); ?>#builder" data-reveal><?php echo esc_html( $sr_cta ); ?> <i class="bi bi-arrow-right"></i></a>
    </div>
  </div></div>
</section>
<!-- /wp:html -->
<?php endforeach; ?>
<!-- wp:html -->
<section class="section-sm">
  <div class="container">
    <div class="cta-splash grain" data-reveal="clip">
      <svg class="paint a" data-speed="1.2" data-rot="40" viewBox="-30 -30 260 260" aria-hidden="true" fill="#F52F67"><path d="M155.2,96.6 C158.1,108.8 159.0,119.3 154.4,133.3 C149.8,147.3 142.4,175.7 127.5,180.7 C112.7,185.7 84.6,171.1 65.3,163.4 C46.0,155.8 16.7,148.1 11.8,134.7 C7.0,121.4 26.4,98.3 36.3,83.6 C46.2,68.9 60.2,59.8 71.1,46.6 C81.9,33.4 90.5,2.1 101.6,4.3 C112.6,6.5 128.2,44.6 137.2,60.0 C146.1,75.4 152.3,84.4 155.2,96.6Z"/><circle cx="139.0" cy="11.5" r="6.5"/><circle cx="34.7" cy="22.1" r="6.3"/><circle cx="186.4" cy="136.0" r="4.2"/><circle cx="56.3" cy="6.6" r="4.9"/><circle cx="10.9" cy="46.9" r="4.8"/></svg><svg class="paint b" data-speed="-0.8" data-rot="-30" viewBox="-30 -30 260 260" aria-hidden="true" fill="#08BBD5"><path d="M163.7,94.2 C168.4,110.2 171.2,143.6 165.9,159.5 C160.6,175.4 148.2,188.2 132.1,189.5 C116.0,190.8 84.6,179.7 69.1,167.1 C53.6,154.6 44.8,128.0 39.2,114.3 C33.6,100.7 31.2,97.4 35.7,85.1 C40.2,72.9 55.4,49.5 66.3,40.6 C77.3,31.6 89.6,27.5 101.5,31.3 C113.5,35.1 127.6,53.0 137.9,63.4 C148.3,73.9 159.0,78.1 163.7,94.2Z"/><circle cx="-9.1" cy="118.9" r="8.3"/><circle cx="74.1" cy="-13.0" r="5.4"/><circle cx="132.6" cy="1.7" r="8.6"/><circle cx="168.4" cy="34.8" r="3.8"/><circle cx="124.1" cy="214.6" r="5.6"/></svg>
      <div class="ripples" aria-hidden="true"><i></i><i></i><i></i></div>
      <div class="row g-5 align-items-end position-relative">
        <div class="col-lg-7">
          <span class="eyebrow on-dark" style="color:rgba(255,255,255,.6)">Free, no obligation</span>
          <h2 class="mt-3 mb-4" data-split>Ready to make <span class="serif t-cyan">a splash?</span></h2>
          <p class="lead-lg" style="color:rgba(255,255,255,.7)">Share your website, store or Instagram page. Within 24 hours we send a short, practical review with three priority fixes, and which plan (if any) fits.</p>
        </div>
        <div class="col-lg-5 on-dark" style="background:transparent">
          <div class="free-check">
            <h3 class="h4 mb-3">Free Google check</h3>
            <p class="small mb-4" style="color:rgba(255,255,255,.7)">We check how your business shows up on Google and send you 3 specific fixes.</p>
            <div class="d-flex flex-wrap gap-2">
              <a class="btn-splash" href="https://wa.me/919840855590?text=Hi%20Splash%20Reach%2C%20I%27d%20like%20a%20free%20Google%20check" target="_blank" rel="noopener" data-magnetic><i class="bi bi-whatsapp"></i> WhatsApp us</a>
              <a class="btn-ghost" href="<?php echo esc_url( splash_reach_url( 'contact' ) ); ?>">Send details <i class="bi bi-arrow-right"></i></a>
            </div>
          </div>
        </div>
      </div>
    </div>
  </div>
</section>
<!-- /wp:html -->
