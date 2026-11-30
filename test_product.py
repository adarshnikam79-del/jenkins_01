from product import bill

def test_bill():
    assert bill(1000, 2000, 10000, 3000, 1500) == 17500

def test_bill2():
    assert bill(100, 200, 300, 400, 500) == 1500