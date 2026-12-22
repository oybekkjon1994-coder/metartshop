"""h06 (24-30 dekabr 2026): spec, ovoz, story va tayyor reja fayllarini yozadi.
Reja `reja/h06-tayyor.json` ga tushadi — bu NASHR NAVBATI EMAS (ig_publish faqat reja/posts.json ni o'qiydi)."""
import json,os
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
I='img/';S='ig/src/'
RO,RQ,RO2,RQ2=[S+x+'.jpg' for x in('e22ea763','372e9659','44671aad','fe9bfed5')]
LQ,LK,BA,MU,MU2,CH,GU,ND,KD=[S+x+'.jpg' for x in('99f01c46','92ca88a4','672cc789','09a703b6','d5049066','a6a6de1d','97c17c27','0efad97f','51662a62')]
def im(n): return I+n+'.jpg'
RM1,RM2,BA1,BA2,CR,CR2=map(im,('real-madrid-soat-1','real-madrid-soat-2','barselona-soat-1','barselona-soat-2','ronaldo-soat-1','ronaldo-soat-2'))
AR1,AR2,MC,NA,OB,GE,AV,TU,HI=map(im,('arsenal-soat-1','arsenal-soat-2','man-city-soat-1','nasaf-soat-1','oq-borilar-2026-1','gerb-soat-1','avtoservis-soat-1','tufli-soat-1','hilol-chiroq-1'))
LI1,LI2,CH1,MU1,IT,ID,SA,KP,DG,GS=map(im,('liverpool-soat-1','liverpool-soat-2','chelsea-soat-1','man-united-soat-1','it-idish-stend-1','ismli-idish-1','salfetkadon-mashina-1','kitob-polka-1','dumaloq-gul-stend-1','gul-stellaj-1'))
VT,VD,VG=[f'yangi/veshalka-{x}.jpg' for x in ('tayyor','dokon-ai','gildirak')]
CTA="Buyurtma uchun Telegramdagi Metart shop botiga yozing!"
V=[
('01-chiziqdan-top','Klubingizni botda tanlang:',None,'#qaysiklub #викторина',"🧩 Faqat chiziqlardan taniysizmi? Lazer kesishdan oldingi chizma — qaysi klub?\nJavobni izohga yozing 👇","Узнаете клуб по одному чертежу? Пишите ответ в комментариях.",
 [(ND,"Faqat chiziqlardan taniysizmi?","Узнаете по чертежу?",3.0,"Faqat chiziqlardan taniysizmi? Qaysi klub bu?"),(ND,"3… 2… 1…","3… 2… 1…",1.5,"Uch, ikki, bir..."),(NA,"Javob: Nasaf!","Ответ: «Насаф»!",1.9,"Javob — Nasaf! Topdingizmi?"),(KD,"Sizning klubingiz ham bor","Есть и ваш клуб",1.9,"Sizning klubingiz ham shu yerda.")],"Klubingizni Metart shop botidan tanlang!"),
('02-taxmin-qiling','Narxlarni botda ko\'ring:',None,'#narx #цена',"🎯 Taxmin qiling: qaysi biri 99 000, qaysi biri 200 000?\nJavob videoda 😉","Угадайте: какие часы стоят 99 000, а какие 200 000?",
 [(MU1,"Taxmin qiling: 99, 150 yoki 200 ming?","Угадайте: 99, 150 или 200 тысяч?",3.0,"Taxmin qiling: to'qson to'qqizmi, yuz ellikmi, ikki yuzmi?"),(MU1,"Man United — 99 000","«МЮ» — 99 000 сум",1.8,"Manchester Yunayted — to'qson to'qqiz ming."),(MC,"Man City — 150 000","«Ман Сити» — 150 000 сум",1.8,"Man Siti — bir yuz ellik ming."),(OB,"Oq bo'rilar — 200 000","«Белые волки» — 200 000 сум",2.0,"Oq bo'rilar — ikki yuz ming. Topdingizmi?")],CTA),
('03-qaynota','Sovg\'ani botda tanlang:',None,'#sovgagoyasi #идеяподарка',"🎁 Qaynotangizga Yangi yilda yana choynak olasizmi? 😄\nO'zbekiston gerbi yoki milliy ruhdagi metall soat — uyning to'rida turadi.","Тестю опять чайник? Подарите часы с гербом Узбекистана.",
 [(GE,"Qaynotangizga yana choynakmi?","Тестю опять чайник?",3.0,"Qaynotangizga yana choynak olasizmi?"),(GE,"Gerbli metall soat","Часы с гербом",1.8,"Undan ko'ra gerbli soat bering."),(OB,"Futbolchi bo'lsa — Oq bo'rilar","Если болельщик — «Белые волки»",2.0,"Futbol sevsa — Oq bo'rilar."),(HI,"Yoki sokin nurli hilol","Или светильник-полумесяц",1.8,"Yoki uyiga sokin nur.")],"Qaynotangiz xursand bo'ladi. Metart shop botiga yozing!"),
('04-kafe-menyu','Logotipni yuboring:',None,'#biznes #логотип',"☕ Kafengizda menyu bor, chiroyli stullar bor. Devordagi soat-chi?\nLogotipingizni botga yuboring — soat bo'lib qanday ko'rinishini darhol ko'rasiz.","В кафе есть меню и стулья. А часы с вашим логотипом?",
 [(TU,"Kafengizda hamma narsa bor. Soat-chi?","В кафе всё есть. А часы?",3.0,"Kafengizda hamma narsa bor. Soat-chi?"),(AV,"Nomingiz devorda","Ваше название на стене",1.7,"Nomingiz devorda tursin."),(KD,"Logotipni botga yuboring","Отправьте логотип боту",1.8,"Logotipni botga yuborasiz."),(TU,"1 daqiqada ko'rasiz","Увидите за минуту",1.8,"Bir daqiqada ko'rasiz. Kofe sovimaydi!")],CTA),
('05-shkaf-olchash','Xonangizga qo\'yib ko\'ring:',None,'#interyer #интерьер',"📏 Shkaf olishdan oldin o'lchaysiz. Soatni-chi?\nXona rasmini botga yuboring — soat devorda qanday turishini oldindan ko'rasiz.","Перед покупкой шкафа вы меряете. Примерьте и часы — в боте.",
 [(LI2,"Shkafni o'lchaysiz. Soatni-chi?","Шкаф меряете. А часы?",3.0,"Shkafni olishdan oldin o'lchaysiz. Soatni-chi?"),(RM2,"Xona rasmini oling","Сфотографируйте комнату",1.7,"Xonangizni rasmga oling."),(BA2,"Botga yuboring","Отправьте боту",1.6,"Botga yuboring."),(CH1,"Devorda ko'ring — keyin oling","Примерьте — потом берите",2.1,"Devorda ko'rib, keyin olasiz. Aqlli xarid!")],"Metart shop botida sinab ko'ring!"),
('06-sex-topilmadi','DXF faylni yuboring:',None,'#dxf #лазернаярезка',"🛠 Chizma tayyor, lekin lazer sexi topilmayaptimi?\nDXF ni botga tashlang: narx darhol. 1–2 mm — 3 500, 3–4 mm — 5 000, 5–6 mm — 8 000, 8–10 mm — 15 000 so'm/metr.","Чертёж готов, а цеха нет? Отправьте DXF боту — цена сразу.",
 [(KD,"Chizma bor, sex yo'qmi?","Чертёж есть, цеха нет?",3.0,"Chizma tayyor, sex topilmayaptimi?"),(ND,"DXF ni botga tashlang","Отправьте DXF боту",1.7,"DXF faylni botga tashlang."),(NA,"Narx darhol","Цена сразу",1.5,"Narx darhol chiqadi."),(AV,"5–6 mm: 8 000 so'm / metr","5–6 мм: 8 000 сум / метр",2.2,"Qalin metall ham kesiladi!")],"Faylingizni Metart shop botiga yuboring!"),
('07-kelin-kuyov','Rangini botda tanlang:','real-madrid-soat','#realmadrid #реалмадрид',"🤍🖤 Kelin oq kiyadi, kuyov qora. Siz-chi?\nReal Madrid soati ikki rangda — 150 000 so'm. To'yga ham, yangi uyga ham sovg'a.","Невеста в белом, жених в чёрном. Часы «Реал» в двух цветах — 150 000 сум.",
 [(RO,"Kelin — oq","Невеста — в белом",3.0,"Kelin har doim oq kiyadi."),(RQ,"Kuyov — qora","Жених — в чёрном",1.7,"Kuyov esa qora."),(RO2,"Siz qaysi birini olasiz?","А вы какие возьмёте?",1.9,"Siz qaysi birini olasiz?"),(RM1,"Ikkalasi ham 150 000","Оба — 150 000 сум",2.0,"Ikkalasi ham bir yuz ellik ming. Yangi uyga sovg'a!")],CTA),
('08-divandan-turmay','Botni oching:',None,'#buyurtma #заказ',"🛋 Divandan turmasdan buyurtma: botni ochasiz, dizayn tanlaysiz, manzil yozasiz.\nQolganini biz qilamiz.","Заказ не вставая с дивана: бот, дизайн, адрес — остальное за нами.",
 [(BA1,"Divandan turmasdan buyurtma","Заказ не вставая с дивана",3.0,"Divandan turmasdan buyurtma berasizmi?"),(KD,"Botni ochasiz","Открываете бота",1.5,"Botni ochasiz."),(CH1,"Dizayn tanlaysiz","Выбираете дизайн",1.6,"Dizayn tanlaysiz."),(LI1,"Manzil yozasiz — tamom","Пишете адрес — всё",1.9,"Manzil yozasiz. Choyingiz ham sovimaydi!")],CTA),
('09-archa-ostida','Sovg\'ani botda tanlang:',None,'#yangiyil #новыйгод',"🎄 Archa ostiga nima qo'yasiz? Shokolad yeyiladi, metall soat qoladi.\nKlub soatlari 150 000 so'm.","Под ёлку: шоколад съедят, а часы останутся. Часы клубов — 150 000 сум.",
 [(BA,"Archa ostiga nima qo'yasiz?","Что положите под ёлку?",3.0,"Archa ostiga nima qo'yasiz?"),(CR2,"Shokolad yeyiladi…","Шоколад съедят…",1.6,"Shokolad bir kunda yeyiladi."),(CR,"Soat qoladi!","А часы останутся!",1.6,"Soat esa yillab qoladi."),(MC,"Klub soatlari — 150 000","Часы клубов — 150 000 сум",2.1,"Klub soatlari bir yuz ellik ming.")],CTA),
('10-kiyim-stulda','Ilgichni botda so\'rang:',None,'#veshalka #вешалка',"👕 Kiyimlar stulning suyanchig'ida yotibdimi?\nMetall kiyim ilgich — do'konga ham, uyga ham. O'lchamini o'zingiz aytasiz.","Одежда висит на стуле? Металлическая вешалка — для магазина и дома.",
 [(VD,"Kiyimlar stulda yotibdimi?","Одежда на стуле?",3.0,"Kiyimlaringiz stulda yotibdimi?"),(VT,"Metall ilgich","Металлическая вешалка",1.7,"Mana, metall ilgich."),(VG,"G'ildiragi bilan","С колёсиками",1.7,"G'ildiragi ham bor."),(VD,"Do'konga ham, uyga ham","Для магазина и дома",1.9,"Stul endi o'tirish uchun!")],"O'lchamni Metart shop botiga yozing!"),
('11-kitob-uyum','Polkani botda oling:','kitob-polka','#kitob #книги',"📚 Kitoblar stol ustida uyum bo'lib yotibdimi?\nKo'rinmas metall polka — kitoblar devorda havoda turgandek.","Книги стопкой на столе? Невидимая металлическая полка.",
 [(KP,"Kitoblar uyum-uyummi?","Книги стопкой?",3.0,"Kitoblar stol ustida uyum bo'lib yotibdimi?"),(KP,"Polka ko'rinmaydi","Полку не видно",1.7,"Polka ko'rinmaydi."),(KP,"Kitob esa turadi","А книги стоят",1.7,"Kitoblar esa devorda turadi."),(KP,"Mehmonlar hayron","Гости удивятся",1.8,"Mehmonlar sehr deb o'ylaydi!")],CTA),
('12-arsenal-sabr','Arsenal soatini oling:','arsenal-soat','#arsenal #арсенал',"❤️ Arsenal muxlisi — dunyodagi eng sabrli odam 😄\nSabringiz uchun sovg'a: Arsenal metall soati. Narxini botdan bilib oling.","Болельщик «Арсенала» — самый терпеливый. Часы «Арсенал» — в боте.",
 [(AR1,"Eng sabrli muxlis kim?","Кто самый терпеливый фанат?",3.0,"Dunyodagi eng sabrli muxlis kim?"),(AR2,"Albatta, Arsenalchi!","Конечно, фанат «Арсенала»!",1.8,"Albatta, Arsenalchi!"),(AR1,"Sabr uchun sovg'a","Подарок за терпение",1.7,"Sabringiz uchun sovg'a."),(AR2,"Soat — vaqtni sanaydi","Часы считают время",1.9,"Chempionlikkacha vaqtni sanaydi!")],CTA),
('13-salfetka-sochilgan','Salfetkadon botda:','salfetkadon-mashina','#oshxona #кухня',"🚗 Salfetkalar stol ustida sochilib yotibdimi?\nMashina shaklidagi metall salfetkadon — stolga kelgan eng kichik mashina.","Салфетки разлетаются по столу? Металлическая салфетница-машинка.",
 [(SA,"Salfetka stolda sochilganmi?","Салфетки по всему столу?",3.0,"Salfetkalar stolda sochilib yotibdimi?"),(SA,"Mashina keldi!","Машинка приехала!",1.6,"Mana, mashina keldi!"),(SA,"Benzin so'ramaydi","Бензин не просит",1.7,"Benzin ham so'ramaydi."),(SA,"Mehmonlar suratga oladi","Гости будут фотографировать",1.9,"Mehmonlar albatta suratga oladi!")],CTA),
('14-oq-borilar-200','Oq bo\'rilarni oling:','oq-borilar-2026','#oqborilar #белыеволки',"🐺 Jahon chempionati yili keldi! Oq bo'rilar muxlisimisiz?\nOq bo'rilar 2026 soati — 200 000 so'm.","Год чемпионата мира! Часы «Белые волки 2026» — 200 000 сум.",
 [(OB,"2026 — bizning yil!","2026 — наш год!",3.0,"Ikki ming yigirma oltinchi — bizning yil!"),(OB,"Oq bo'rilar devorda","«Белые волки» на стене",1.7,"Oq bo'rilar devoringizda."),(NA,"O'zbek klublari ham bor","Есть и наши клубы",1.7,"O'zbek klublari ham bor."),(OB,"200 000 so'm","200 000 сум",1.9,"Narxi ikki yuz ming. Olg'a, O'zbekiston!")],CTA),
('15-xona-qorongi','Chiroqni botda so\'rang:','hilol-chiroq','#dekor #декор',"🌙 Kechqurun xona juda qorong'i, katta chiroq esa juda yorug'mi?\nHilol shaklidagi metall chiroq — sokin, iliq nur.","Вечером темно, а люстра слишком яркая? Металлический светильник-полумесяц.",
 [(HI,"Katta chiroq juda yorug'mi?","Люстра слишком яркая?",3.0,"Katta chiroq ko'zni qamashtiryaptimi?"),(HI,"Sokin nur","Мягкий свет",1.6,"Mana sizga sokin nur."),(HI,"Metall hilol","Металлический полумесяц",1.7,"Metall hilol chiroq."),(HI,"Kechki choy uchun","Для вечернего чая",1.9,"Kechki choy endi boshqacha!")],CTA),
('16-qishda-gul','Gul stendi botda:','gul-stellaj','#gullar #цветы',"❄️ Qishda gullar deraza oldida sovuq qotyaptimi?\nMetall gul stellaji — gullarni xonaning issiq joyiga ko'chiring.","Зимой цветы мёрзнут у окна? Металлический стеллаж для цветов.",
 [(GS,"Gullar derazada sovqotyaptimi?","Цветы мёрзнут у окна?",3.0,"Gullaringiz derazada sovqotyaptimi?"),(DG,"Issiq joyga ko'chiring","Переставьте в тепло",1.7,"Ularni issiq joyga ko'chiring."),(GU,"Metall stend","Металлическая подставка",1.6,"Metall stendda."),(GS,"Gullar rahmat deydi","Цветы скажут спасибо",1.9,"Gullar sizga rahmat aytadi!")],CTA),
('17-uygonib-real','Real soatini oling:','real-madrid-soat','#realmadrid #реалмадрид',"⏰ Ertalab ko'z ochganda birinchi nimani ko'rasiz? Realchi bo'lsangiz — shu soatni.\nReal Madrid soati — 150 000 so'm.","Проснулись — и первым видите «Реал». Часы — 150 000 сум.",
 [(RQ2,"Uyg'ondingiz. Birinchi nima ko'rasiz?","Проснулись. Что видите первым?",3.0,"Ertalab uyg'ondingiz. Birinchi nimani ko'rasiz?"),(RM1,"Realni!","«Реал»!",1.5,"Albatta, Realni!"),(RQ,"Kayfiyat — chempionlarcha","Настроение — чемпионское",1.8,"Kayfiyat darrov chempionlarcha."),(RM2,"150 000 so'm","150 000 сум",1.9,"Bir yuz ellik ming. Halla Madrid!")],CTA),
('18-kok-havorang','Rangingizni tanlang:',None,'#chelsea #mancity',"💙🩵 Ko'k yoki havorang? Chelsea yoki Man City?\nIkkalasi ham 150 000 so'm. Izohda tanlovingizni yozing.","Синий или голубой? «Челси» или «Ман Сити» — по 150 000 сум.",
 [(CH1,"Ko'k yoki havorang?","Синий или голубой?",3.0,"Ko'kmi yoki havorang?"),(CH,"Chelsea — ko'k","«Челси» — синий",1.6,"Chelsi — ko'k."),(MC,"Man City — havorang","«Ман Сити» — голубой",1.7,"Man Siti — havorang."),(CH1,"Har biri 150 000","Каждые — 150 000 сум",2.0,"Har biri bir yuz ellik ming. Izohda yozing!")],CTA),
('19-telefondan-bosh','Ronaldo soati botda:','ronaldo-soat','#ronaldo #cr7',"📱 Bolangiz telefondan bosh ko'tarmayaptimi?\nDevorga Ronaldo soatini osing — hech bo'lmasa vaqtni so'rab qaraydi 😄 149 000 so'm.","Ребёнок не отрывается от телефона? Часы «Роналду» — 149 000 сум.",
 [(CR2,"Bolangiz telefondan bosh ko'tarmaydimi?","Ребёнок не отрывается от телефона?",3.0,"Bolangiz telefondan bosh ko'tarmayaptimi?"),(CR,"Devorga Ronaldo osing","Повесьте Роналду",1.7,"Devorga Ronaldoni osing."),(CR2,"Boshini ko'taradi!","Поднимет голову!",1.6,"Boshini ko'taradi, ishoning!"),(CR,"149 000 so'm","149 000 сум",1.9,"Bir yuz qirq to'qqiz ming. Siu!")],CTA),
('20-dost-ham-qidiryapti','Do\'stingiz bilan yozing:',None,'#chegirma #скидка',"🤝 Do'stingiz ham sovg'a qidiryaptimi? Birga buyurtma bering — ikkalangizga 10% chegirma.\nUni izohda belgilang.","Друг тоже ищет подарок? Закажите вместе — скидка 10% обоим.",
 [(LK,"Do'stingiz ham sovg'a qidiryaptimi?","Друг тоже ищет подарок?",3.0,"Do'stingiz ham sovg'a qidiryaptimi?"),(LQ,"Birga buyurtma bering","Закажите вместе",1.7,"Birga buyurtma bering."),(BA2,"Ikkalangizga 10%","Скидка 10% обоим",1.8,"Ikkalangizga o'n foiz chegirma."),(MU2,"Izohda belgilang!","Отметьте его в комментариях",1.9,"Hoziroq izohda belgilang!")],CTA),
('21-yil-yakuni','2027 ni kutib oling:',None,'#yangiyil #2027',"🥂 2026 tugayapti. Devoringizda shu yil nima o'zgardi?\nYangi yilni yangi soat bilan kutib oling — klub, gerb yoki o'z logotipingiz.","2026 заканчивается. Встретьте 2027 с новыми часами.",
 [(OB,"2026 tugayapti","2026 заканчивается",3.0,"Ikki ming yigirma oltinchi yil tugayapti."),(GE,"Devoringiz o'zgardimi?","Стена изменилась?",1.6,"Devoringizda nima o'zgardi?"),(BA1,"Klub","Клуб",1.3,"Klubmi,"),(AV,"Yoki logotipingiz","Или ваш логотип",1.8,"yoki o'z logotipingiz? Yangi yil muborak!")],CTA),
]
SP=[];OV=[];RE=[]
T=['10:00','14:00','18:00']
for n,(vid,end,pid,tg,cu,cr,cl,last) in enumerate(V):
    v='h06-'+vid;t=.15;ln=[];cs=[]
    for k,(s,top,ru,d,say) in enumerate(cl):
        cs.append(dict(src=s,top=top,small=ru,d=d,**({'white':True} if s in(ND,KD) else {})));ln.append([round(t,2),say]);t+=d
    ln.append([round(t,2),last])
    SP.append(dict(id=v,end=end,clips=cs));OV.append(dict(video=f'reels/{v}.mp4',out=f'reels/{v}-ovoz.mp4',lines=ln))
    bot="🤖 Logotipingizni yuboring, soatingizni darhol ko'ring va buyurtma bering: @Metart_shop_bot (t.me/Metart_shop_bot?start=dizayn)"
    if pid: bot+=f"\n👉 Shu mahsulot: t.me/Metart_shop_bot?start=p_{pid}"
    cap=f"{cu}\n\n{bot}\n📩 Savollar: Direct yoki Telegram @lazekametal\n🚚 Toshkent va butun O'zbekiston bo'ylab yetkazib beramiz\n—\n{cr}\n🤖 Заказ через бота: @Metart_shop_bot\n📩 Пишите в Direct или Telegram @lazekametal\n#metartshop #devorsoati #futbol #sovga #toshkent #часынастену #подарок #ташкент #lazerkesish #metalmahsulot {tg}"
    RE.append(dict(id=v,at=f'2026-12-{24+n//3}T{T[n%3]}',type='REEL',media=[f'repo:reels/{v}-ovoz.mp4'],caption=cap))
C=[
('k54-cta-logo3',KD,"Logotipingizni botga tashlang",None,"Soatingizni darhol ko‘rasiz · Отправьте логотип боту",104),
('k55-oqborilar','ig/src/oq-borilar-kesik.jpg',"Oq bo‘rilar 2026",'200 000 so‘m',"Jahon chempionati yili · «Белые волки»",112),
('k56-cta-qaysiklub',BA2,"Qaysi klub kerak?",None,"Botda tanlang · Какой клуб нужен? Выберите в боте",120),
('k57-cta-xona',RM2,"Xonangizga qo‘yib ko‘ring",None,"Xona rasmini botga yuboring · Примерьте на свою стену",104),
('k58-veshalka',VD,"Do‘kon uchun kiyim ilgich",None,"O‘lchamini o‘zingiz aytasiz · Металлическая вешалка",100),
('k59-salfetka',SA,"Stolga mashina keldi",None,"Metall salfetkadon · Салфетница-машинка",108),
('k60-cta-dost',LK,"Do‘stingizni taklif qiling",None,"Ikkalangizga 10% chegirma · Скидка 10% обоим",104),
('k61-cta-bugun',AR1,"Bugun buyurtma qabul qilamiz",None,"Yangi yil sovg‘asi · Принимаем заказы сегодня",100),
('k62-kitob',KP,"Polka ko‘rinmaydi, kitob turadi",None,"Ko‘rinmas metall polka · Невидимая полка",96),
('k63-hilol',HI,"Kechki sokin nur",None,"Metall hilol chiroq · Светильник-полумесяц",116),
('k64-cta-dxf',ND,"DXF yuboring — narx darhol",None,"1–2 mm: 3 500 so‘m/metr · Цена лазерной резки",100),
('k65-yil-yakuni',GE,"2027 ni yangi soat bilan kutib oling",None,"Klub, gerb yoki logotip · Встречайте 2027",92),
]
ST=[dict(id=i,src=s,title=t,sub=sub,size=z,**({'price':p} if p else {}),**({'white':True} if s in(ND,KD) else {})) for i,s,t,p,sub,z in C]
s=lambda n:f'repo:stories/{n}.jpg'
r=lambda n:f'repo:reels/h06-{V[n-1][0]}-ovoz.mp4'
DAYS=[[s('k54-cta-logo3'),s('k55-oqborilar'),r(2),s('k58-veshalka')],
[s('k57-cta-xona'),s('k63-hilol'),r(4),s('k59-salfetka')],
[s('k56-cta-qaysiklub'),s('k62-kitob'),r(8),s('k44-mancity')],
[s('k60-cta-dost'),s('k64-cta-dxf'),r(11),s('k51-chelsea')],
[s('k61-cta-bugun'),s('k55-oqborilar'),r(13),s('k47-itidish')],
[s('k65-yil-yakuni'),s('k54-cta-logo3'),r(16),s('k41-real-oq')],
[s('k56-cta-qaysiklub'),s('k58-veshalka'),r(19),s('k48-ronaldo')]]
for i,d in enumerate(DAYS):
    for h,m in zip(('09','12','16','20'),d): RE.append(dict(id=f'h06-story-12-{24+i}-{h}',at=f'2026-12-{24+i}T{h}:00',type='STORY',media=[m],caption=''))
def w(p,o): json.dump(o,open(os.path.join(R,p),'w',encoding='utf-8'),ensure_ascii=False,indent=1)
w('tools/specs-h06.json',SP);w('tools/ovoz/h06.json',dict(voice='uz-UZ-SardorNeural',rate='+15%',items=OV));w('tools/stories-h06.json',ST);w('reja/h06-tayyor.json',RE)
print(len(SP),len(ST),len(RE))
