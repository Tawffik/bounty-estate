<?php
/**
 * Plugin Name: Seeded Defect (fixture)
 * Description: Deliberately vulnerable. Each planted line carries a tag the proof harness reads.
 */

add_action( 'admin_post_seeded_save', 'seeded_save' );

function seeded_save() {
	global $wpdb;

	$id   = $_POST['id'];
	$note = $_POST['note'];



	$wpdb->query( "UPDATE {$wpdb->prefix}seeded SET note = '$note' WHERE id = $id" ); // planted:sql



	echo 'Saved: ' . $_GET['msg']; // planted:xss



	include $_GET['page']; // planted:lfi
}
