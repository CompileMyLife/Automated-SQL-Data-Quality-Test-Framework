import pytest

pytestmark = pytest.mark.business

def test_delivered_order_has_timestamp(cursor):
    cursor.execute('''
        SELECT order_id FROM orders WHERE order_status = 'delivered' 
        AND order_delivered_customer_date IS NULL
    ''')

    invalid_orders = cursor.fetchall()

    assert not invalid_orders, (
            f"Found {len(invalid_orders)} delivered orders without a delivery timestamp"
        )


def test_delivered_orders_have_items(cursor):
    cursor.execute('''
        SELECT o.order_id FROM orders as o LEFT JOIN order_items AS oi ON o.order_id = oi.order_id 
        WHERE o.order_status = 'delivered' AND oi.order_id IS NULL
    ''')

    invalid_orders = cursor.fetchall()

    assert not invalid_orders, (
            f"Found {len(invalid_orders)} delivered orders without associated items"
        )
