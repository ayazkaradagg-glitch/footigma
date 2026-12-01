# Adriano – The Fall of the Emperor — FOOTIGMA v1.4 deneme (seri: untold-stories + Inter mavi-siyah / Brezilya sarı-yeşil / altın override)
# Kaynaklar ve görsel kaynakları: README.md. Kompozisyon gerekçeleri: direction.md.
# Duygusal mücadele yalnızca Adriano'nun kendi beyanıyla (later said / in his own words / he says); alıntılar The Players' Tribune'den birebir.
BASLIK = 'Adriano: the fall of the Emperor'
GOLD, INTER, YEL, GRN = '#C9A66B', '#0A3D91', '#FFDF00', '#009C3B'
HIGHLIGHT = ['Adriano', 'Emperor', 'Vila', 'Cruzeiro', 'Flamengo', 'Inter', 'Imperatore', 'Argentina', 'Almir', 'Roma', 'Corinthians']
RUMOURS = ['lonely', 'depressed', 'drinking', 'waste']
IMGINFO = {
    'hook': 'Adriano (Emperor) in the Inter Milan number 10 shirt with Scudetto badge and centenary crest (1908-2008), Serie A, Milan, 2008-09 season; had everything football could offer',
    'emperor_back': 'Adriano from behind, ADRIANO 10 Inter Milan shirt, applauding the San Siro crowd, Milan, mid-2000s; they called him the Emperor',
    'inter_celeb_wide': 'Adriano celebrating a goal for Inter Milan against Sampdoria, Serie A, San Siro, mid-2000s; one thing he wanted back',
    'penha_church': 'Igreja de Nossa Senhora da Penha (Penha church), Penha, Rio de Janeiro, the neighbourhood of the Vila Cruzeiro favela where Adriano grew up (Wikimedia Commons)',
    'bernabeu': 'Adriano striking his famous free kick for Inter Milan against Real Madrid (Seedorf 10 watching), Santiago Bernabéu, Madrid, August 2001; Inter signed him',
    'fiorentina': 'Adriano on loan at Fiorentina, purple Toyota shirt, Florence, early 2002 (loaned him out)',
    'parma': 'Adriano on loan at Parma, yellow-blue Parmalat shirt, Serie A, 2002-04 seasons (loaned him out, brought back 2004)',
    'juve_shot': 'Adriano shooting with his left foot for Inter Milan against Juventus (Cannavaro, Tamoil sponsor), Serie A, 2004-06; brought him back to Inter in 2004, thunderous left foot',
    'imperatore': 'Adriano portrait in a dark Inter Milan Pirelli kit, mid-2000s, Italy; L Imperatore',
    'question': 'Adriano portrait, Inter Milan shirt with Scudetto badge, Milan, 2006-08; the emperor and his crown',
    'copa_duel': 'Adriano for Brazil against Argentina (Coloccini), Copa America final, Lima, Peru, July 2004',
    'copa_fall': 'Adriano for Brazil going past an Argentina defender, Copa America final, Lima, Peru, July 2004 (equaliser against Argentina)',
    'copa_celeb': 'Adriano celebrating his last-minute equaliser for Brazil against Argentina (Mascherano behind), Copa America final, Lima, July 2004',
    'copa_trophy': 'Adriano holding the Copa America trophy after Brazil won the final on penalties, Lima, Peru, 2004',
    'sansiro_dusk': 'San Siro stadium, Milan, empty at dusk; Adriano in his own words about his father death',
    'confed_awards': 'Adriano with the Golden Ball and Golden Shoe trophies, Brazil, 2005 FIFA Confederations Cup, Frankfurt, Germany',
    'inter_2007': 'Adriano for Inter Milan, Serie A, San Siro, 2006-07 season; league titles with Inter',
    'lonely': 'Adriano with his head down in an Inter Milan shirt against Juventus, Serie A, Italy, 2005-08; lonely and depressed in Italy',
    'praying': 'Adriano looking up with hands together in an Inter Milan shirt, Serie A, Italy, 2006-08; depressed in Italy, started drinking',
    'fla_presentation': 'Adriano smiling in a Flamengo shirt at his return presentation, Rio de Janeiro, 2009; went home',
    'fla_2009': 'Adriano for Flamengo, Brazilian title (Brasileirão) season, Rio de Janeiro, 2009-10; 19 goals',
    'roma': 'Adriano from behind in the AS Roma number 8 shirt, Serie A, Rome, 2010-11',
    'corinthians': 'Adriano with hands on his head in a Corinthians shirt, São Paulo, 2011',
    'farewell2024': 'Adriano at his farewell match, Maracanã, Rio de Janeiro, December 2024; football biggest waste, he calls himself',
    'penha_night': 'Penha church and Vila Cruzeiro area at night, Rio de Janeiro; Adriano looks for peace',
    'final_back': 'Adriano celebrating with arms raised for Inter Milan, San Siro, mid-2000s; the crown made him famous, his father',
}

# 1) Kanca: ikonik Inter fotoğrafı + büyük sinematik tipografi (ilk kare)
SH('full', 'Adriano had everything', img='hook', move='in', lead=0, focus=[.5, .28], items=[
    K('Adriano had', 'THE\n*EMPEROR*', 200, style='rise', slot='low'),
])
# 2) Lakap + vaat: sırtı dönük "ADRIANO 10" → gol sevinci (aynı kompozisyon değil: parallax)
SH('pan', 'They called him the', img='inter_celeb_wide', imgs=['emperor_back'], move='right', focus=[.5, .3])
# 3) Çocukluk: Penha (Vila Cruzeiro'nun bulunduğu semt) — doğrulanmış Commons görseli; isim bandı gerçek yeri söyler
SH('parallax', 'He grew up in', img='penha_church', move='down', focus=[.5, .4], items=[
    LT('Vila Cruzeiro', 'Penha, Rio de Janeiro', sub='HOME OF VILA CRUZEIRO'),
])
# 4) Flamengo çıkışı: doğrulanmış 2000-01 fotoğrafı bulunamadı → kodla çizilmiş kırmızı-siyah tipografik kart (fotoğraf gibi sunulmaz)
SH('type', 'Flamengo gave him', bg=['#0B0B0B', '#7A0A14'], items=[
    K('Flamengo gave', '*FLAMENGO*', 200, style='rise', color='#C8102E', sub='RIO DE JANEIRO'),
])
# 5) ANAHTAR AN 1: Inter'e geliş
SH('pan', 'Inter signed him', img='bernabeu', move='right', key=True, focus=[.52, .45], items=[
    G('transfer', 'Inter signed', frm='Flamengo', to='Inter', year=2001, colors=['#C8102E', INTER]),
])
# 6) Kiralıklar (Fiorentina → Parma)
SH('parallax', 'loaned him out', img='fiorentina', imgs=['parma'], move='up', focus=[.5, .3])
# 7) 2004 dönüşü + fizik/sol ayak — zaman çizelgesi (yalnız doğrulanmış kulüpler; kiralık yılları söylenmediği için yazılmaz)
SH('full', 'brought him back', img='juve_shot', move='in', kb=.09, focus=[.62, .45], items=[
    G('career', 'brought him back', nodes=[['LOAN', 'FIORENTINA'], ['LOAN', 'PARMA'], [2004, 'INTER']], focus=2, dur=1.6),
])
# 8) L'Imperatore — sinematik tipografi
SH('parallax', 'Italy called him', img='imperatore', move='in', focus=[.5, .3], items=[
    K("L'Imperatore", "L'IMPERATORE", 150, style='rise', color=GOLD, slot='low'),
])
# 9) ~23 sn: izleyiciyi içine çeken soru
SH('type', 'So how does', img='question', focus=[.5, .14], items=[
    K('So how does', 'THE *FALL*', 190, style='type'),
])
# 10) CLIMAX: Copa América 2004 — düello → eşitlik → sevinç → kupa (her görsel bir kez; montaj aralığı production.json'da)
SH('full', 'In July 2004', img='copa_duel', focus=[.62, .2], imgs=['copa_fall', 'copa_celeb', 'copa_trophy'], climax=True, peak=True, colors=[YEL, GRN],
   grade={'saturate': 1.15}, items=[
    G('final', 'Copa América final', year=2004, comp='Copa América final', opp='Argentina', venue='Lima, Peru', score='2-2', won=True, until='Seven goals'),
    K('Top scorer', 'TOP *SCORER*', 150, style='rise', slot='low', color=YEL),
])
# 11) ANAHTAR AN 2: babasının ölümü — uzun dip ile sessizlik, siyah-beyaz, çok yavaş yakınlaşma; babanın doğrulanmış fotoğrafı yok →
#     fotoğrafsız: karanlık zemin üzerinde ad + tarih (Adriano'nun portresiyle birlikte ad yazısı babanın fotoğrafı gibi okunuyordu). Efekt yok.
SH('type', 'Nine days later', key=True, lock=True, color=False, fx='none', tr={'type': 'dip', 'dur': 1.6}, bg=['#030303', '#141414'], items=[
    K('his father', 'ALMIR LEITE RIBEIRO', 92, style='fade', color=GOLD, sub='AUGUST 2004'),
])
# 12) Kendi sözleriyle (The Players' Tribune, 2024) — boş stadyum, sakin
SH('full', 'In his own words', img='sansiro_dusk', move='up', fx='dust', lock=True, focus=[.4, .35], tr={'type': 'dip', 'dur': .9}, items=[
    K("My father's", "“MY FATHER'S DEATH\nCHANGED MY LIFE\n*FOREVER*.”", 104, style='fade', sub="ADRIANO · THE PLAYERS' TRIBUNE"),
])
# 13) Başarılar sürdü (tek nedene bağlama yok)
SH('parallax', 'The trophies kept', img='confed_awards', imgs=['inter_2007'], focus=[.5, .3], lock=True, items=[
    G('icons', 'the 2005', items=[['cup', 'CONFEDERATIONS CUP', '2005'], ['medal', 'GOLDEN BALL', 'BEST PLAYER'], ['ball', 'GOLDEN SHOE', 'TOP SCORER']],
      title='Germany 2005', until='league titles'),
])
# 14) Duygusal mücadele — yalnız kendi beyanıyla
SH('pan', 'But Adriano later', img='praying', focus=[.32, .4], imgs=['lonely'], move='right', fx='dust', tr='fade', lock=True)
# 15) ANAHTAR AN 3: Brezilya'ya dönüş, 2009 şampiyonluğu
SH('full', 'In 2009, he went', img='fla_2009', imgs=['fla_presentation'], key=True, colors=['#C8102E', '#111111'], focus=[.56, .32], items=[
    K('went home', '*HOME*', 170, style='rise', slot='top'),
    N('19 goals', 0, 19, sub='FLAMENGO · CHAMPIONS', color=GOLD),
])
# 16) İstikrarsızlık
SH('split', 'Roma and Corinthians', img='roma', img2='corinthians', labels=['ROMA', 'CORINTHIANS'], colors=['#8E1F2F', '#F5F5F5'], focus=[.5, .3], focus2=[.5, .3])
# 17) Bugün: kendi tanımı
SH('parallax', 'Today, he calls', img='farewell2024', move='in', focus=[.3, .35], items=[
    K("football's biggest", "“FOOTBALL'S\n*BIGGEST WASTE*”", 112, style='fade', slot='low'),
])
# 18) Vila Cruzeiro'da huzur
SH('full', 'In Vila Cruzeiro, he', img='penha_night', move='out', kb=.05, fx='dust', items=[
    K('peace', '*PEACE.*', 190, style='fade'),
])
# 19) Kapanış repliği (slogan + soru motorun kapanış kartında)
SH('type', 'The crown made', img='final_back', tr='fade', items=[
    K('The crown made', 'THE EMPEROR\n*AND THE SON*', 118, style='rise'),
])
