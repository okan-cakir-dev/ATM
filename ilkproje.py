print("--- BANK'A HOŞ GELDİNİZ ---")
bakiye = 1000
hesap_gecmisi = []

while True:
    print("\n --- MENÜ ---")
    print("1. Bakiye sorgulama")
    print("2. Para yatırma")
    print("3. Para çekme")
    print("4. Çıkış")
    print("5. Hesap özeti")

    secim = input("İşleminizi seçiniz (1-5)")

    if secim == "1":
        print(f"Şu anki bakiyeniz: {bakiye} TL")

    elif secim == "2":
        miktar = int(input("Yatıralıcak tutar"))
        bakiye = bakiye + miktar
        print(f"Para yatırıldı. Güncel bakiye {bakiye}")
        hesap_gecmisi.append(f"{miktar} TL yatırıldı")

    elif secim == "3":
        miktar = int(input("Çekilecek tutar"))
        if miktar > bakiye:
            print(f"HATA: Yetersiz bakiye. En fazla {bakiye} TL çekebilirsiniz")
        else:
            bakiye = bakiye - miktar
            print(f"Paranızı almayı unutmayın. Kalan {bakiye}")
            hesap_gecmisi.append(f"{miktar} TL çekildi")

    elif secim == "4":
        print("Çıkış yapılıyor. Kartınızı almayı unutmayın")
        break

    elif secim == "5":
        print("\n--- HESAP HARAKETLERİ ---")
        for kayit in hesap_gecmisi:
            print(kayit)

    else:
        print("Hatalı tuşlama")
    


  

          
        
