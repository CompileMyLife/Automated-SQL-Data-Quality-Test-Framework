import pytest

pytestmark = [
        pytest.mark.schema,
        pytest.mark.smoke
    ]

# Tables : Columns
EXPECTED_TABLES = {
        "customers" : [
                "customer_id",
                "customer_unique_id",
                "customer_zip_code_prefix",
                "customer_city",
                "customer_state"
            ],
        "orders" : [
                "order_id",
                "customer_id",
                "order_status",
                "order_purchase_timestamp",
                "order_approved_at",
                "order_delivered_carrier_date",
                "order_delivered_customer_date",
                "order_estimated_delivery_date"
            ],
        "order_items" : [
                "order_id",
                "order_item_id",
                "product_id",
                "seller_id",
                "shipping_limit_date",
                "price",
                "freight_value"
            ],
        "order_payments" : [
                "order_id",
                "payment_sequential",
                "payment_type",
                "payment_installments",
                "payment_value"
            ],
        "order_reviews" : [
                "review_id",
                "order_id",
                "review_score",
                "review_comment_title",
                "review_comment_message",
                "review_creation_date",
                "review_answer_timestamp"
            ],
        "products" : [
                "product_id",
                "product_category_name",
                "product_name_lenght",
                "product_description_lenght",
                "product_photos_qty",
                "product_weight_g",
                "product_length_cm",
                "product_height_cm",
                "product_width_cm"
            ],
        "sellers" : [
                "seller_id",
                "seller_zip_code_prefix",
                "seller_city",
                "seller_state"
            ],
        "geolocation" : [
                "geolocation_zip_code_prefix",
                "geolocation_lat",
                "geolocation_lng",
                "geolocation_city",
                "geolocation_state"
            ],
        "product_category_name_translation": [
                "product_category_name",
                "product_category_name_english"
            ]
        }


@pytest.mark.parametrize("table_name", EXPECTED_TABLES.keys())
def test_table_exists(cursor, table_name):
    cursor.execute(f'''
        SELECT name FROM sqlite_master WHERE type = "table" AND name = "{table_name}"
    ''')

    result = cursor.fetchone()

    assert result is not None, (f"Missing Table: {table_name}")


@pytest.mark.parametrize("table_name, columns", EXPECTED_TABLES.items())
def test_table_columns(cursor, table_name, columns):
    cursor.execute(f'''
        PRAGMA table_info({table_name})
    ''')

    result = cursor.fetchall()

    actual_cols = {column[1] for column in result}
    expected_cols = set(columns)

    missing_cols = expected_cols - actual_cols
    unexpected_cols = actual_cols - expected_cols

    assert not missing_cols, (
            f"Schema missing columns in table: {table_name}, columns: {missing_cols}"
        )

    assert not unexpected_cols, (
            f"Schema has unexpected columns in table: {table_name}, columns: {unexpected_cols}"
        )
