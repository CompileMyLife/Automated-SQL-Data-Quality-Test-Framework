import pytest

pytestmark = pytest.mark.temporal

TIMESTAMP_SEQUENCES = [
        ("order_purchase_timestamp", "order_approved_at"),
        ("order_approved_at", "order_delivered_carrier_date"),
        ("order_delivered_carrier_date", "order_delivered_customer_date"),
        ("order_purchase_timestamp", "order_delivered_customer_date"),
        ("order_purchase_timestamp", "order_estimated_delivery_date")
    ]

@pytest.mark.parametrize("earlier_date, later_date", TIMESTAMP_SEQUENCES)
def test_timestamp_sequence(cursor, earlier_date, later_date):
    cursor.execute(f'''
        SELECT order_id FROM orders WHERE {earlier_date} IS NOT NULL
        AND {later_date} IS NOT NULL
        AND datetime({later_date}) < datetime({earlier_date})
    ''')

    invalid_orders = cursor.fetchall()

    assert not invalid_orders, (
            f"Found {len(invalid_orders)} orders where {later_date} precedes {earlier_date}"
        )
