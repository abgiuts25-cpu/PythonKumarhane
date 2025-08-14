import random

def rulet(a):


    global tmy, i, o1, o2, gmh
    oynanan=[]


    u=0
    yo=0
    print("Kumarhanemize hoşgeldiniz")

    while yo<100:

        print("Bakiyeniz",a)
        toplam=0
        ruslot=input("Rulet oynamak isterseniz rulet, zar oynamak isterseniz zar yazın,blackjack oynamak için blackjack yazın")
        if ruslot=="rulet":
            oynanan.append("Rulet")

            print("Rulet masasına hosgeldiniz")
            print("Masada 18 adet siyah,18 adet kırmızı,1 adet de yesil bölme vardır")
            print("Belli türlerde bahisler vardır bu bahis türlerinden istediginizi secip ona göre oynayabilirseniz \n")

            masa = []

            kirmizi = []
            siyah = []
            yesil = [0]
            secim = []
            i = 0
            k = 0

            while i <= 36:
                masa.append(i)

                i = i + 1
            masa.remove(0)

            while k < 18:
                d = random.choice(masa)
                kirmizi.append(d)
                masa.remove(d)
                f = random.choice(masa)

                siyah.append(f)
                masa.remove(f)

                k = k + 1

            i = 0

            while i <= 36:
                masa.append(i)

                i = i + 1
            i = 0

            print("Yeşil renkteki sayi", yesil)
            print("Kırmızı renkteki sayilar", kirmizi)
            print("Siyah renkteki sayilar", siyah)
            print("\n")
            print("Bakiyeniz",a)
            print("Oynayabileceginiz bahis türleri:")
            print(
                "düzine'yi seçerseniz 1-12,13-24,25-36 arasından birer sayı seçersiniz eğer bu sayilardan biri çıkarsa paranızın 12 katını alirsiniz")
            print("sayı'yi seçerseniz seçtiğiniz sayinin gelmesi halinde paranızın 36 katını alırsınız")
            print(
                "yarı'yı seçerseniz 1-18 veya 19-36 arasından bir sayının gelicegini seçmiş olursunuz eğer bu gelirse paranızın 2 katını alırsınız")
            print("renk'i secerseniz seçtiğiniz rengin gelmesi halinde paranızın 2 katını alırsınız")
            print(
                "tekçift'i seçerseniz sayının ya tek ya da çift geliceğini seçerseniz eğer gelen sayi sizin seçtiğiniz kategorideyse paranızın 2 katını alırsınız")
            print("Rulet masasından çıkmak için bitir'i tuşlayınız")
            print("Kasaya 5000$ borçlanabilirsin borcun 5000$'ı gördüğü anda oyundan çıkarılırsın")
            while u<100:




                at=input("Hangi tür bir bahis oynamak istersiniz")
                bh=int(input("Oynamak istediğiniz bahis miktarı:"))

                if at=="düzine":
                    print("Düzineyi oynamayı seçtiniz")

                    while i<3:
                        sec=int(input("sırasıyla 1-12,13-24,25-36 arasında sayilar secin"))
                        secim.append(sec)
                        i=i+1
                    rast=random.choice(masa)

                    if rast in secim:
                        print("Masanın seçtiği sayi",rast,"Sizin sayilariniz ise",secim,"Masanın seçtiği sayi sizin sayılarınızın arasında oldugu için kazandınız")
                        print("Paranız 12'ye katlanıcak")
                        print("Eski bakiyeniz",a)
                        a=a+bh*12
                        toplam=toplam+bh*12
                        print("Yeni bakiyeniz",a)
                        secim.clear()
                        i=0
                    else:
                        print(
                            "Masanın seçtiği sayi" , rast , "Sizin sayilariniz ise" , secim , "Masanın seçtiği sayi sizin sayılarınızın arasında olmadığı için kaybettiniz")
                        print("Paranızı kaybettiniz")
                        a=a-bh
                        toplam=toplam-bh
                        print("Mevcut bakiyeniz",a)
                        if a < -5000:
                            print("Kasaya olan borcunuz", a, "Rulet masasından çıkarıldınız")
                            break
                        i=i+1
                        secim.clear()
                        i=0


                elif at=="sayı":
                    sec=int(input("0-36 arasında bir sayi seçin"))
                    rast=random.choice(masa)
                    if rast==sec:
                        print("Sizin seçtiğiniz sayi",sec,"Masanin sayisi ise",rast,"Sayilariniz aynı olduğu için kazandınız")
                        print("Paranızın 36 katını kazandınız")
                        a=a+bh*36
                        toplam=toplam+bh*36
                        print("Mevcut bakiyeniz",a)

                    else:
                        print("Sizin seçtiğiniz sayi",sec,"Masanin seçtiği sayi ise",rast,"Sayilariniz ayni olmadıği için kaybettiniz")
                        print("Paranızı kaybettiniz")
                        a=a-bh
                        toplam=toplam-bh
                        print("Mevcut bakiyeniz",a)
                        if a < -5000:
                            print("Kasaya olan borcunuz", a, "Rulet masasından çıkarıldınız")
                            break

                elif at=="yarı":
                    sec=int(input("1-18 veya 19-36 arasında bir sayinin gelip gelmiyceğini belirle. Eğer 1'i seçersen 1-18,2'yi seçerrsen 19-36'yı seçmiş olursun"))
                    rast=random.choice(masa)
                    if sec==1:
                        if rast<=18:
                            print("Gelen sayi",rast,"Bu sayi sizin seçtiğiniz 1-18 aralığında oldugu için kazandınız")
                            print("Paranız ikiye katlandı")
                            a=a-bh+bh*2
                            toplam=toplam+bh*2
                            print("Mevcut bakiyeniz",a)
                        else:
                            print("Gelen sayi", rast, "Bu sayi sizin seçtiğiniz 1-18 aralığında olmadığı  için kaybettiniz")
                            print("Paranızı kaybettiniz")
                            a =a-bh
                            toplam=toplam-bh
                            print("Mevcut bakiyeniz", a)
                            if a<-5000:
                                print("Kasaya olan borcunuz",a,"Rulet masasından çıkarıldınız")
                                break
                    elif sec==2:
                        if rast>=19:

                                print("Gelen sayi", rast, "Bu sayi sizin seçtiğiniz 19-36 aralığında oldugu için kazandınız")
                                print("Paranız ikiye katlandı")
                                a = a-bh+ bh*2
                                toplam=toplam+bh*2
                                print("Mevcut bakiyeniz", a)
                        else:
                                print("Gelen sayi",rast, "Bu sayi sizin seçtiğiniz 19-36 aralığında olmadığı  için kaybettiniz")
                                print("Paranızı kaybettiniz")
                                a = a-bh
                                toplam=toplam-bh
                                print("Mevcut bakiyeniz", a)
                                if a<-5000:
                                    print("Kasaya olan borcunuz",a,"Rulet masasından çıkarıldınız")
                                    break

                elif at=="renk":
                    sec=int(input("Kırmızı mı sıyah mı yoksa yeşil mi gelicek diye belirle: 1'i seçersen kırmızı, 2'yi seçersen siyah 3'ü seçersen yeşil demektir"))
                    rast = random.choice(masa)
                    if sec==1:
                        if rast in kirmizi:
                            print("Kırmızı rengin geliceğiniz seçtiniz ve gelen sayi kırmızı renk olan",rast)
                            print("Paranız ikiye katlandı")
                            a=a-bh+bh*2
                            toplam=toplam+bh*2
                            print("Mevcut bakiyeniz",a)
                        else:
                            print("Kırmızı rengin geleceğiniz seçtinz ama gelen sayi siyah renk olan",rast)
                            print("Paranızı kaybettiniz")
                            a=a-bh
                            toplam=toplam-bh
                            print("Mevcut bakiyeniz",a)
                            if a<-5000:
                                print("Kasaya olan borcunuz",a,"Rulet masasından çıkarıldınız")
                                break
                    elif sec==2:
                        if rast in siyah:
                            print("Siyah rengin geliceğiniz seçtiniz ve gelen sayi siyah renk olan", rast)
                            print("Paranız ikiye katlandı")
                            a = a-bh+ bh*2
                            toplam=toplam+bh*2
                            print("Mevcut bakiyeniz", a)
                        else:
                            print("siyah rengin geleceğiniz seçtinz ama gelen sayi kırmızı renk olan", rast)
                            print("Paranızı kaybettiniz")
                            a = a-bh
                            toplam=toplam-bh
                            print("Mevcut bakiyeniz", a)
                            if a<-5000:
                                print("Kasaya olan borcunuz",a,"Rulet masasından çıkarıldınız")
                                break
                    elif sec==3:
                        if rast in yesil:
                            print("Seçtiğiniz renk yeşil masanın seçtiği sayi ise yeşil renk olan",rast)
                            print("Paranız 36'ya katlandı")
                            a=a-bh+bh*36
                            toplam=toplam+bh*36
                            print("Mevcut bakiyeniz",a)
                        else:
                            if rast in kirmizi:
                                print("Yeşil rengin geleceğini seçtiniz ama yeşil renk gelmedi, gelen sayi kırmızı renkte olan",rast)
                            else:
                                print("Yeşil rengin geleceğini seçtiniz ama yeşil renk gelmedi, gelen sayi siyah renkte olan",rast)

                        print("Paranızı kaybettiniz")
                        a=a-bh
                        toplam=toplam-bh
                        print("Mevcut bakiyeniz",a)
                        if a < -5000:
                            print("Kasaya olan borcunuz", a, "Rulet masasından çıkarıldınız")
                            break

                elif  at=="tekçift":
                    sec=int(input("Sayinizin tek mi çift mi geleceğini seçin. 1:Tek, 2:çift demek"))
                    rast=random.choice(masa)
                    if sec==1:
                        if rast%2==1:
                            print("Tek sayi seçtiniz, Gelen sayi da tek sayi olan",rast)
                            print("Paranız ikiye katlandı")
                            a=a-bh+bh*2
                            toplam=toplam+bh*2
                            print("Mevcut bakiyeniz",a)
                        else:
                            print("Tek sayi seçtiniz,ancak gelen sayi bir çift sayi olan",rast)
                            print("Paranızı kaybettiniz")
                            a=a-bh
                            toplam=toplam-bh
                            print("Mevcut bakiyeniz",0)
                            if a<-5000:
                                print("Kasaya olan borcunuz",a,"Rulet masasından çıkarıldınız")
                                break
                    elif sec==2:
                        if rast%2==0:
                            print("Seçtiğiniz sayi çift, gelen sayi ise bir çift sayi olan",rast)
                            print("Paranız ikiye katlandı")
                            a=a-bh+bh*2
                            toplam=toplam+bh*2
                            print("Mevcut bakiyeniz",a)

                        else:
                            print("Seçtiğiniz sayi çift, ancak gelen sayi bir tek sayi olan",rast)
                            print("Paranızı kaybettiniz")
                            a=a-bh
                            toplam=toplam-bh
                            print("Mevcut bakiyeniz",a)
                            if a < -5000:
                                print("Kasaya olan borcunuz", a, "Rulet masasından çıkarıldınız")
                                break
                elif at=="bitir":
                    print("Rulet masasından çıkış yaptınız")
                    print("Son durumda bakiyeniz:",a)
                    break


            u=u+1

        elif ruslot=="zar":
            oynanan.append("Zar")
            print("Zar Oyununa hoşgeldiniz")
            print("Zar oyununda Kurpiyere karşı oynayabilirsiniz zardaki sayısı büyük olan kazanır ve parası ikiye katlanır")
            print("Zardaki sayiyi tahmin etme oyunu oynıyabilirsin eğer sayıyı tahmin ederseniz paranız 6'ya katlanır")
            print("Zarın katsayısına göre oyun oynayabilirsin eğer 2'nin katsayısı seçerseniz paranız 2'ye eğer 3'ün katsayısı seçerseniz paranız 2'ye katlanır")
            u=0
            while u<100:
                sec=int(input("Kurpiyere karşı oynamak için :1 , sayi tahmini için:2, katsayi için:3, zar oyunundan çıkmak için 4'e basın"))
                rt = int(input("Yatırmak istediğiniz miktarı girin"))
                if sec==1:

                    krp=random.randint(1,6)
                    you=random.randint(1,6)


                    print("Kurpiyerin zarı",krp)
                    print("Sizin zarınız ",you)
                    if you>krp:
                        a=a+rt*2
                        toplam=toplam+rt*2
                        print("Siz kazandınız.Mevcut bakiyeniz",a)
                        print("Paranız ikiye katlandı")
                    elif krp>you:

                        a=a-rt
                        toplam=toplam-rt
                        print("Kaybettiniz mevcut bakiyeniz",a)
                        if a < -5000:
                            print("Kumarhaneye olan borcunuz", a)

                            break
                    else:
                        print("Durum berabere paranız iade edildi")
                        a=a+rt
                        toplam=toplam

                elif sec==2:
                    art=int(input("1-6 arasında geliceğini tahmin ettiğiniz sayiyi girin"))
                    krp=random.randint(1,6)
                    if art==krp:
                        print("Sizin seçtiğiniz sayi",rt,", zardan gelen sayi ise",krp,", Kazandınız.")
                        print("Paranız 6'ya katlandı")
                        a=a+rt*6
                        toplam=toplam+rt*6
                        print("Mevcut bakiyeniz",a)
                    else:
                        print("Sizin seçtiğin sayi",rt,"Zardaki sayi ise",krp,", bu yüzden kaybettiniz")
                        a=a-rt
                        toplam=toplam-rt
                        print("Mevcut bakiyeniz",a)
                        if a < -5000:
                            print("Kumarhaneye olan borcunuz", a)
                            break
                elif sec==3:
                    art=int(input("2'nin katları için:2, 3'ün katları için:3 'ü tuşlayın"))
                    krp=random.randint(1,6)
                    if art==2:
                        if krp%2==0:
                            print("Gelen sayi 2'nin katı olan",krp)
                            print("Paran 2'ye katlandı")
                            a=a+rt*2
                            toplam=toplam+rt*2
                            print("Mevcut bakiyen",a)
                        else:
                            print("Gelene sayi 2'nin katı değil gelen sayi ",krp)
                            print("Paranı kaybettin")
                            a=a-rt
                            toplam=toplam-rt
                            print("Mevcut bakiyen",a)
                            if a<-5000:
                                print("Kumarhaneye olan borcunuz",a)
                                break
                    elif art==3:
                        if krp%3==0:
                            print("Gelen sayi 3'nin katı olan",krp)
                            print("Paran 3'e katlandı")
                            a=a+rt*3
                            toplam=toplam+rt*3
                            print("Mevcut bakiyen",a)
                        else:
                            print("Gelene sayi 3'ün katı değil gelen sayi ",krp)
                            print("Paranı kaybettin")
                            a=a-rt
                            toplam=toplam-rt
                            print("Mevcut bakiyen",a)
                            if a<-5000:
                                print("Kumarhaneye olan borcunuz",a)
                                break
                elif sec==4:
                    print("Zar oyunundan çıktınız")
                    print("Mevcut bakiyeniz",a)
                    break


                u=u+1












        elif ruslot =="bitir":
            print("Kumarhaneden çıkış yaptınız")
            print("Mevcut bakiyeniz",a)
            print("Oynadığınız oyunlar ise",oynanan)
            break


        elif ruslot=="blackjack":

            oynanan.append("Blackjack")
            print("Blackjack oyununa hoşgeldiniz")
            print("Bu oyunda sırasıyla 1-10 arasında rastgele karlar seçicez")
            print("Kağıt seçmeyi bıraktığımız anda kartlardaki sayilarin toplamı büyük olan kazanıcak")
            print("Eğer kağıtlarımızın toplamı 21'den büyük olursa otomatik olarak kaybedicez")
            print("Kartların toplamı 21 olursa ise otomatik olarak kazanırız")
            print("Bu oyunda kazanırsanız paranızın iki katını alırsınız")
            i=0
            o1=0
            o2=0
            iku=0
            tmy=0

            gmh=int(input("Bahsinizi giriniz"))
            while tmy<50:

                dev = input("Blackjack masasında oyuna başlamak için evet, masadan çıkmak için hayır'a basın")
                if dev == "evet":
                    while i<50:

                        ans = input("Kart çekmek ister misiniz eğer evet derseniz kart çekersiniz ")
                        ant=input("rakip kart çekicek mi:")
                        if ans=="evet" and ant=="evet":
                            oo = random.randint(1, 10)
                            o1 = o1 + oo
                            print("sizin sayiniz", oo)
                            print("Kartlarinizin toplamı", o1)
                            boot = random.randint(1, 10)
                            o2 = o2 + boot
                            print("Rakibin sayisi", boot)
                            print("Rakibin kartlarinin toplamş", o2)
                            if o1>21:
                                print("Kartlarınızın toplamı 21'den   büyük olduğu için kaybettin ")
                                a=a-gmh
                                print("Mevcut bakiyen",a)
                                o1,o2=0,0
                                break
                            elif o2>21:
                                print("Kurpiyerin kartlarının toplamı 21'den büyük olduğu için kazandın")
                                a=a+gmh
                                print("Mevcut bakiyen", a)
                                o1, o2 = 0, 0
                                break
                            elif o1>21 and o2>21:
                                print("İkinizin de kartlari 21'de büyük olduğu için ikiniz de kaybettiniz")
                                a=a-gmh
                                print("Mevcut bakiyen", a)
                                o1, o2 = 0, 0
                                break
                            elif o1==21:
                                print("Kartlarinizi toplamı 21 olduğu için otomatik olarak kazandınız")
                                a=a+gmh
                                print("Mevcut bakiyen", a)
                                o1, o2 = 0, 0
                                break
                            elif o2==21:
                                print("rakibin kartlarinin toplami 21 olduğu için otomatik olarak rakip kazandı")
                                a=a-gmh
                                print("Mevcut bakiyen", a)
                                o1, o2 = 0, 0
                                break

                        elif ans=="evet" and ant!="evet":
                            oo = random.randint(1, 10)
                            o1 = o1 + oo
                            print("sizin sayiniz", oo)
                            print("Kartlarinizin toplamı", o1)
                            print("Rakibin kartlarinin toplamş", o2)
                            if o1 > 21:
                                print("Sizin Karlarinizin toplamı 21'den büyük olduğu için otomatikmen kaybettiniz.")
                                print("Rakibin kartlarinin toplamı", o2)
                                print("Sizin kartlarinizin toplamı", o1)
                                a=a-gmh
                                print("Mevcut bakiyen", a)
                                o1, o2 = 0, 0
                                break
                            if o1==21:
                                print("Kartarinizin toplamı 21 olduğu için otomatik olarak kazandınız")
                                print("Mevcut bakiyen", a)
                                a=a+gmh
                                o1, o2 = 0, 0
                                break

                        elif ant=="evet" and ans!="evet":
                            boot = random.randint(1, 10)
                            o2 = o2 + boot
                            print("Rakibin sayisi", boot)
                            print("Rakibin kartlarinin toplamş", o2)
                            print("Sizin kartlarinizin toplamı",o1)
                            if o2>21:

                                print("Rakibin Karlarinizin toplamı 21'den büyük olduğu için otomatikmen siz kazandınız.")
                                print("Rakibin kartlarinin toplamı",o2)
                                print("Sizin kartlarinizin toplamı",o1)
                                a=a+gmh
                                print("Mevcut bakiyen", a)
                                o1, o2 = 0, 0
                                break
                            if o2==21:
                                print("Rakibin kartlarinin toplamı 21 olduğu için otomatik olarak yenildiniz")
                                a=a-gmh
                                print("Mevcut bakiyen", a)
                                o1, o2 = 0, 0
                                break



                        elif ant!="evet" and ans!="evet":
                            print("İkiniz de kart seçmeyi bıraktınız")
                            print("Sizin kartlarınızın toplamı",o1)
                            print("Rakibin kartlarinin toplamı",o2)
                            if o1>o2:
                                print("Tebrikler rakibi yendiniz")
                                a=a+gmh
                                print("Mevcut bakiyen", a)
                                o1, o2 = 0, 0
                                break
                            elif o2>o1:
                                print("Kaybettiniz")
                                a=a-gmh
                                print("Mevcut bakiyen", a)
                                o1, o2 = 0, 0
                                break
                            elif o1==o2:
                                print("Sonuç berabere!")
                                a=a
                                print("Mevcut bakiyen", a)
                                o1, o2 = 0, 0
                                break


                else:
                    print("Blackjack masasından çıkış yaptınız")
                    print("Mevcut bakiyen", a)
                    o1, o2 = 0, 0
                    break




                i=i+1

                tmy = tmy + 1



        yo=yo+1






rulet(5000)


        






