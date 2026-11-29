import pytest

TABLES_WITH_IDS = { 
        "customers" : "customer_id",
        "orders" : [
                "order_id",
                "customer_id"
            ],
        "order_items" : [
                "order_id",
                "order_item_id",
                "product_id",
                "seller_id"
            ],
        "order_payments" : "order_id",
        "order_reviews" : [
                "review_id",
                "order_id",
            ],
        "products" : "product_id",
        "sellers" : "seller_id"
    }


@pytest.mark.parametrize("table_name, column", TABLES_WITH_IDS.items())
def test_unique_id(cursor, table_name, column):
    cursor.execute(f'''
        SELECT {column}, COUNT(*) FROM {table_name} GROUP BY {column} HAVING COUNT(*) > 1
    ''')

    duplicates = cursor.fetchall()

    assert not duplicates, (
            f"{table_name}.{column} contains {len(duplicates)} duplicate identifier groups"
        )
