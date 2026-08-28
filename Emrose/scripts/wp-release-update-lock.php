<?php
$_SERVER["HTTP_HOST"]="demo-site.local";
$_SERVER["SERVER_NAME"]="demo-site.local";
$_SERVER["REQUEST_URI"]="/wp-admin/";
define("WP_USE_THEMES", false);
require "C:/Users/anura/Local Sites/demo-site/app/public/wp-load.php";
require_once ABSPATH . "wp-admin/includes/file.php";
require_once ABSPATH . "wp-admin/includes/class-wp-upgrader.php";
echo "lock_before=" . var_export(get_option("core_updater.lock"), true) . "\n";
echo "auto_lock=" . var_export(get_option("auto_updater.lock"), true) . "\n";
WP_Upgrader::release_lock("core_updater");
WP_Upgrader::release_lock("auto_updater");
if (file_exists(ABSPATH . ".maintenance")) { unlink(ABSPATH . ".maintenance"); echo "removed_maintenance\n"; }
echo "lock_after=" . var_export(get_option("core_updater.lock"), true) . "\n";
