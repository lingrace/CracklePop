from main import crackle_pop, is_divisible_by_three, is_divisible_by_five

def test_is_divisible_by_three():
    assert is_divisible_by_three(3) == True
    assert is_divisible_by_three(4) == False

def test_is_divisible_by_five():
    assert is_divisible_by_five(5) == True
    assert is_divisible_by_five(6) == False

def test_crackle_pop_basic():
    assert crackle_pop(5) == ['1', '2', "Crackle", '4', "Pop"]

def test_crackle_pop_extended():
    assert crackle_pop(15)[14] == "CracklePop"  # 15th item (index 14)