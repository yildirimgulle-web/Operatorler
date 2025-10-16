import random
sayi=random.randint(1,100)
#print(sayi)
i=0 puan=100
while True:
    tahmin=int(input("Sayıyı tahmin ediniz"))
    i+=1
    puan-=10
    if tahmin>sayi:
        print("Sayıyı küçültünüz")
    elif tahmin<sayi:
        print("Sayıyı büyültünüz")
    else:
        print("Doğru Tahmin")
        print(i,"denemede buldunuz")
        print(f"Puanınız{puan}")
        break