<?php
$_SERVER["HTTP_HOST"]="demo-site.local";
$_SERVER["SERVER_NAME"]="demo-site.local";
$_SERVER["REQUEST_URI"]="/wp-admin/update-core.php";
define("WP_USE_THEMES", false);
require "C:/Users/anura/Local Sites/demo-site/app/public/wp-load.php";
require_once ABSPATH . "wp-admin/includes/file.php";
require_once ABSPATH . "wp-admin/includes/misc.php";
require_once ABSPATH . "wp-admin/includes/class-wp-upgrader.php";
$admin = get_user_by("login","admin");
wp_set_current_user($admin->ID);

echo "WP_ENVIRONMENT_TYPE=" . wp_get_environment_type() . "\n";
echo "automatic_updater_disabled=" . (apply_filters("automatic_updater_disabled", false) ? "yes" : "no") . "\n";
echo "auto_update_core=" . json_encode(apply_filters("auto_update_core", true, (object)["new_version"=>"7.0.4"])) . "\n";
echo "failed=" . var_export(get_site_option("auto_core_update_failed"), true) . "\n";
echo "maintenance_file=" . (file_exists(ABSPATH . ".maintenance") ? "YES" : "no") . "\n";
echo "allow_url_fopen=" . ini_get("allow_url_fopen") . "\n";
echo "openssl=" . (extension_loaded("openssl") ? "yes" : "no") . "\n";
echo "curl=" . (function_exists("curl_version") ? json_encode(curl_version()["ssl_version"] ?? curl_version()) : "no") . "\n";
WP_Filesystem();
echo "fs_method=" . $GLOBALS["wp_filesystem"]->method . "\n";
echo "writable_wp=" . (is_writable(ABSPATH) ? "yes" : "no") . "\n";
echo "writable_plugins=" . (is_writable(WP_PLUGIN_DIR) ? "yes" : "no") . "\n";
$r = wp_remote_get("https://api.wordpress.org/core/version-check/1.7/", array("timeout"=>15));
if (is_wp_error($r)) echo "api_error=" . $r->get_error_message() . "\n";
else echo "api_code=" . wp_remote_retrieve_response_code($r) . " body_len=" . strlen(wp_remote_retrieve_body($r)) . "\n";
$plugins = get_site_transient("update_plugins");
echo "plugin_updates=";
if (!empty($plugins->response)) {
  foreach ($plugins->response as $file => $p) echo $file . "->" . ($p->new_version ?? "?") . " ";
} else echo "(none)";
echo "\n";
$themes = get_site_transient("update_themes");
echo "theme_updates=";
if (!empty($themes->response)) {
  foreach ($themes->response as $slug => $t) echo $slug . "->" . ($t["new_version"] ?? "?") . " ";
} else echo "(none)";
echo "\n";
