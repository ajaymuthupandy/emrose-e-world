<?php
$_SERVER["HTTP_HOST"]="demo-site.local";
$_SERVER["SERVER_NAME"]="demo-site.local";
$_SERVER["REQUEST_URI"]="/";
define("WP_USE_THEMES", false);
require "C:/Users/anura/Local Sites/demo-site/app/public/wp-load.php";
$admin = get_user_by("login","admin");
wp_set_current_user($admin->ID);
$shop = 33;
$product = 17;
$data = get_post_meta($shop, "_elementor_data", true);
$settings = get_post_meta($shop, "_elementor_page_settings", true);
update_post_meta($product, "_elementor_edit_mode", "builder");
update_post_meta($product, "_elementor_template_type", "wp-page");
update_post_meta($product, "_elementor_version", ELEMENTOR_VERSION);
update_post_meta($product, "_wp_page_template", "elementor_canvas");
$document = \Elementor\Plugin::$instance->documents->get($product, false);
$elements = json_decode($data, true);
if ($document && $elements) {
  $document->save(array("elements" => $elements, "settings" => is_array($settings) ? $settings : array("hide_title"=>"yes","template"=>"elementor_canvas")));
}
echo "Product parent updated from Shop\n";
