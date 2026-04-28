from bmi_calculator import calculate_bmi, classify_bmi


def test_calculate_bmi():
    bmi = calculate_bmi(170, 65)
    assert round(bmi, 2) == 22.49


def test_classify_bmi_underweight():
    assert classify_bmi(18.4) == "偏瘦"


def test_classify_bmi_normal():
    assert classify_bmi(18.5) == "正常"
    assert classify_bmi(23.9) == "正常"


def test_classify_bmi_overweight():
    assert classify_bmi(24.0) == "超重"
    assert classify_bmi(27.9) == "超重"


def test_classify_bmi_obese():
    assert classify_bmi(28.0) == "肥胖"
