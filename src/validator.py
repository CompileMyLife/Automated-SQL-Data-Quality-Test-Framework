import pytest

def find_invalid_review_scores(conn):
    return conn.execute('''
        SELECT review_id FROM order_reviews WHERE review_score NOT BETWEEN 1 AND 5
            OR review_score IS NULL
    ''').fetchall()
