from calcolatore import CalcolatorePrezzo
def test_calcola_prezzo():
    calcolatore = CalcolatorePrezzo()
    result = calcolatore.calcola_prezzo(10, 5)
    assert result == 50
    print("Test passed: calcola_prezzo(10, 5) == 50")

#python non esegue automaticamente i test, quindi dobbiamo chiamare la funzione di test manualmente
if __name__ == "__main__":
    test_calcola_prezzo()