dogum_yili = int(input("Doğum yılınızı girin: "))
mevcut_yil = 2026

yas = mevcut_yil - dogum_yili

print(f"Yaşınız: {yas}")


if yas >= 18:
    print("Tebrikler, ehliyet alabilirsiniz.")
elif yas > 0:
    kalan_yil = 18 - yas
    print(f"Ehliyet alamazsınız. Ehliyet alabilmek için {kalan_yil} yıl daha beklemelisiniz.")
else:
    print("Geçersiz bir doğum yılı girdiniz.")