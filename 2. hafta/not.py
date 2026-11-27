def harf_notu_hesapla(vize, final):
    # Ağırlıklı ortalama hesabı
    ortalama = (vize * 0.40) + (final * 0.60)
    
    # Harf notu aralıkları
    if ortalama >= 90:
        harf = "AA"
    elif ortalama >= 80:
        harf = "BA"
    elif ortalama >= 70:
        harf = "BB"
    elif ortalama >= 60:
        harf = "CB"
    elif ortalama >= 50:
        harf = "CC"
    elif ortalama >= 45:
        harf = "DC"
    elif ortalama >= 40:
        harf = "DD"
    else:
        harf = "FF"
        
    return ortalama, harf

vize_notu = float(input("Vize notunuzu girin: "))
final_notu = float(input("Final notunuzu girin: "))

ort, harf = harf_notu_hesapla(vize_notu, final_notu)

print(f"Dönem Ortalamanız: {ort:.2f}")
print(f"Harf Notunuz: {harf}")