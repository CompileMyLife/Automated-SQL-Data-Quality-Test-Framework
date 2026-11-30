import pytest
import sqlite3

pytestmark = pytest.mark.transaction

@pytest.fixture
def transactionDB():
    # setup isolated in memory DB
    conn = sqlite3.connect(":memory:")

    conn.execute('''
        CREATE TABLE customers (
            customer_id INTEGER PRIMARY KEY,
            customer_name TEXT NOT NULL
        )
    ''')

    conn.commit()

    # clean up
    yield conn

    conn.close()

def test_transaction_rollback(transactionDB):
    transactionDB.execute("BEGIN")

    transactionDB.execute('''
        INSERT INTO customers
            VALUES (1, "Test Customer")
    ''')

    transactionDB.rollback()

    count = transactionDB.execute('''
                SELECT COUNT(*) FROM customers
            ''').fetchone()[0]

    assert count == 0, (
            "Rollback failed to reverse insertion"
        )


def test_duplicate_primary_key(transactionDB):
    transactionDB.execute('''
        INSERT INTO customers
            VALUES (1, "Customer A")
    ''')

    with pytest.raises(sqlite3.IntegrityError):
        transactionDB.execute('''
            INSERT INTO customers
                VALUES (1, "Customer B")
        ''')
