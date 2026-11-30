import pytest

pytestmark = pytest.mark.uniqueness

TABLES_WITH_IDS = { 
        "customers" : ["customer_id"],
        "orders" : [
                "order_id",
                "customer_id"
            ],
        "products" : ["product_id"],
        "sellers" : ["seller_id"]
    }


@pytest.mark.parametrize("table_name, columns", TABLES_WITH_IDS.items(), ids=TABLES_WITH_IDS.keys())
def test_unique_id(cursor, table_name, columns):
    column_names = ", ".join(columns)

    cursor.execute(f'''
        SELECT {column_names}, COUNT(*) FROM {table_name} GROUP BY {column_names} HAVING COUNT(*) > 1
    ''')

    duplicates = cursor.fetchall()

    assert not duplicates, (
            f"{table_name}.{column_names} contains {len(duplicates)} duplicate identifier groups"
        )
