import pytest

pytestmark = pytest.mark.validity

NON_NEGATIVE_VALUES = [
        ("order_items", "price"),
        ("order_items", "freight_value"),
        ("order_payments", "payment_value"),
        ("order_payments", "payment_installments"),
    ]

CONSTRAINTS = [
        ("order_reviews", "review_score", 1, 5),
        ("geolocation", "geolocation_lat", -90, 90),
        ("geolocation", "geolocation_lng", -180, 180)
    ]


@pytest.mark.parametrize("table_name, column, minimum, maximum", CONSTRAINTS)
def test_value_range(cursor, table_name, column, minimum, maximum):
    cursor.execute(f'''
        SELECT COUNT(*) FROM {table_name} WHERE {column} NOT BETWEEN ? AND ? OR {column} IS NULL
    ''', (minimum, maximum))

    invalid_count = cursor.fetchone()[0]

    assert invalid_count == 0, (
            f"{table_name}.{column} contains {invalid_count} out of range values"
        )


@pytest.mark.parametrize("table_name, column", NON_NEGATIVE_VALUES)
def test_non_negative_values(cursor, table_name, column):
    cursor.execute(f'''
        SELECT COUNT(*) FROM {table_name} WHERE {column} < 0
    ''')

    invalid_count = cursor.fetchone()[0]

    assert invalid_count == 0, (
            f"{table_name}.{column} contains {invalid_count} negative values"
        )

def test_valid_order_status(cursor):
    statuses = "('delivered','shipped','canceled','unavailable','invoiced','processing','approved','created')"

    cursor.execute(f'''
        SELECT DISTINCT order_status FROM orders WHERE order_status NOT IN {statuses}
        OR order_status IS NULL
    ''')

    invalid_statuses = cursor.fetchall()

    assert not invalid_statuses, (
            f"From orders.order_status, found invalid order_statuses: {invalid_statuses}"
        )
