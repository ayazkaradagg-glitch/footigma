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
    'sanz': 'Lorenzo Sanz, Real Madrid president seeking re-election, kissing the Champions League trophy, May 2000, weeks before the July 2000 Real Madrid election',
    'bernabeu': 'Santiago Bernabéu stadium of Real Madrid, Madrid, aerial view with the classic roof (undated); the members season tickets Florentino Pérez promised to pay if he did not sign Figo',
    'barca_action': 'Luis Figo for FC Barcelona, Nike shirt, Camp Nou, 1998-2000; would he stay at Barcelona and pay, or become the enemy',
    'leave_madrid': 'Luis Figo on the ball for Real Madrid, Teka shirt, La Liga, 2000-01; leave and become the enemy',
    'pres_distefano': 'Luis Figo and Alfredo Di Stéfano holding the Real Madrid FIGO 10 shirt at his presentation, Madrid, 24 July 2000, eight days after Pérez won; release clause paid',
    'pres_shirt': 'Luis Figo holding his Real Madrid FIGO shirt at his presentation, Madrid, 24 July 2000; release clause paid, world record transfer from Barcelona',
    'symbol': 'Luis Figo on the ball for FC Barcelona in front of the Camp Nou crowd, Nike shirt, 1998-2000; Figo later said Barcelona leaders did not value him',
    'gaspart': 'Joan Gaspart, FC Barcelona presidential campaign stage (Passió pel Barça), Barcelona, July 2000; Barcelona president who later called Figo a traitor',
    'fans_burn': 'Barcelona fans burn a poster of Luis Figo at Camp Nou, 2000, after his move to Real Madrid; Barcelona fans called it betrayal',
    'return_pitch': 'Luis Figo in the Real Madrid 2000-01 shirt walking at Camp Nou, objects thrown on the pitch, on his return to the Camp Nou, Barcelona v Real Madrid, 21 October 2000',
    'judas_banner': 'Luis Figo warming up in a Real Madrid training top in front of a JUDAS banner held by Barcelona fans at Camp Nou, October 2000 return; banners called him Judas',
    'corner_objects': 'Luis Figo at the corner flag at Camp Nou, coins, bottles and objects thrown on the grass, pig head among them, Barcelona v Real Madrid, 23 November 2002',
    'corner_police': 'Luis Figo (Real Madrid 10, Siemens shirt) carrying the ball to take a corner at Camp Nou, riot police by the corner flag, objects on the grass, Barcelona v Real Madrid, 23 November 2002',
    'corner_security': 'Luis Figo (Real Madrid 10) with security staff and officials at Camp Nou while the match was halted, Barcelona v Real Madrid, 23 November 2002',
    'zidane': 'Zinedine Zidane presented as a Real Madrid player with Florentino Pérez and Alfredo Di Stéfano (ZIDANE 5 shirt), Madrid, July 2001; Zidane followed Figo',
    'ronaldo': 'Ronaldo in a Real Madrid shirt with the Ballon d Or and FIFA World Player awards, Santiago Bernabéu, Madrid, December 2002; Ronaldo followed',
    'galacticos3': 'Real Madrid Galácticos Luis Figo, Zinedine Zidane and Ronaldo together in Siemens Mobile shirts, 2002-03 season; the Galácticos were born',
    'ballon': 'Luis Figo holding the Ballon d Or in a Real Madrid Teka training top, Santiago Bernabéu, Madrid, December 2000; for Madrid the first Galáctico',
    'return_poster': 'Barcelona fan at Camp Nou holding the Sport newspaper FIGO PESETERO anti-poster, October 2000; for Barcelona fans a symbol of betrayal',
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
# 2) Barcelona: kupalar + taraftar sevgisi (bordo-mavi). Her cümlede ekranda bilgi: isim → 2 lig → "idol"
SH('pan', 'At Barcelona, he won', img='barca_cwc', imgs=['barca_love'], move='right', focus=[.62, .4], grade=G_BARCA, colors=[BARCA_R, BARCA_B], items=[
    LT('At Barcelona', 'LUÍS FIGO', sub='FC BARCELONA'),
    N('two league', 0, 2, sub='LEAGUE TITLES', size=200, slot='top', until='Fans'),
    K('Fans adored', 'CAMP NOU’S\n*IDOL*', 130, style='rise', slot='top'),
])
# 3) Seçim: görevdeki başkan Sanz (Mayıs 2000). Pérez'in Temmuz 2000 kampanyasına ait doğrulanmış fotoğraf bulunamadı → 24 Temmuz karesi kullanılmaz
SH('parallax', 'In July 2000, Real Madrid', img='sanz', move='in', focus=[.55, .3], grade=G_WHITE, colors=[MADRID_W, GOLD], items=[
    K('In July 2000', 'MADRID\n*VOTES*', 130, style='stamp', slot='low'),
    LT('Real Madrid held', 'LORENZO SANZ', sub='PRESIDENT · SEEKING RE-ELECTION', y=.69),
])
# 4) Vaat: Pérez adı tipografik kartta (fotoğrafı yok), görsel = vaadin konusu olan üyelerin stadı; semboller fotoğrafla çakışmaz (alt yuva)
SH('pan', 'Florentino Pérez promised', img='bernabeu', move='left', focus=[.5, .5], grade=G_WHITE, items=[
    K('Florentino Pérez', 'THE *FIGO*\nPROMISE', 150, style='stamp', slot='top', sub='FLORENTINO PÉREZ · CANDIDATE', until='If not'),
    G('icons', 'If not', items=[['x', 'NO FIGO?', ''], ['calendar', 'SEASON TICKETS', 'PAID BY PÉREZ']]),
])
# 5) Ön anlaşma: fotoğrafsız hareketli grafik (koyu zemin + ince altın çizgiler). Belge ILLUSTRATION, okunur madde metni yok.
#    Taraflar (Veiga – Pérez): Goal ("reportedly dated July 1 and signed by Figo's agent Jose Veiga"), Bleacher Report, ESPN Deportes.
SH('type', 'His agent, José Veiga', bg=['#050407', '#1C150C'], fx='none', items=[
    G('pact', 'reportedly signed', head='PRE-AGREEMENT · REPORTEDLY', parties=['JOSÉ VEIGA', 'FLORENTINO PÉREZ'], conds=['PÉREZ WINS', 'FIGO STAYS'],
      result='PENALTY', label='ILLUSTRATION', cues=[['signed'], ['won'], ['stayed'], ['penalty']]),
    N('5 billion', 0, 5000000000, sub='PESETAS · REPORTED', size=150, y=.655, color=GOLD, dur=1.0),
])
# 6) ~27 sn: izleyiciyi içine çeken soru — önceki sahnelerde kullanılmamış iki fotoğraf
SH('split', 'Would you stay', img='barca_action', img2='leave_madrid', labels=['STAY', 'LEAVE'], colors=[BARCA_R, MADRID_W], focus=[.6, .4], focus2=[.55, .35],
   tr={'type': 'glitch', 'dur': .35}, items=[
    K('Would you stay', 'STAY *&* PAY\nOR LEAVE?', 140, style='type', slot='top'),
])
# 7a) 16 Temmuz: seçim sonucu — fotoğrafsız kısa kart (24 Temmuz sunum fotoğrafı bu tarihe konmaz)
SH('type', 'On 16 July, Pérez', bg=['#0B0A08', '#3A3020'], items=[
    K('16 July', '*16* JULY', 190, style='stamp', slot='top', sub='REAL MADRID ELECTION'),
    G('icons', 'Pérez won', items=[['check', 'PÉREZ', 'NEW PRESIDENT']]),
])
# 7b) ANAHTAR AN 1: 24 Temmuz 2000 — bonservis ödendi, sunum (beyaz + altın)
SH('full', 'Eight days later', img='pres_distefano', imgs=['pres_shirt'], key=True, move='in', kb=.04, focus=[.5, .5], grade=G_WHITE, colors=[MADRID_W, GOLD], items=[
    G('transfer', 'Eight days later', frm='Barcelona', to='Real Madrid', colors=[BARCA_R, MADRID_W], until='10 billion'),
    N('10 billion', 0, 10000000000, sub='PESETAS · WORLD-RECORD FEE', size=170, y=.6, color=GOLD),
])
# 8) Figo'nun kendi anlatımı (atıf)
SH('pan', 'Figo later said', img='symbol', move='left', focus=[.45, .5], grade=G_BARCA, items=[
    K("didn't value", 'NOT *VALUED*', 150, style='rise', slot='low', sub="FIGO'S ACCOUNT"),
])
# 9) Gaspart'ın sözü (atıf) — başlık tekrarı yok: yalnız isim bandı
SH('parallax', "Barcelona's Joan Gaspart", img='gaspart', move='in', focus=[.5, .35], grade=G_BARCA, items=[
    LT("Barcelona's Joan", 'JOAN GASPART', sub='FC BARCELONA PRESIDENT', y=.6),
])
# 10) Taraftar algısı — doğrulanmış arşiv fotoğrafı (Camp Nou'da Figo posteri yakılıyor, 2000)
SH('pan', 'Barcelona fans called', img='fans_burn', move='right', focus=[.45, .45], grade=G_DARK, items=[
    K('betrayal', 'IN THEIR EYES:\n“*BETRAYAL*”', 130, style='stamp', slot='top'),
])
# 11) ANAHTAR AN 2: Ekim 2000 dönüşü — saha → "JUDAS" pankartı (kelimeyle aynı anda)
SH('parallax', 'In October 2000', img='return_pitch', imgs=['judas_banner'], key=True, move='in', focus=[.45, .5], grade=G_DARK, items=[
    K('October 2000', 'CAMP NOU\n*RETURN*', 130, style='stamp', slot='top', until='Banners'),
    G('icons', 'He took no', items=[['x', 'CORNERS', 'NONE TAKEN']]),
])
# 12) CLIMAX (görsel zirve): 23 Kasım 2002 — 3 farklı gerçek fotoğraf, kısa sert kesmeler: korner + atılan cisimler → çevik kuvvet → maç durdu
SH('full', 'On 23 November 2002', img='corner_objects', imgs=['corner_police', 'corner_security'], climax=True, peak=True, move='in', focus=[.85, .45], grade=G_DARK,
   tr={'type': 'flash', 'dur': .2}, items=[
    K('23 November', '23 NOVEMBER\n*2002*', 140, style='slam', slot='top', until='Coins'),
    K("pig's head", "A *PIG'S HEAD*", 150, style='slam', slot='top', until='The match'),
    K('halted', 'MATCH *HALTED*', 150, style='stamp', slot='low'),
])
# 13) Galácticos: söylenen iki isim, iki doğrulanmış fotoğraf
SH('split', 'Zidane and Ronaldo followed', img='zidane', img2='ronaldo', labels=['ZIDANE', 'RONALDO'], colors=[MADRID_W, GOLD], focus=[.5, .3], focus2=[.45, .25])
# 14) Figo + Zidane + Ronaldo aynı karede (2002-03) — ekranda yalnız görünen üç isim
SH('pan', 'The Galácticos were born', img='galacticos3', move='right', focus=[.5, .35], grade=G_WHITE, items=[
    K('Galácticos', 'FIGO · ZIDANE\n*RONALDO*', 115, style='rise', slot='top', y=.2),
])
# 15) Madrid için ilk Galáctico
SH('parallax', 'For Madrid, the first', img='ballon', move='in', focus=[.5, .45], grade=G_WHITE, items=[
    K('first Galáctico', 'GALÁCTICO\n*#1*', 160, style='rise', slot='top'),
])
# 16) Barcelona taraftarı için sembol — Ekim 2000 "FIGO PESETERO" posteri (videoda tek kullanım)
SH('pan', 'For Barcelona fans, a symbol', img='return_poster', move='left', focus=[.5, .35], grade=G_DARK, items=[
    K('a symbol', 'THE *OTHER*\nSIDE', 130, style='fade', slot='low', until='Every'),
])
