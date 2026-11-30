import pytest

pytestmark = pytest.mark.reconciliation

def test_order_payment_reconciliation(cursor):
    cursor.execute('''
        WITH item_totals AS (
            SELECT order_id, SUM(price + freight_value) AS expected_total FROM order_items
            GROUP BY order_id
        ),

        payment_totals AS (
            SELECT order_id, SUM(payment_value) AS actual_total FROM order_payments
            GROUP BY order_id
        )

        SELECT
            i.order_id,
            i.expected_total,
            p.actual_total,
            ABS(i.expected_total - p.actual_total) AS difference
            FROM item_totals as i JOIN payment_totals AS p ON i.order_id = p.order_id
            JOIN orders AS o ON i.order_id = o.order_id
            WHERE o.order_status = 'delivered'
                AND ABS(i.expected_total - p.actual_total) > 0.01
    ''')

    mismatches = cursor.fetchall()

    assert not mismatches, (
            f"Found {len(mismatches)} orders with payment reconciliation discrepancies"
        )
