"""h05 (17-23 dekabr 2026): spec, ovoz, story va tayyor reja fayllarini yozadi.
Reja `reja/h05-tayyor.json` ga tushadi — bu NASHR NAVBATI EMAS (ig_publish faqat reja/posts.json ni o'qiydi)."""
import json,os
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
I='img/';S='ig/src/'
RO,RQ,RO2,RQ2=[S+x+'.jpg' for x in('e22ea763','372e9659','44671aad','fe9bfed5')]
LQ,LK,BA,MU,MU2,CH,GU,ND,KD=[S+x+'.jpg' for x in('99f01c46','92ca88a4','672cc789','09a703b6','d5049066','a6a6de1d','97c17c27','0efad97f','51662a62')]
def im(n): return I+n+'.jpg'
RM1,RM2,BA1,BA2,CR,CR2=map(im,('real-madrid-soat-1','real-madrid-soat-2','barselona-soat-1','barselona-soat-2','ronaldo-soat-1','ronaldo-soat-2'))
AR1,AR2,MC,NA,OB,GE,AV,TU,HI=map(im,('arsenal-soat-1','arsenal-soat-2','man-city-soat-1','nasaf-soat-1','oq-borilar-2026-1','gerb-soat-1','avtoservis-soat-1','tufli-soat-1','hilol-chiroq-1'))
LI1,LI2,CH1,MU1,IT,ID,SA,KP,DG,GS=map(im,('liverpool-soat-1','liverpool-soat-2','chelsea-soat-1','man-united-soat-1','it-idish-stend-1','ismli-idish-1','salfetkadon-mashina-1','kitob-polka-1','dumaloq-gul-stend-1','gul-stellaj-1'))
CTA="Buyurtma uchun Telegramdagi Metart shop botiga yozing!"
# id, end, product_id, teglar, caption_uz, caption_ru, [(src, top, small_ru, sek, ovoz)], yakuniy ovoz
V=[
('01-2-hafta','Sovg\'ani botda tanlang:',None,'#yangiyil #новыйгод',"🎄 Yangi yilgacha 2 hafta qoldi. Sovg'a-chi?\nPaypoq emas — yillab devorda turadigan narsa bering 😄","До Нового года 2 недели. Подарите то, что останется на стене.",
 [(RM2,"2 hafta qoldi. Sovg'a-chi?","До Нового года 2 недели",3.0,"Yangi yilga ikki hafta qoldi. Sovg'a tayyormi?"),(BA2,"Yana paypoqmi?","Опять носки?",1.9,"Yana paypoq olasizmi?"),(CR,"Ronaldo — 149 000 so'm","Роналду — 149 000 сум",2.2,"Undan ko'ra Ronaldo bering!"),(LI1,"Yillab devorda turadi","Останется на годы",1.9,"Bu yillab devorda turadi.")],CTA),
('02-logo-telefonda','Logotipni yuboring:',None,'#logotip #biznes',"📱 Logotipingiz telefonda yotibdimi? Uni devorga chiqaramiz.\nBotga yuboring — soat bo'lib qanday ko'rinishini darhol ko'rasiz.","Логотип лежит в телефоне? Отправьте боту и увидите его в виде часов.",
 [(KD,"Logotipingiz telefonda yotibdimi?","Логотип пылится в телефоне?",3.0,"Logotipingiz telefonda yotibdimi?"),(AV,"Devorga chiqaramiz!","Вынесем на стену",1.8,"Keling, devorga chiqaramiz!"),(TU,"Salonga ham, do'konga ham","Для салона и магазина",1.9,"Salonga ham, do'konga ham bo'ladi."),(ND,"Botga rasm yuborasiz — xolos","Просто отправьте картинку",1.9,"Botga rasm yuborasiz, xolos.")],"Telegramda Metart shop botini oching!"),
('03-real-kun-tun','Real soatini oling:','real-madrid-soat','#realmadrid #реалмадрид',"🤍 Realchi do'stingizga nima olishni bilmayapsizmi?\nReal Madrid devor soati — 150 000 so'm. Rangini o'zi tanlasin.","Не знаете, что подарить мадридисту? Часы «Реал» — 150 000 сум.",
 [(RO2,"Realchi do'stga nima olasiz?","Что подарить мадридисту?",3.0,"Realchi do'stingizga nima olishni bilmayapsizmi?"),(RO,"Oq — klassika","Белые — классика",1.6,"Oq rangi — klassika."),(RQ,"Qora — jiddiy odamga","Чёрные — для серьёзных",1.8,"Qorasi — jiddiy odamga."),(RM1,"150 000 so'm","150 000 сум",1.9,"Narxi bir yuz ellik ming so'm.")],"Realni Metart shop botidan oling!"),
('04-devor-bosh','Devoringizda ko\'ring:',None,'#interyer #интерьер',"🧱 Televizor tepasi bo'm-bo'sh turibdimi?\nXonangiz rasmini botga yuboring — soat qanday turishini ko'rasiz.","Пустая стена над телевизором? Отправьте фото комнаты боту и примерьте часы.",
 [(AR2,"Devoringiz nega bo'sh?","Почему стена пустая?",3.0,"Televizor tepasi nega bo'sh turibdi?"),(LI2,"Xonani rasmga oling","Сфотографируйте комнату",1.8,"Xonangizni rasmga oling."),(RM2,"Botga yuboring","Отправьте боту",1.6,"Botga yuboring."),(CH1,"Soatni o'z devoringizda ko'ring","Примерьте на свою стену",2.0,"Soatni o'z devoringizda ko'rasiz!")],"Metart shop botida sinab ko'ring!"),
('05-dxf-kutish','DXF faylni yuboring:',None,'#dxf #лазернаярезка',"📐 Lazer narxini bilish uchun yarim kun kutasizmi?\nDXF faylni botga yuboring. 1–2 mm — 3 500 so'm/metr, 3–4 mm — 5 000, 5–6 mm — 8 000, 8–10 mm — 15 000.","Ждёте расчёт полдня? Отправьте DXF боту. Резка 1–2 мм — 3 500 сум/м.",
 [(ND,"Lazer narxini kun bo'yi kutasizmi?","Ждёте расчёт целый день?",3.0,"Lazer narxini kun bo'yi kutyapsizmi?"),(KD,"DXF faylni botga tashlang","Отправьте DXF боту",1.8,"Faylni botga tashlang."),(NA,"Narx darhol chiqadi","Цена сразу",1.6,"Narx darhol chiqadi."),(AV,"1–2 mm: 3 500 so'm / metr","1–2 мм: 3 500 сум / метр",2.2,"Bir metri uch yarim ming so'mdan!")],"Faylingizni Metart shop botiga yuboring!"),
('06-barca-xona','Barsa soatini oling:','barselona-soat','#barcelona #барселона',"🔵🔴 O'g'lingiz xonasida hali ham plakat osilganmi?\nPlakat yirtiladi, metall yirtilmaydi. Barselona soati — 150 000 so'm.","Плакат порвётся, металл — нет. Часы «Барселона» — 150 000 сум.",
 [(BA,"Xonada hali ham plakatmi?","Всё ещё плакат на стене?",3.0,"Xonada hali ham plakat osilganmi?"),(BA2,"Plakat yirtiladi","Плакат порвётся",1.6,"Plakat yirtiladi."),(BA1,"Metall yirtilmaydi!","Металл — нет!",1.7,"Metall yirtilmaydi!"),(BA,"Barselona — 150 000 so'm","«Барселона» — 150 000 сум",2.2,"Barselona soati — bir yuz ellik ming.")],CTA),
('07-mushuk-idish','Idishni botda oling:','it-idish-stend','#uyhayvonlari #питомцы',"🐾 Idishni har kuni oshxonaning narigi burchagidan topasizmi?\nMetall stend, 2 ta zanglamas idish bilan — 139 900 so'm.","Миски ездят по всей кухне? Подставка с двумя мисками — 139 900 сум.",
 [(IT,"Idish yana oshxonani kezyaptimi?","Миска снова гуляет по кухне?",3.0,"Idish yana oshxonani kezib yuribdimi?"),(IT,"Metall stend","Металлическая подставка",1.7,"Metall stend joyida turadi."),(ID,"Ismini ham yozamiz","Напишем и кличку",1.8,"Ismini ham yozib beramiz."),(IT,"2 idish bilan — 139 900","С 2 мисками — 139 900 сум",2.2,"Itingiz rahmat deydi. Vovullab!")],CTA),
('08-usta-belgi','Servisingiz soati:','avtoservis-soat','#avtoservis #автосервис',"🔧 Mijoz servisingiz nomini eslab qolmayaptimi?\nNomingiz yozilgan metall soat qiling — har soatga qaraganda o'qiydi.","Клиенты не помнят название сервиса? Часы с вашим именем напомнят.",
 [(AV,"Mijoz nomingizni eslaydimi?","Клиент помнит ваше название?",3.0,"Mijoz servisingiz nomini eslaydimi?"),(AV,"Soatga qaraydi — nomni o'qiydi","Смотрит на часы — читает название",2.1,"Soatga qaraydi, nomingizni o'qiydi."),(TU,"Salon uchun ham yasaymiz","Делаем и для салонов",1.8,"Salonlarga ham yasaymiz."),(KD,"Logotipni botga yuboring","Отправьте логотип боту",1.8,"Logotipni botga yuboring.")],"Metart shop botida ko'rinishini ko'ring!"),
('09-chelsea-kok','Chelsea soatini oling:','chelsea-soat','#chelsea #челси',"💙 Chelsea muxlisiga sovg'a topish qiyinmi?\nKo'k metall soat — 150 000 so'm. O'yin vaqtini o'tkazib yubormaydi 😄","Подарок фанату «Челси»: синие металлические часы — 150 000 сум.",
 [(CH,"Chelsea muxlisiga sovg'a topolmadingizmi?","Ищете подарок фанату «Челси»?",3.0,"Chelsi muxlisiga sovg'a topolmadingizmi?"),(CH1,"Ko'k. Metall. Chiroyli.","Синие. Из металла.",1.8,"Mana: ko'k va metalldan."),(CH,"Qo'lda shunday turadi","Вот так в руке",1.6,"Qo'lda mana shunday turadi."),(CH1,"150 000 so'm","150 000 сум",2.0,"O'yinga ham kech qolmaydi!")],CTA),
('10-real-barsa-aka','Ikkalasi ham botda:',None,'#realmadrid #barcelona',"🤍🔵🔴 Uyda biri Realchi, biri Barsachimi? Janjalni devorga ko'chiring.\nHar biri 150 000 so'm. Siz qaysi tomondasiz?","Дома один за «Реал», другой за «Барсу»? Часы — по 150 000 сум.",
 [(RQ2,"Akangiz Realchi, siz Barsachimi?","Брат за «Реал», а вы за «Барсу»?",3.0,"Akangiz Realchi, siz Barsachimisiz?"),(BA1,"Bu devor — sizniki","Эта стена ваша",1.6,"Bu devor sizniki."),(RO,"Bunisi — akangizniki","А эта — брата",1.7,"Narigisi akangizniki."),(BA,"Har biri 150 000 so'm","Каждые — 150 000 сум",2.2,"Har biri bir yuz ellik ming. Tinchlik bebaho!")],CTA),
('11-buyurtma-qiyinmi','Boshlash uchun yozing:',None,'#buyurtma #заказ',"🤔 Buyurtma berish qiyin deb o'ylaysizmi? Uch qadam: botni ochasiz, rasm yuborasiz, tasdiqlaysiz.","Думаете, заказать сложно? Три шага в боте — и готово.",
 [(KD,"Buyurtma berish qiyinmi?","Сложно заказать?",2.8,"Buyurtma berish qiyin deb o'ylaysizmi?"),(ND,"1. Botni ochasiz","1. Открываете бота",1.6,"Bir: botni ochasiz."),(NA,"2. Rasm yuborasiz","2. Отправляете картинку",1.7,"Ikki: rasm yuborasiz."),(AR1,"3. Tasdiqlaysiz","3. Подтверждаете",1.7,"Uch: tasdiqlaysiz. Osh damlashdan oson!")],CTA),
('12-manu-talaba','Man United botda:','man-united-soat','#manutd #манчестерюнайтед',"❤️ Cho'ntak yupqa, sovg'a esa kerakmi?\nManchester United soati — 99 000 so'm.","Бюджет маленький, а подарок нужен? Часы «МЮ» — 99 000 сум.",
 [(MU2,"Pul kam, sovg'a kerakmi?","Денег мало, а подарок нужен?",3.0,"Pul kam, sovg'a esa kerakmi?"),(MU,"Manchester United soati","Часы «Манчестер Юнайтед»",1.8,"Manchester Yunayted soatini oling."),(MU1,"99 000 so'm","99 000 сум",1.9,"To'qson to'qqiz ming so'm."),(MU2,"Do'stingiz narxini bilmaydi","Друг цену не узнает",2.0,"Narxini do'stingizga aytmaymiz!")],CTA),
('13-dadam-hammasi-bor','Dadangizga tanlang:',None,'#dadamga #папе',"👨 «Menga hech narsa kerak emas» deydigan dadangiz bormi?\nUnga shunday soat bering: jim turadi, lekin har kuni ko'rinadi.","Папа говорит «ничего не надо»? Подарите часы, которые видно каждый день.",
 [(GE,"Dadam: «Menga hech narsa kerakmas»","Папа: «Мне ничего не нужно»",3.0,"Dadangiz hech narsa kerakmas deydimi?"),(OB,"Futbol ko'radimi?","Смотрит футбол?",1.6,"Futbol ko'radimi?"),(NA,"Nasafchimi?","Болеет за «Насаф»?",1.5,"Yo Nasafchimi?"),(AV,"Mashina tuzatadimi?","Чинит машину?",1.9,"Yo garajdan chiqmaydimi? Soati bor!")],CTA),
('14-narx-sorama','O\'lchamni botda tanlang:',None,'#narx #цена',"💬 «Narxi qancha?» deb yozib, javob kutib o'tirasizmi?\nO'z dizayningizdagi soat: 30 sm — 120 000, 40 sm — 150 000, 50 sm — 200 000, 60 sm — 250 000 so'm.","Часы по вашему дизайну: 30 см — 120 000, 40 см — 150 000, 50 см — 200 000, 60 см — 250 000 сум.",
 [(TU,"«Narxi qancha?» — mana javob","«Сколько стоит?» — отвечаем",2.8,"Narxi qancha deysizmi? Mana javob."),(KD,"30 sm — 120 000","30 см — 120 000 сум",1.8,"O'ttiz santimetr — bir yuz yigirma ming."),(NA,"40 sm — 150 000","40 см — 150 000 сум",1.9,"Qirq santimetr — bir yuz ellik."),(AV,"60 sm — 250 000","60 см — 250 000 сум",2.1,"Oltmish santimetr — ikki yuz ellik ming.")],CTA),
('15-liverpool-yurak','Liverpool botda:','liverpool-soat','#liverpool #ливерпуль',"🔴 O'yin tugadi, kayfiyat qolsin desangiz — Liverpool soatini osing.\nNarxini bot aytadi.","Матч закончился, а настроение осталось: часы «Ливерпуль».",
 [(LI2,"O'yin tugadi. Endi nima?","Матч окончен. Что дальше?",3.0,"O'yin tugadi. Endi devorga qaraysizmi?"),(LQ,"Qizil — yurakdagilarga","Красные — для преданных",1.8,"Qizili — yurakdan kuyganlarga."),(LK,"Qora — vazminlarga","Чёрные — для спокойных",1.8,"Qorasi — vazminlarga."),(LI1,"Yolg'iz yurmaysiz!","Вы не одни!",1.8,"Qaysi biri sizga yarashadi?")],CTA),
('16-ayamga-gul','Gul stendi botda:','dumaloq-gul-stend','#gullar #цветы',"🌸 Ayangizning gullari deraza tokchasiga sig'mayaptimi?\nG'ildirakli metall stend — gul ham, deraza ham joyida.","Мамины цветы не помещаются на подоконник? Металлическая подставка на колёсиках.",
 [(GS,"Deraza tokchasi gulga to'ldimi?","Подоконник занят цветами?",3.0,"Ayangizning gullari tokchaga sig'mayaptimi?"),(GU,"Metall stend","Металлическая подставка",1.6,"Mana, metall stend."),(DG,"G'ildiragi ham bor","Есть колёсики",1.8,"G'ildiragi bor, surish oson."),(GS,"Oyna yana ochiladi!","Окно снова открывается!",1.9,"Deraza ham nihoyat ochiladi!")],CTA),
('17-ronaldo-7','Ronaldo soati botda:','ronaldo-soat','#ronaldo #cr7',"7️⃣ O'g'lingiz uyg'onmayaptimi? Balki soati zerikarlidir.\nRonaldo soati — 149 000 so'm.","Сын не просыпается? Часы «Роналду» — 149 000 сум.",
 [(CR,"O'g'lingiz maktabga uyg'onmaydimi?","Сын не встаёт в школу?",3.0,"O'g'lingiz maktabga uyg'onmayaptimi?"),(CR,"Ronaldo kutib turibdi","Роналду уже ждёт",1.8,"Ronaldo allaqachon turgan!"),(CR2,"149 000 so'm","149 000 сум",2.0,"Narxi bir yuz qirq to'qqiz ming."),(CR,"Siuuu — darsga!","Сиу — на урок!",1.7,"Siu, darsga yugurdik!")],CTA),
('18-mancity-ustida','Man City botda:','man-city-soat','#mancity #манчестерсити',"🩵 City muxlisi ekaningizni uyga kirgan mehmon biladimi?\nMan City soati — 150 000 so'm.","Гости знают, за кого вы болеете? Часы «Ман Сити» — 150 000 сум.",
 [(MC,"Mehmon kim uchun kuyishingizni biladimi?","Гости знают, за кого вы болеете?",3.0,"Mehmon kimga muxlisligingizni biladimi?"),(MC,"Endi so'ramaydi","Теперь не спросят",1.6,"Endi so'rab o'tirmaydi."),(MC,"Man City — 150 000 so'm","«Ман Сити» — 150 000 сум",2.2,"Man Siti soati — bir yuz ellik ming."),(MU1,"Yunaytedchi bo'lsa — choysiz","Фанатам «МЮ» — без чая",1.9,"Yunaytedchi mehmonga choy yo'q. Hazil!")],CTA),
('19-dost-chegirma','Do\'stingizni chaqiring:',None,'#chegirma #скидка',"🤝 Yolg'iz olsangiz — to'liq narx. Do'stingizni taklif qilsangiz — ikkalangizga 10% chegirma.\nUni izohda belgilang.","Пригласите друга — скидка 10% обоим.",
 [(MU,"Nega to'liq narx to'laysiz?","Зачем платить полную цену?",3.0,"Nega to'liq narx to'laysiz?"),(AR1,"Do'stingizni taklif qiling","Пригласите друга",1.7,"Do'stingizni taklif qiling."),(BA2,"Ikkalangizga 10% chegirma","Скидка 10% обоим",2.0,"Ikkalangizga o'n foiz chegirma."),(LK,"U-chi? Qarzingizni uzdingiz","Друг будет доволен",1.9,"Do'stlik foydali bo'lsin-da!")],CTA),
('20-oxirgi-hafta','Kech qolmang:',None,'#yangiyil #подарокнановыйгод',"⏰ 31-dekabr kuni do'kon kezib yurasizmi?\nSovg'ani hozir botda buyurtma qiling. Metall soat buyurtmaga yasaladi, vaqt kerak.","Бегать по магазинам 31 декабря? Закажите подарок сейчас.",
 [(LI1,"31-dekabrda do'kon kezasizmi?","Снова по магазинам 31 декабря?",3.0,"Yana o'ttiz birinchi dekabrda yugurasizmi?"),(CH1,"Hozir buyurtma bering","Закажите сейчас",1.7,"Hozir buyurtma bering."),(GE,"Bemalol o'rab qo'yasiz","Успеете упаковать",1.8,"Bemalol o'rab ham qo'yasiz."),(RM2,"Bayramda choy ichasiz","А в праздник — отдых",1.9,"Bayramda esa choy ichib o'tirasiz!")],CTA),
('21-soat-bormi','Soatingizni tanlang:',None,'#sovga2027 #часы',"🕰 Uyingizdagi soat oxirgi marta qachon kimgadir yoqqan?\nEskisini almashtiring: klub, gerb yoki o'z logotipingiz.","Пора сменить старые часы: клуб, герб или ваш логотип.",
 [(GE,"Soatingizni kimdir maqtaganmi?","Ваши часы кто-нибудь хвалил?",3.0,"Uyingizdagi soatni kimdir maqtaganmi?"),(AR2,"Buni so'rashadi","Про эти спросят",1.7,"Mana buni so'rashadi."),(OB,"Buni rasmga olishadi","Эти сфотографируют",1.8,"Buni rasmga olishadi."),(RO2,"Bunisini esa so'rab olishadi!","А эти попросят себе",2.0,"Bunisini esa so'rab ketishadi!")],CTA),
]
SP=[];OV=[];RE=[]
T=['10:00','14:00','18:00']
for n,(vid,end,pid,tg,cu,cr,cl,last) in enumerate(V):
    v='h05-'+vid;t=.15;ln=[];cs=[]
    for k,(s,top,ru,d,say) in enumerate(cl):
        cs.append(dict(src=s,top=top,small=ru,d=d,**({'white':True} if s in(ND,KD) else {})));ln.append([round(t,2),say]);t+=d
    ln.append([round(t,2),last])
    SP.append(dict(id=v,end=end,clips=cs));OV.append(dict(video=f'reels/{v}.mp4',out=f'reels/{v}-ovoz.mp4',lines=ln))
    bot="🤖 Logotipingizni yuboring, soatingizni darhol ko'ring va buyurtma bering: @Metart_shop_bot (t.me/Metart_shop_bot?start=dizayn)"
    if pid: bot+=f"\n👉 Shu mahsulot: t.me/Metart_shop_bot?start=p_{pid}"
    cap=f"{cu}\n\n{bot}\n📩 Savollar: Direct yoki Telegram @lazekametal\n🚚 Toshkent va butun O'zbekiston bo'ylab yetkazib beramiz\n—\n{cr}\n🤖 Заказ через бота: @Metart_shop_bot\n📩 Пишите в Direct или Telegram @lazekametal\n#metartshop #devorsoati #futbol #sovga #toshkent #часынастену #подарок #ташкент #lazerkesish #metalmahsulot {tg}"
    RE.append(dict(id=v,at=f'2026-12-{17+n//3}T{T[n%3]}',type='REEL',media=[f'repo:reels/{v}-ovoz.mp4'],caption=cap))
C=[
('k40-cta-2hafta',RM2,"Yangi yilga 2 hafta. Sovg‘a tayyormi?",None,"Botda tanlang · До Нового года 2 недели",96),
('k41-real-oq',RO2,"Realchi do‘stga",'150 000 so‘m',"Rangi tanlovda · Часы «Реал Мадрид»",116),
('k42-barca-plakat',BA,"Plakat emas, metall",'150 000 so‘m',"Barselona soati · Часы «Барселона»",116),
('k43-cta-logo2',KD,"Logotipingiz soat bo‘lsa-chi?",None,"Botga yuboring, darhol ko‘ring · Отправьте логотип",100),
('k44-mancity',MC,"Man City",'150 000 so‘m',"Часы «Манчестер Сити»",120),
('k45-cta-devor',LI2,"Devoringizda ko‘rib, keyin oling",None,"Xona rasmini botga yuboring · Примерьте на стену",100),
('k46-olcham',TU,"O‘z dizayningiz 120 000 so‘mdan",None,"30 sm · 40 sm · 50 sm · 60 sm · По вашему дизайну",96),
('k47-itidish',ID,"Idishiga ismini yozamiz",None,"Uy hayvoningizga · Миска с кличкой",112),
('k48-ronaldo',CR,"Siuuu! Soat bo‘ldi",'149 000 so‘m',"Ronaldo muxlisiga · Часы «Роналду»",116),
('k49-dost10',AR1,"Do‘stingiz bilan 10% chegirma",None,"Ikkalangizga ham · Скидка 10% обоим",100),
('k50-dxf',ND,"DXF tashlang, narxni oling",None,"1–2 mm: 3 500 so‘m/metr · Цена резки сразу",104),
('k51-chelsea',CH1,"Chelsea",'150 000 so‘m',"Chelsea soati · Часы «Челси»",120),
('k52-cta-kech',GE,"31-dekabrni kutmang",None,"Buyurtma ochiq · Закажите подарок сейчас",112),
('k53-manu',MU2,"100 mingdan arzon sovg‘a",'99 000 so‘m',"Manchester United · Часы «МЮ»",104),
]
ST=[dict(id=i,src=s,title=t,sub=sub,size=z,**({'price':p} if p else {}),**({'white':True} if s in(ND,KD) else {})) for i,s,t,p,sub,z in C]
s=lambda n:f'repo:stories/{n}.jpg'
r=lambda n:f'repo:reels/h05-{V[n-1][0]}-ovoz.mp4'
DAYS=[[s('k40-cta-2hafta'),s('k41-real-oq'),r(2),s('k15-arsenal')],
[s('k42-barca-plakat'),s('k45-cta-devor'),r(5),s('k12-liverpool')],
[s('k43-cta-logo2'),s('k44-mancity'),r(7),s('k48-ronaldo')],
[s('k46-olcham'),s('k51-chelsea'),r(10),s('k49-dost10')],
[s('k50-dxf'),s('k53-manu'),r(14),s('k31-oqborilar')],
[s('k47-itidish'),s('k52-cta-kech'),r(17),s('k42-barca-plakat')],
[s('k41-real-oq'),s('k23-nasaf'),r(20),s('c2-qaysiklub')]]
for i,d in enumerate(DAYS):
    for h,m in zip(('09','12','16','20'),d): RE.append(dict(id=f'h05-story-12-{17+i}-{h}',at=f'2026-12-{17+i}T{h}:00',type='STORY',media=[m],caption=''))
def w(p,o): json.dump(o,open(os.path.join(R,p),'w',encoding='utf-8'),ensure_ascii=False,indent=1)
w('tools/specs-h05.json',SP);w('tools/ovoz/h05.json',dict(voice='uz-UZ-SardorNeural',rate='+15%',items=OV));w('tools/stories-h05.json',ST);w('reja/h05-tayyor.json',RE)
print(len(SP),len(ST),len(RE))
