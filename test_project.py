from project import add_expense, calculate_total, category_summary


def test_add_expense():
    expenses = []
    add_expense(expenses, 200, "Food")
    assert expenses[0]["amount"] == 200
    assert expenses[0]["category"] == "Food"


def test_calculate_total():
    expenses = [
        {"amount": 100, "category": "Food"},
        {"amount": 50, "category": "Travel"}
    ]
    assert calculate_total(expenses) == 150


def test_category_summary():
    expenses = [
        {"amount": 100, "category": "Food"},
        {"amount": 50, "category": "Food"},
        {"amount": 30, "category": "Books"}
    ]
    summary = category_summary(expenses)
    assert summary["Food"] == 150
    assert summary["Books"] == 30
