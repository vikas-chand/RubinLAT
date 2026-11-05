from engine.ledger import calculate
def test_existing():
    assert calculate(2) == 5
