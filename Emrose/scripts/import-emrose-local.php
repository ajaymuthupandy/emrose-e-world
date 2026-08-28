<?php
/**
 * Import Emrose Elementor JSON templates into demo-site.local
 * and publish them as a complete canvas site.
 */
if ( PHP_SAPI !== 'cli' ) {
	fwrite( STDERR, "CLI only\n" );
	exit( 1 );
}

$_SERVER['HTTP_HOST']   = 'demo-site.local';
$_SERVER['SERVER_NAME'] = 'demo-site.local';
$_SERVER['REQUEST_URI'] = '/';
$_SERVER['HTTPS']       = 'off';

define( 'WP_USE_THEMES', false );
require 'C:/Users/anura/Local Sites/demo-site/app/public/wp-load.php';

$admin = get_user_by( 'login', 'admin' );
if ( ! $admin ) {
	$admins = get_users( array( 'role' => 'administrator', 'number' => 1 ) );
	$admin  = $admins ? $admins[0] : null;
}
if ( ! $admin ) {
	fwrite( STDERR, "No administrator user found.\n" );
	exit( 1 );
}
wp_set_current_user( $admin->ID );

if ( ! class_exists( '\Elementor\Plugin' ) ) {
	activate_plugin( 'elementor/elementor.php' );
}
if ( ! class_exists( '\Elementor\Plugin' ) ) {
	fwrite( STDERR, "Elementor is not available.\n" );
	exit( 1 );
}

switch_theme( 'hello-elementor' );

$tpl_dir = 'D:/Emrose/elementor-templates';
$header  = json_decode( file_get_contents( $tpl_dir . '/Header.json' ), true );
$footer  = json_decode( file_get_contents( $tpl_dir . '/Footer.json' ), true );

if ( ! $header || ! $footer ) {
	fwrite( STDERR, "Header/Footer JSON missing.\n" );
	exit( 1 );
}

update_option( 'blogname', 'Emrose E-World' );
update_option( 'blogdescription', 'BIM engineering, CAD drafting, and accounting solutions' );
update_option( 'timezone_string', 'Asia/Kolkata' );
update_option( 'elementor_disable_color_schemes', 'yes' );
update_option( 'elementor_disable_typography_schemes', 'yes' );
update_option( 'elementor_experiment-container', 'active' );
update_option( 'elementor_cpt_support', array( 'page', 'post' ) );

$pages = array(
	array( 'file' => 'Home.json', 'slug' => 'home', 'front' => true, 'parent' => null, 'menu' => false ),
	array( 'file' => 'About Us.json', 'slug' => 'about-us', 'menu' => 'About Us' ),
	array( 'file' => 'Career Corner.json', 'slug' => 'career-corner', 'menu' => 'Careers' ),
	array( 'file' => 'Projects.json', 'slug' => 'projects', 'menu' => 'Projects' ),
	array( 'file' => 'Services.json', 'slug' => 'services', 'menu' => 'Services' ),
	array( 'file' => 'Shop.json', 'slug' => 'shop', 'menu' => 'Shop' ),
	array( 'file' => 'Contact.json', 'slug' => 'contact', 'menu' => 'Contact Us' ),
	array( 'file' => 'Cart.json', 'slug' => 'cart', 'menu' => false ),
	array( 'file' => 'Privacy Policy.json', 'slug' => 'privacy-policy', 'menu' => false ),
	array( 'file' => 'Terms and Conditions.json', 'slug' => 'terms-and-conditions', 'menu' => false ),
	array( 'file' => 'North Facing Residential Plan.json', 'slug' => 'north-facing-residential-plan', 'parent' => 'product', 'menu' => false ),
	array( 'file' => 'South Facing Residential Plan.json', 'slug' => 'south-facing-residential-plan', 'parent' => 'product', 'menu' => false ),
	array( 'file' => 'West Facing Residential Plan.json', 'slug' => 'west-facing-residential-plan', 'parent' => 'product', 'menu' => false ),
	array( 'file' => 'East Facing Residential Plan.json', 'slug' => 'east-facing-residential-plan', 'parent' => 'product', 'menu' => false ),
	array( 'file' => 'First Floor Residential Plan.json', 'slug' => 'first-floor-residential-plan', 'parent' => 'product', 'menu' => false ),
);

function emrose_find_page( $slug, $parent_id = 0 ) {
	$posts = get_posts(
		array(
			'name'           => $slug,
			'post_type'      => 'page',
			'post_status'    => 'any',
			'post_parent'    => $parent_id,
			'posts_per_page' => 1,
			'fields'         => 'ids',
		)
	);
	return $posts ? (int) $posts[0] : 0;
}

function emrose_save_page( $title, $slug, $elements, $settings, $parent_id = 0 ) {
	$page_id = emrose_find_page( $slug, $parent_id );
	$payload = array(
		'post_title'     => $title,
		'post_name'      => $slug,
		'post_status'    => 'publish',
		'post_type'      => 'page',
		'post_parent'    => $parent_id,
		'comment_status' => 'closed',
		'ping_status'    => 'closed',
	);
	if ( $page_id ) {
		$payload['ID'] = $page_id;
		$page_id       = wp_update_post( $payload, true );
	} else {
		$page_id = wp_insert_post( $payload, true );
	}
	if ( is_wp_error( $page_id ) ) {
		throw new RuntimeException( $page_id->get_error_message() );
	}

	update_post_meta( $page_id, '_elementor_edit_mode', 'builder' );
	update_post_meta( $page_id, '_elementor_template_type', 'wp-page' );
	update_post_meta( $page_id, '_elementor_version', ELEMENTOR_VERSION );
	update_post_meta( $page_id, '_wp_page_template', 'elementor_canvas' );

	$settings = is_array( $settings ) ? $settings : array();
	$settings['hide_title'] = 'yes';
	$settings['template']   = 'elementor_canvas';

	$document = \Elementor\Plugin::$instance->documents->get( $page_id, false );
	if ( ! $document ) {
		\Elementor\Plugin::$instance->documents->ajax_save(
			array(
				'editor_post_id' => $page_id,
				'status'         => 'publish',
				'elements'       => $elements,
				'settings'       => $settings,
			)
		);
		$document = \Elementor\Plugin::$instance->documents->get( $page_id, false );
	}
	if ( $document ) {
		$document->save(
			array(
				'elements' => $elements,
				'settings' => $settings,
			)
		);
	} else {
		update_post_meta( $page_id, '_elementor_data', wp_slash( wp_json_encode( $elements ) ) );
		update_post_meta( $page_id, '_elementor_page_settings', $settings );
	}

	return (int) $page_id;
}

$product_parent = emrose_find_page( 'product', 0 );
if ( ! $product_parent ) {
	$product_parent = wp_insert_post(
		array(
			'post_title'  => 'Product',
			'post_name'   => 'product',
			'post_status' => 'publish',
			'post_type'   => 'page',
		),
		true
	);
	if ( is_wp_error( $product_parent ) ) {
		fwrite( STDERR, $product_parent->get_error_message() . "\n" );
		exit( 1 );
	}
}

$created  = array();
$front_id = 0;
$menu_map = array();

foreach ( $pages as $spec ) {
	$path = $tpl_dir . '/' . $spec['file'];
	$data = json_decode( file_get_contents( $path ), true );
	if ( ! $data || empty( $data['content'] ) ) {
		echo "SKIP missing/invalid {$spec['file']}\n";
		continue;
	}
	$elements  = array_merge( $header['content'], $data['content'], $footer['content'] );
	$parent_id = ! empty( $spec['parent'] ) ? (int) $product_parent : 0;
	$id        = emrose_save_page( $data['title'], $spec['slug'], $elements, $data['page_settings'] ?? array(), $parent_id );
	$created[ $spec['slug'] ] = $id;
	if ( ! empty( $spec['front'] ) ) {
		$front_id = $id;
	}
	if ( ! empty( $spec['menu'] ) ) {
		$menu_map[ $spec['menu'] ] = $id;
	}
	echo "OK {$data['title']} => {$id} /{$spec['slug']}/\n";
}

if ( $front_id ) {
	update_option( 'show_on_front', 'page' );
	update_option( 'page_on_front', $front_id );
}

$shop_id = $created['shop'] ?? 0;
if ( $shop_id ) {
	update_option( 'page_for_posts', 0 );
	wp_update_post(
		array(
			'ID'          => $product_parent,
			'post_parent' => 0,
		)
	);
}

$menu_name = 'Emrose Primary';
$menu      = wp_get_nav_menu_object( $menu_name );
$menu_id   = $menu ? (int) $menu->term_id : (int) wp_create_nav_menu( $menu_name );

$existing_items = wp_get_nav_menu_items( $menu_id ) ?: array();
foreach ( $existing_items as $item ) {
	wp_delete_post( $item->ID, true );
}

$order = 1;
foreach ( $menu_map as $label => $page_id ) {
	wp_update_nav_menu_item(
		$menu_id,
		0,
		array(
			'menu-item-title'     => $label,
			'menu-item-object'    => 'page',
			'menu-item-object-id' => $page_id,
			'menu-item-type'      => 'post_type',
			'menu-item-status'    => 'publish',
			'menu-item-position'  => $order++,
		)
	);
}

$locations = get_theme_mod( 'nav_menu_locations' );
if ( ! is_array( $locations ) ) {
	$locations = array();
}
$locations['menu-1'] = $menu_id;
set_theme_mod( 'nav_menu_locations', $locations );

foreach ( array( 'hello-world', 'sample-page' ) as $junk ) {
	$junk_id = emrose_find_page( $junk, 0 );
	if ( $junk_id ) {
		wp_delete_post( $junk_id, true );
	}
}

$hello = get_page_by_path( 'hello-world' );
if ( $hello ) {
	wp_delete_post( $hello->ID, true );
}

update_option( 'permalink_structure', '/%postname%/' );
flush_rewrite_rules( true );

if ( class_exists( '\Elementor\Plugin' ) ) {
	\Elementor\Plugin::$instance->files_manager->clear_cache();
}

echo "\nFront page ID: {$front_id}\n";
echo "Site URL: " . home_url( '/' ) . "\n";
echo "Done.\n";
