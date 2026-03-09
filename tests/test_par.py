from funciones.par import es_par

def test_par():
    assert es_par(4) == True
    assert es_par(5) == False
