import time

print("=== FATİH'İN EFSANE OYUNUNA HOŞGELDİNİZ ===")
isim = input("Adın ne yabancı? ")

print("Karanlık bir mağaradasın. Önünde iki kapı var.")
kapi = input("Kırmızı kapı mı, Mavi kapı mı? (kirmizi/mavi): ")

if kapi == "kirmizi":
    print("Karşına dev bir ejderha çıktı!")
    hamle = input("Savaş mı, Kaçış mı? (savas/kac): ")
    if hamle == "savas":
        print("Ejderha seni tek hamlede yedi. ÖLDÜN!")
    if hamle == "kac":
        print("Kaçtın ama ejderha arkandan alev attı, saçların yandı!")

if kapi == "mavi":
    print("Mavi kapıdan girdin ve karşında hayatının aşkı duruyor!")
    sevgili = input("Hoşlandığın kişinin adı ne? ")
    
    skor = len(isim) + len(sevgili) * 10
    print("Aşk Skorunuz Hesaplanıyor...")
    print(skor)

    if skor > 50:
        print("Evleneceksiniz! Fatih düğününüze davetli.")
    if skor <= 50:
        print("Bu iş olmaz, seni arkadaşı olarak görüyor.")

print("Oyun bitti. Kodlayan: Fatih")
