<?php
$_SERVER['HTTP_HOST']   = 'demo-site.local';
$_SERVER['SERVER_NAME'] = 'demo-site.local';
$_SERVER['REQUEST_URI'] = '/wp-admin/update-core.php';
$_SERVER['HTTPS']       = 'off';

define( 'WP_USE_THEMES', false );
require 'C:/Users/anura/Local Sites/demo-site/app/public/wp-load.php';
require_once ABSPATH . 'wp-admin/includes/file.php';
require_once ABSPATH . 'wp-admin/includes/misc.php';
require_once ABSPATH . 'wp-admin/includes/admin.php';
require_once ABSPATH . 'wp-admin/includes/class-wp-upgrader.php';

$admin = get_user_by( 'login', 'admin' );
wp_set_current_user( $admin->ID );

echo "current=" . get_bloginfo( 'version' ) . "\n";
echo "core_lock=" . var_export( get_option( 'core_updater.lock' ), true ) . "\n";
WP_Upgrader::release_lock( 'core_updater' );
echo "released_core_updater_lock\n";

wp_version_check( array(), true );
$updates = get_core_updates( array( 'dismissed' => true ) );
if ( ! $updates ) {
	echo "no_core_updates\n";
} else {
	foreach ( $updates as $u ) {
		echo sprintf(
			"offer response=%s current=%s version=%s locale=%s php=%s\n",
			$u->response ?? '',
			$u->current ?? '',
			$u->version ?? '',
			$u->locale ?? '',
			$u->php_version ?? ''
		);
	}
}

$target = null;
foreach ( (array) $updates as $u ) {
	if ( isset( $u->current ) && version_compare( $u->current, '7.0.4', '>=' ) ) {
		$target = $u;
		break;
	}
	if ( isset( $u->version ) && version_compare( $u->version, '7.0.4', '>=' ) ) {
		$target = $u;
		break;
	}
}

if ( ! $target ) {
	echo "forcing package download for 7.0.4\n";
	$target = (object) array(
		'response'        => 'latest',
		'current'         => '7.0.4',
		'version'         => '7.0.4',
		'php_version'     => '7.4',
		'mysql_version'   => '5.5.5',
		'new_bundled'     => '7.0',
		'php_modules'     => array(),
		'partial_version' => false,
		'new_files'       => false,
		'packages'        => (object) array(
			'full'        => 'https://downloads.wordpress.org/release/wordpress-7.0.4.zip',
			'no_content'  => 'https://downloads.wordpress.org/release/wordpress-7.0.4-no-content.zip',
			'new_bundled' => 'https://downloads.wordpress.org/release/wordpress-7.0.4-new-bundled.zip',
			'partial'     => false,
			'rollback'    => false,
		),
		'download'        => 'https://wordpress.org/wordpress-7.0.4.zip',
		'locale'          => 'en_US',
	);
}

$skin     = new Automatic_Upgrader_Skin();
$upgrader = new Core_Upgrader( $skin );
$result   = $upgrader->upgrade( $target, array( 'attempt_rollback' => true ) );

if ( is_wp_error( $result ) ) {
	echo "ERROR=" . $result->get_error_code() . " " . $result->get_error_message() . "\n";
	$err = $result->get_error_data();
	if ( $err ) {
		echo "DATA=" . ( is_string( $err ) ? $err : wp_json_encode( $err ) ) . "\n";
	}
	exit( 1 );
}

echo "RESULT=" . var_export( $result, true ) . "\n";
echo "NOW=" . get_bloginfo( 'version' ) . "\n";
