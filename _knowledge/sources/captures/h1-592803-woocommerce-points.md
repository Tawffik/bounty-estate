fetched 2026-12-09 01:55  by the knowledge lane from https://hackerone.com/reports/592803  (the capture was committed 2026-12-07 with no fetch time recorded; re-fetched today and every anchored fragment in it is unchanged on the page)

[1] Automattic | Report #592803 - Gaining unlimited bonus points on websites with WooCommerce Points and Rewards | HackerOne — hackerone.com (2019-05-30)
https://hackerone.com/reports/592803

Automattic | Report #592803 - Gaining unlimited bonus points on websites with WooCommerce Points and Rewards | HackerOne

Timeline 

kolyasapphire

 submitted a report to Automattic.

May 30, 2019, 7:01pm UTC

In WooCommerce Points and Rewards plugin there is an assumption that Processing order status is only for paid orders.

However, this assumption is wrong for payment gateway Cash On Delivery, which immediately changes order status to Processing on all new orders. Plugin then increases bonus points for the order total which are immediately available to spend.

The problematic code is in class-wc-points-rewards-order.php in function maybe_update_points which gets triggered by following actions:

Code• 104 Bytes

1 woocommerce_order_status_processing 2 woocommerce_order_status_completed 3 woocommerce_order_status_on-hold 

The code itself is on lines 50-58:

Code• 237 Bytes

1 public function maybe_update_points( $order_id ) { 2 $order = wc_get_order( $order_id ); 3 4 $this->maybe_deduct_redeemed_points( $order_id ); 5 6 if ( 'on-hold' !== $order->get_status() ) { 7 $this->add_points_earned( $order_id ); 8 } 9 }

The solution is to either increase points only on completed orders or to add an extra check if status is processing and payment method is not cash on delivery.

Example solution, change code to:

Code• 279 Bytes

1 public function maybe_update_points( $order_id ) { 2 $order = wc_get_order( $order_id ); 3 4 $this->maybe_deduct_redeemed_points( $order_id ); 5 6 if ( $order->get_status() !== 'on-hold' && $order->get_status() !== 'processing' ) { 7 $this->add_points_earned( $order_id ); 8 } 9 }

## Impact

An attacker can gain an unlimited amount of bonus points and spend them on next orders. The only requirements are WooCommerce Points and Rewards enabled on the website and payment gateway Cash On Delivery enabled, both are very common. Cash on delivery is a core WooCommerce payment gateway. Points and Rewards is easily identified by bonus messages on product pages and on checkout. This bug works on the latest plugin version. The only limit on spending bonus points is defined in plugin settings (eg maximum 50% point redemption).

xknown

Automattic staff

May 30, 2019, 7:44pm UTC

Hi. Thanks for the report. We are going to take a look.

xknown

Automattic staff

closed the report and changed the status to Resolved. 

June 4, 2019, 1:33pm UTC

Hi. We just released the 1.6.21 version which should address this problem. Thanks again for the report.

Automattic

rewarded kolyasapphire with a bounty. 

June 4, 2019, 1:33pm UTC

kolyasapphire

requested to disclose this report. 

June 5, 2019, 11:43pm UTC

Hi! That’s great, thank you. Do you mind if we disclose it?

This report has been disclosed. 

July 5, 2019, 11:43pm UTC

May 30, 2019, 7:01pm UTC

Disclosed

July 5, 2019, 11:43pm UTC

Weakness
