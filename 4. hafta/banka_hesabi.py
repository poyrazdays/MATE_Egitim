class BankaHesabi:
    def __init__(self, hesap_sahibi, bakiye=0):
        self.hesap_sahibi = hesap_sahibi
        self.bakiye = bakiye

    def para_yatir(self, miktar):
        self.bakiye += miktar
        print(f"Güncel bakiye: {self.bakiye} TL")

    def para_cek(self, miktar):
        if self.bakiye >= miktar:
            self.bakiye -= miktar
            print(f"{miktar} TL çekildi. Kalan bakiye: {self.bakiye} TL")
        else:
            print("Yetersiz bakiye!")


hesap = BankaHesabi("Gökmen")
hesap.para_yatir(500)
hesap.para_cek(200)
hesap.para_cek(400)
