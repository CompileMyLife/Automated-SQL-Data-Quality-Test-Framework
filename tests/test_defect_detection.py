import pytest
import sqlite3

from src.validator import find_invalid_review_scores

pytestmark = pytest.mark.defect

INVALID_SCORES = [
        -1,
        0,
        6,
        8,
        None
    ]


@pytest.fixture
def reviewDB():
    # setup an in memory isolated database
    conn = sqlite3.connect(":memory:")

    conn.execute('''
        CREATE TABLE order_reviews (
            review_id TEXT,
            review_score INTEGER
        )
    ''')

    conn.executemany('''
        INSERT INTO order_reviews VALUES (?, ?)
    ''', [
            ("review_1", 1),
            ("review_2", 3),
            ("review_3", 5)
        ])

    # clean up
    yield conn

    conn.close()


@pytest.mark.parametrize("invalid_score", INVALID_SCORES)
def test_detect_invalid_review_score(reviewDB, invalid_score):
    reviewDB.execute('''
        INSERT INTO order_reviews
            VALUES (?, ?)
    ''', ('injected_defect', invalid_score))

    detected_defects = find_invalid_review_scores(reviewDB)

    assert detected_defects == [("injected_defect",)]


def test_no_false_positives(reviewDB):
    detected_defects = find_invalid_review_scores(reviewDB)

    assert detected_defects == []
