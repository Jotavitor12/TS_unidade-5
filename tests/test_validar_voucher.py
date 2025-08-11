from validar_voucher import validar_voucher

def test_valor_abaixo_limite():
    assert validar_voucher(49.99) is False

def test_valor_no_limite_inferior():
    assert validar_voucher(50.00) is True

def test_valor_entre_limites():
    assert validar_voucher(250.00) is True

def test_valor_no_limite_superior():
    assert validar_voucher(500.00) is True

def test_valor_acima_limite():
    assert validar_voucher(500.01) is False
