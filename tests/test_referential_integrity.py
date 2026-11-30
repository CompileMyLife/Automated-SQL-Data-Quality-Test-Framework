import pytest

pytestmark = pytest.mark.integrity

RELATIONSHIP_MAP = [
        ("customers", "orders", "customer_id"),
        ("products", "order_items", "product_id"),
        ("orders", "order_reviews", "order_id"),
        ("orders", "order_items", "order_id"),
        ("orders", "order_payments", "order_id"),
        ("sellers", "order_items", "seller_id")
    ]

@pytest.mark.parametrize("parent_table, child_table, foreign_key", RELATIONSHIP_MAP)
def test_referential_integrity(cursor, parent_table, child_table, foreign_key):
    cursor.execute(f'''
        SELECT COUNT(*) FROM {child_table} AS child 
        LEFT JOIN {parent_table} AS parent ON child.{foreign_key} = parent.{foreign_key}
        WHERE parent.{foreign_key} IS NULL AND child.{foreign_key} IS NOT NULL
    ''')

    orphan_count = cursor.fetchone()[0]

    assert orphan_count == 0, (
            f"Found {orphan_count} orphan records in {child_table} referencing {parent_table}"
        )
