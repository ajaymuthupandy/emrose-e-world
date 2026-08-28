<?php
$_SERVER["HTTP_HOST"]="demo-site.local";
$_SERVER["SERVER_NAME"]="demo-site.local";
$_SERVER["REQUEST_URI"]="/";
define("WP_USE_THEMES", false);
require "C:/Users/anura/Local Sites/demo-site/app/public/wp-load.php";
$admin = get_user_by("login","admin");
wp_set_current_user($admin->ID);
$source = \Elementor\Plugin::$instance->templates_manager->get_source("local");
$dir = "D:/Emrose/elementor-templates";
foreach (glob($dir . "/*.json") as $file) {
  $name = basename($file);
  $res = $source->import_template($name, $file);
  if (is_wp_error($res)) {
    echo "FAIL $name: " . $res->get_error_message() . "\n";
  } else {
    $id = is_array($res) && isset($res[0]["template_id"]) ? $res[0]["template_id"] : json_encode($res);
    echo "LIB $name => $id\n";
  }
}
