<?php
/**
 * Plugin Name: Seeded Clean (fixture)
 * Description: The same handler done correctly. Nothing here should be flagged.
 */

add_action( 'admin_post_seeded_save', 'seeded_save' );

function seeded_save() {
	global $wpdb;

	check_admin_referer( 'seeded_save' );

	if ( ! current_user_can( 'manage_options' ) ) {
		wp_die( esc_html__( 'Not allowed.', 'seeded' ) );
	}

	$id   = isset( $_POST['id'] ) ? absint( $_POST['id'] ) : 0;
	$note = isset( $_POST['note'] ) ? sanitize_text_field( wp_unslash( $_POST['note'] ) ) : '';

	$wpdb->query(
		$wpdb->prepare(
			"UPDATE {$wpdb->prefix}seeded SET note = %s WHERE id = %d",
			$note,
			$id
		)
	);

	$msg = isset( $_GET['msg'] ) ? sanitize_text_field( wp_unslash( $_GET['msg'] ) ) : '';
	echo esc_html( 'Saved: ' . $msg );

	$allowed = array( 'general', 'advanced' );
	$page    = isset( $_GET['page'] ) ? sanitize_key( $_GET['page'] ) : 'general';
	if ( in_array( $page, $allowed, true ) ) {
		include __DIR__ . '/views/' . $page . '.php';
	}
}
