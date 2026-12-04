<?php
/**
 * Title: Splash Reach: Work page
 * Slug: splash-reach/page-case-studies
 * Categories: splash-reach-pages
 */
?>
<!-- wp:html -->
<header class="page-hero">
  <svg class="paint" data-speed="1" data-rot="60" viewBox="-30 -30 260 260" aria-hidden="true" fill="#FF5638"><path d="M197.4,86.0 C199.5,101.4 163.9,137.7 150.0,149.7 C136.2,161.7 129.8,157.7 114.4,158.0 C99.0,158.3 69.6,157.3 57.8,151.5 C46.0,145.7 46.6,135.0 43.6,123.1 C40.6,111.1 35.6,94.1 39.6,79.7 C43.5,65.3 54.5,43.6 67.2,36.6 C79.9,29.5 104.0,34.0 115.7,37.4 C127.5,40.8 123.9,48.8 137.5,56.9 C151.1,65.0 195.3,70.5 197.4,86.0Z"/><circle cx="98.2" cy="2.9" r="7.6"/><circle cx="15.5" cy="153.3" r="8.0"/><circle cx="190.9" cy="172.5" r="4.9"/><circle cx="36.9" cy="174.1" r="5.8"/><circle cx="153.6" cy="18.2" r="6.3"/></svg>
  <div class="container">
    <nav class="crumbs" aria-label="Breadcrumb" data-reveal><a href="<?php echo esc_url( splash_reach_url( '' ) ); ?>">Home</a> / Work</nav>
    <span class="eyebrow mt-4" data-reveal>Work</span>
    <h1 data-split>Proof, <span class="serif t-orange">not promises.</span></h1>
    <p class="lead-lg" data-reveal data-delay=".15">Splash Reach case studies are on the way. Until then, here is work from our parent studio, Tresundios: websites, stores, brands and apps for businesses in India and abroad.</p>
  </div>
</header>
<!-- /wp:html -->
<!-- wp:html -->
<section class="section-sm pt-0"><div class="container">
  <div class="chips mb-4" data-filter-group="#work-grid" data-reveal><button type="button" data-f="all" class="on">All</button><button type="button" data-f="web" class="">Websites</button><button type="button" data-f="ecommerce" class="">E-commerce</button><button type="button" data-f="branding" class="">Branding</button><button type="button" data-f="leads" class="">Lead gen</button><button type="button" data-f="health" class="">Healthcare</button><button type="button" data-f="edu" class="">Education</button><button type="button" data-f="events" class="">Events</button></div>
  <div class="row g-4" id="work-grid">
<?php
$sr_works = get_posts( array( 'post_type' => 'sr_work', 'posts_per_page' => -1, 'orderby' => 'menu_order', 'order' => 'ASC' ) );
foreach ( $sr_works as $sr_i => $sr_work ) :
	$sr_filter_tags = array_filter( array_map( 'trim', explode( ',', splash_reach_meta( $sr_work->ID, 'filter_tags' ) ) ) );
	$sr_url         = splash_reach_meta( $sr_work->ID, 'url' ) ?: '#';
	?><div class="col-md-6 col-lg-4 filter-item" data-tags="<?php echo esc_attr( implode( ' ', $sr_filter_tags ) ); ?>"><a class="work-card" href="<?php echo esc_url( $sr_url ); ?>" target="_blank" rel="noopener" data-tilt>
      <div class="work-art" style="--c:<?php echo esc_attr( splash_reach_meta( $sr_work->ID, 'accent', '#08BBD5' ) ); ?>"><span class="soon"><?php echo esc_html( splash_reach_meta( $sr_work->ID, 'badge', 'Full story soon' ) ); ?></span><?php echo splash_reach_blob_svg( $sr_i, '#ffffff', 'paint' ); // phpcs:ignore WordPress.Security.EscapeOutput.OutputNotEscaped ?><span class="mono"><?php echo esc_html( splash_reach_meta( $sr_work->ID, 'monogram' ) ); ?></span></div>
      <div class="work-body"><div class="tags"><span><?php echo esc_html( splash_reach_meta( $sr_work->ID, 'tags_label' ) ); ?></span><span class="by"><img src="<?php echo esc_url( get_theme_file_uri( 'assets/brand/tresundios-icon.png' ) ); ?>" alt="" width="14" height="13"><?php echo esc_html( splash_reach_meta( $sr_work->ID, 'credit', 'Tresundios' ) ); ?></span></div><h3><?php echo esc_html( get_the_title( $sr_work ) ); ?></h3><p><?php echo esc_html( $sr_work->post_excerpt ); ?></p></div></a></div>
<?php endforeach; ?>
  </div>
  <div class="placeholder-band mt-5" data-reveal><i class="bi bi-hourglass-split d-block fs-2 mb-2" style="color:var(--pink)"></i>
    <strong style="color:var(--navy)">Placeholder:</strong> Splash Reach marketing case studies (before/after rankings, leads, cost per enquiry) will be added here.
    Each card links to the full project on <a class="link-u" href="https://tresundios.in/work/" target="_blank" rel="noopener">tresundios.in</a> for now.
    <a class="d-block mt-3" href="https://tresundios.in/work/" target="_blank" rel="noopener"><img class="t-logo" src="<?php echo esc_url( get_theme_file_uri( 'assets/brand/tresundios-logo.png' ) ); ?>" alt="Tresundios" width="240" height="45"></a></div>
</div></section>
<!-- /wp:html -->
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
