# Luis Figo – The Transfer That Shocked Football — FOOTIGMA v1.4 deneme (seri: rivalries; renk yolculuğu: bordo-mavi → geçiş → beyaz-altın → karanlık yüksek kontrast)
# Kaynaklar ve görsel kaynakları: README.md. Kompozisyon gerekçeleri: direction.md.
# Tarafsızlık: nedenler kişilerin kendi beyanıyla (Figo later said / Gaspart later called him); "betrayal/traitor/Judas" yalnız algı/atıf olarak.
# Temsilî grafikler (ön anlaşma belgesi) "ILLUSTRATION" etiketli; okunabilir sahte madde metni yok. Uydurma manşet/alıntı yok.
BASLIK = 'Luis Figo: the transfer that shocked football'
GOLD, BARCA_R, BARCA_B, MADRID_W = '#C9A66B', '#A50044', '#004D98', '#F5F5F5'
HIGHLIGHT = ['Figo', 'Barcelona', 'Madrid', 'Pérez', 'Veiga', 'Gaspart', 'Camp', 'Nou', 'Zidane', 'Ronaldo', 'Galácticos', 'Galáctico', 'Judas']
RUMOURS = ['betrayal', 'traitor', 'judas', 'pre-agreement']
IMGINFO = {
    'hook_barca': 'Luis Figo in the FC Barcelona centenary shirt (1899-1999, Nike), 1999-2000 season; Barcelona hero',
    'hook_madrid': 'Luis Figo celebrating in the Real Madrid Teka shirt, La Liga, 2000-01 season, his first season after joining Barcelona greatest enemy',
    'barca_cwc': 'Fernando Couto, Ronaldo, Vitor Baia and Luis Figo celebrating with medals after Barcelona won the Cup Winners Cup final, Rotterdam, 14 May 1997 (Barcelona titles)',
    'barca_love': 'Luis Figo as FC Barcelona captain (armband), centenary shirt, 1999-2000; fans adored him',
    'sanz': 'Lorenzo Sanz, Real Madrid president, kissing the Champions League trophy, May 2000, weeks before the July 2000 Real Madrid election',
    'perez': 'Florentino Pérez, newly elected Real Madrid president, at Figo presentation, Santiago Bernabéu, Madrid, 24 July 2000 (promised to sign Figo)',
    'pres_distefano': 'Luis Figo and Alfredo Di Stéfano holding the Real Madrid FIGO 10 shirt at his presentation, Madrid, 24 July 2000, eight days after Pérez won; release clause paid',
    'pres_shirt': 'Luis Figo holding his Real Madrid FIGO shirt at his presentation, Madrid, July 2000; world record transfer from Barcelona',
    'stay_barca': 'Luis Figo on the ball for FC Barcelona, Kappa shirt, Camp Nou, 1995-97 seasons; stay at Barcelona',
    'barca_stayed': 'Luis Figo in a tackle for FC Barcelona, centenary shirt (1899-1999), 1999-2000; if Pérez won and Figo stayed at Barcelona, the penalty',
    'leave_madrid': 'Luis Figo on the ball for Real Madrid, Teka shirt, La Liga, 2000-01; leave and become the enemy',
    'barca_action': 'Luis Figo for FC Barcelona, Nike shirt, Camp Nou, 1998-2000; would he stay at Barcelona and pay, or become the enemy',
    'gaspart': 'Joan Gaspart, FC Barcelona presidential campaign stage (Passió pel Barça), Barcelona, July 2000; Barcelona president who later called Figo a traitor',
    'return_pitch': 'Luis Figo in the Real Madrid 2000-01 shirt walking at Camp Nou, objects thrown on the pitch, on his return to the Camp Nou, Barcelona v Real Madrid, 21 October 2000',
    'return_poster': 'Barcelona fan at Camp Nou holding the Sport newspaper FIGO PESETERO anti-poster, Figo returned to the Camp Nou, October 2000; banners called him Judas',
    'corner_objects': 'Luis Figo taking a corner at Camp Nou with objects thrown by the corner flag, Barcelona v Real Madrid, 23 November 2002',
    'corner_security': 'Luis Figo (Real Madrid 10) with security staff at Camp Nou while the match was halted, Barcelona v Real Madrid, 23 November 2002',
    'zidane': 'Zinedine Zidane presented as a Real Madrid player with Florentino Pérez and Alfredo Di Stéfano (ZIDANE 5 shirt), Madrid, July 2001; Zidane followed Figo',
    'ronaldo': 'Ronaldo in a Real Madrid shirt with the Ballon d Or and FIFA World Player awards, Santiago Bernabéu, Madrid, December 2002; Ronaldo followed',
    'galacticos': 'Real Madrid Galácticos Beckham, Figo, Ronaldo, Zidane and Raúl lined up in Siemens Mobile shirts, 2003-04 season; the Galácticos were born',
    'ballon': 'Luis Figo holding the Ballon d Or in a Real Madrid Teka training top, Santiago Bernabéu, Madrid, December 2000; for Madrid the first Galáctico',
    'symbol': 'Luis Figo on the ball for FC Barcelona in front of the Camp Nou crowd, Nike shirt, 1998-2000; for Barcelona fans a symbol of betrayal',
}
# Renk yolculuğu (sahne grade'leri)
G_BARCA = {'tint': 'rgba(120,10,60,.14)', 'saturate': 1.12}                       # bordo-mavi
G_WHITE = {'brightness': 1.12, 'contrast': 1.05, 'saturate': .82, 'tint': 'rgba(201,166,107,.12)'}   # beyaz + altın
G_DARK = {'brightness': .9, 'contrast': 1.32, 'saturate': .72, 'tint': 'rgba(10,0,20,.18)'}          # karanlık, gergin, yüksek kontrast

# 1) Kanca: iki forma, iki dünya — gerçek fotoğraflarla split + büyük tipografi (ilk kare; "betrayal" tırnak içinde = algı)
SH('split', "Luis Figo was Barcelona's hero", img='hook_barca', img2='hook_madrid', lead=0, focus=[.5, .3], focus2=[.5, .3],
   labels=['BARCELONA', 'REAL MADRID'], colors=[BARCA_R, MADRID_W], items=[
    K('Luis Figo', 'THE *€60 MILLION*\n“BETRAYAL”', 132, style='stamp'),
])
# 2) Barcelona: kupalar + taraftar sevgisi (bordo-mavi)
SH('pan', 'At Barcelona, he won', img='barca_cwc', imgs=['barca_love'], move='right', focus=[.62, .4], grade=G_BARCA, colors=[BARCA_R, BARCA_B], items=[
    LT('At Barcelona', 'LUÍS FIGO', sub='FC BARCELONA'),
])
# 3) Seçim: görevdeki başkan (Mayıs 2000 Şampiyonlar Ligi) vs aday
SH('split', 'In July 2000, Real Madrid', img='sanz', img2='perez', labels=['LORENZO SANZ · PRESIDENT', 'FLORENTINO PÉREZ · CANDIDATE'],
   colors=[MADRID_W, GOLD], focus=[.62, .3], focus2=[.55, .25], items=[
    K('election', 'REAL MADRID\n*ELECTION*', 120, style='stamp', slot='top'),
])
# 4) Vaat: kodla çizilmiş sembol (gerçek belge değil)
SH('type', 'Florentino Pérez promised', bg=['#06080A', '#2A2414'], items=[
    K('promised', 'THE *FIGO*\nPROMISE', 170, style='stamp', slot='top'),
    G('icons', 'If not,', items=[['x', 'NO FIGO?', ''], ['calendar', 'SEASON TICKETS', 'PAID BY PÉREZ']]),
])
# 5) Ön anlaşma + cezai şart (rivayet: "reportedly") — ILLUSTRATION etiketli belge, okunabilir metin yok
SH('parallax', 'His agent, José Veiga', img='stay_barca', imgs=['barca_stayed'], move='in', focus=[.4, .3], grade=G_BARCA, items=[
    G('icons', 'reportedly signed', items=[['document', 'PRE-AGREEMENT', 'ILLUSTRATION']], until='5 billion'),
    N('5 billion', 0, 5, suffix=' BILLION', sub='PESETAS · REPORTED PENALTY', color=GOLD),
])
# 6) ~27 sn: izleyiciyi içine çeken soru — iki renk arasında dramatik geçiş
SH('split', 'Would you stay', img='barca_action', img2='leave_madrid', labels=['STAY', 'LEAVE'], colors=[BARCA_R, MADRID_W],
   focus=[.6, .4], focus2=[.55, .35], tr={'type': 'glitch', 'dur': .35}, items=[
    K('Would you stay', 'STAY *&* PAY\nOR LEAVE?', 140, style='type', slot='top'),
])
# 7) ANAHTAR AN 1+2: seçim zaferi → 8 gün sonra imza/tanıtım (beyaz + altın)
SH('full', 'On 16 July, Pérez won', img='pres_distefano', imgs=['pres_shirt'], key=True, move='in', kb=.04, focus=[.5, .5], grade=G_WHITE,
   colors=[MADRID_W, GOLD], items=[
    K('Pérez won', 'PÉREZ *WINS*', 170, style='stamp', slot='top', until='Eight days'),
    G('transfer', 'Eight days later', frm='Barcelona', to='Real Madrid', colors=[BARCA_R, MADRID_W], until='10 billion'),
    N('10 billion', 0, 10, suffix=' BILLION', sub='PESETAS', color=GOLD),
    K('A world record', 'WORLD *RECORD*', 150, style='slam', slot='low'),
])
# 8) Figo'nun açıklaması (kendi beyanı)
SH('pan', 'Figo later said', img='symbol', move='left', focus=[.45, .5], grade=G_BARCA, items=[
    K("didn't value", 'NOT *VALUED*', 150, style='rise', slot='low', sub="FIGO'S ACCOUNT"),
])
# 9) Barcelona yönetimi: Gaspart'ın sözü (atıf)
SH('parallax', "Barcelona's Joan Gaspart", img='gaspart', move='in', focus=[.5, .35], grade=G_BARCA, items=[
    LT("Barcelona's Joan", 'JOAN GASPART', sub='FC BARCELONA PRESIDENT', y=.6),
    K('traitor', '“TRAITOR”', 170, style='stamp', slot='top'),
])
# 10) Taraftar algısı — tek görselsiz yazı sahnesi (karanlık bordo)
SH('type', 'Barcelona fans called', bg=['#050203', '#4A0420'], items=[
    K('betrayal', 'IN THEIR EYES:\n“*BETRAYAL*”', 150, style='stamp'),
])
# 11) ANAHTAR AN 3: Ekim 2000 dönüşü — karanlık, gergin; Sport'un "pesetero" anti-posteri
SH('pan', 'In October 2000', img='return_pitch', imgs=['return_poster'], key=True, move='right', focus=[.45, .5], grade=G_DARK, items=[
    K('October 2000', 'CAMP NOU\n*OCTOBER 2000*', 130, style='stamp', slot='top', until='Banners'),
    K('Judas', '“JUDAS”', 170, style='slam', slot='top'),
    G('icons', 'He took no', items=[['x', 'NO CORNERS', 'THAT NIGHT']]),
])
# 12) CLIMAX: 23 Kasım 2002 — gerçek arşiv montajı, geniş plan; domuz kafası yakın planı YOK
SH('full', 'On 23 November 2002', img='corner_objects', imgs=['corner_security'], climax=True, peak=True, move='in', focus=[.85, .45],
   grade=G_DARK, items=[
    K('23 November', '23 NOVEMBER\n*2002*', 140, style='slam', slot='top', until='Coins'),
    K('halted', 'MATCH *HALTED*', 150, style='stamp', slot='low'),
])
# 13) Galácticos başlangıcı
SH('split', 'Zidane and Ronaldo followed', img='zidane', img2='ronaldo', labels=['ZIDANE', 'RONALDO'], colors=[MADRID_W, GOLD], focus=[.5, .3], focus2=[.45, .25])
SH('full', 'The Galácticos were born', img='galacticos', move='out', focus=[.45, .4], grade=G_WHITE, items=[
    K('Galácticos', 'THE *GALÁCTICOS*', 150, style='rise', slot='low'),
])
# 14) Kapanış repliği — iki algı (beyaz-altın → karanlık)
SH('parallax', 'For Madrid, the first', img='ballon', move='in', focus=[.5, .45], grade=G_WHITE, items=[
    K('first Galáctico', 'THE *FIRST*', 170, style='rise', slot='top'),
])
SH('type', 'For Barcelona fans, a symbol', img='barca_love', reuse=True, color=False, focus=[.55, .4], items=[
    K('symbol', 'A *SYMBOL*', 150, style='fade', until='Every'),
])
