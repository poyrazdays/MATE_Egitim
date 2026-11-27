class Araba:
    def __init__(self, marka, model, yil):
        self.marka = marka
        self.model = model
        self.yil = yil

    def bilgi_ver(self):
        print(f"Marka: {self.marka}, Model: {self.model}, Yıl: {self.yil}")


araba1 = Araba("Toyota", "Corolla", 2020)
araba2 = Araba("Honda", "Civic", 2022)

araba1.bilgi_ver()
araba2.bilgi_ver()
