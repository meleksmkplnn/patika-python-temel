# 1. Soru: Listeyi Düzleştirme (Flatten)
def flatten(liste):
    yeni_liste = []
    for eleman in liste:
        if isinstance(eleman, list):
            yeni_liste.extend(flatten(eleman))
        else:
            yeni_liste.append(eleman)
    return yeni_liste

# 2. Soru: Listeyi ve İçindeki Listeleri Ters Çevirme (Reverse)
def reverse_list(liste):
    ters_liste = liste[::-1]
    sonuc = []
    for eleman in ters_liste:
        if isinstance(eleman, list):
            sonuc.append(reverse_list(eleman))
        else:
            sonuc.append(eleman)
    return sonuc

# Test
if __name__ == "__main__":
    giris1 = [[1, 'a', ['cat'], 2], [[[3]], 'dog'], 4, 5]
    print("Flatten sonucu:", flatten(giris1))

    giris2 = [[1, 2], [3, 4], [5, 6, 7]]
    print("Reverse sonucu:", reverse_list(giris2))
