<?php
$_SERVER["HTTP_HOST"]="demo-site.local";
$_SERVER["SERVER_NAME"]="demo-site.local";
$_SERVER["REQUEST_URI"]="/wp-admin/";
define("WP_USE_THEMES", false);
require "C:/Users/anura/Local Sites/demo-site/app/public/wp-load.php";
$admin = get_user_by("login","admin");
wp_set_current_user($admin ? $admin->ID : 1);

echo "WP_VERSION=" . get_bloginfo("version") . "\n";
echo "SITEURL=" . get_option("siteurl") . "\n";
echo "HOME=" . get_option("home") . "\n";
echo "blogname=" . get_option("blogname") . "\n";
echo "auto_update_core=" . var_export(get_site_option("auto_core_update_failed"), true) . "\n";
echo "core_updater=" . var_export(get_site_transient("update_core"), true) . "\n";
echo "FS_METHOD=" . (defined("FS_METHOD") ? FS_METHOD : "(not set)") . "\n";
echo "DISALLOW_FILE_MODS=" . (defined("DISALLOW_FILE_MODS") ? var_export(DISALLOW_FILE_MODS,true) : "(not set)") . "\n";
echo "AUTOMATIC_UPDATER_DISABLED=" . (defined("AUTOMATIC_UPDATER_DISABLED") ? var_export(AUTOMATIC_UPDATER_DISABLED,true) : "(not set)") . "\n";
echo "can_install=" . (current_user_can("update_core") ? "yes" : "no") . "\n";
echo "direct_fs=" . (WP_Filesystem() && $GLOBALS["wp_filesystem"]->method ? $GLOBALS["wp_filesystem"]->method : "fail") . "\n";
