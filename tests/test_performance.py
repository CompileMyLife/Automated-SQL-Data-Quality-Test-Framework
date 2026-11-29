from time import perf_counter
import pytest

@pytest.mark.performance
def test_order_join_performance(cursor):
    start_time = perf_counter()

    cursor.execute('''
        SELECT
            c.customer_state,
            COUNT(o.order_id)
        FROM customers AS c JOIN orders as o
            ON c.customer_id = o.customer_id
        GROUP BY c.customer_state
    ''')

    results = cursor.fetchall()

    elapsed_t = perf_counter() - start_t

    print(f"Query execution time: {elapsed_t:.4f} seconds")

    assert results, "Query returned no records"
