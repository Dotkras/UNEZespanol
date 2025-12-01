import unezpanol

def test_asignacion_entero():
    unezpanol.variables.clear()
    codigo = ["entero x = 10;"]
    unezpanol.interpretar(codigo)
    assert unezpanol.variables["x"] == 10
