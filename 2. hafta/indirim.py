def indirim_hesapla():
    fiyat = float(input("Fiyat: "))
    indirim_yuzdesi = float(input("İndirim Yüzdesi (%): "))
    
    indirim_tutari = fiyat * (indirim_yuzdesi / 100)
    son_fiyat = fiyat - indirim_tutari
    
    return indirim_tutari, son_fiyat

indirim, odenecek_tutar = indirim_hesapla()

print(f"İndirim Tutarı: {indirim:.2f} TL")
print(f"Ödenecek Son Fiyat: {odenecek_tutar:.2f} TL")