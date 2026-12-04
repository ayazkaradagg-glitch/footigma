# Luis Suárez – The Bite That Shocked the World — FOOTIGMA v1.4 deneme (seri: dark-side)
# Kaynaklar ve görsel kaynakları: README.md. Kompozisyon gerekçeleri: direction.md.
# Dil nötr: "monster/cannibal/animal" yok, psikolojik teşhis yok. Isırık izi yakın planı, diş/kan efekti, sarsıntılı şok efekti yok (fx='none').
# Tek alıntı: Suárez'in 30 Haziran 2014 açıklaması ("suffered the physical result of a bite"). Manşet/gazete görseli yok.
# FIFA kararı kartı temsilîdir ("ILLUSTRATION"): okunacak madde metni yok; yalnız seslendirilen maddeler.
BASLIK = 'Luis Suárez: the bite that shocked the world'
URU, ITA, BAR_R, BAR_B = '#7BAFD4', '#1F3A93', '#A50044', '#004D98'
HIGHLIGHT = ['Suárez', 'Chiellini', 'Uruguay', 'Italy', 'Natal', 'FIFA', 'Barcelona', 'Liverpool', 'Ajax', 'Bakkal', 'Ivanović', 'Godín', 'Messi', 'Neymar', 'Berlin']
RUMOURS = []
IMGINFO = {
    'hook': 'Luis Suárez (Uruguay 9, light-blue 2014 World Cup shirt) celebrating his goal, Uruguay v England, Arena de São Paulo, 19 June 2014; five days before he bit an opponent at the World Cup',
    'teeth': 'Luis Suárez (Uruguay 9, white) holding his teeth after the clash with Giorgio Chiellini (behind), Italy v Uruguay, Arena das Dunas, Natal, 24 June 2014; and it was not the first time',
    'lfc': 'Luis Suárez celebrating a goal for Liverpool (red 2013-14 Warrior shirt), Premier League away match, December 2013; he had just scored 31 Premier League goals for Liverpool',
    'natal': 'Arena das Dunas stadium, Natal, Brazil, aerial view before the 2014 World Cup (architect press photo, 2014); Uruguay faced Italy in Natal on 24 June 2014',
    'clash_wide': 'Luis Suárez holding his teeth and Giorgio Chiellini on the ground after the clash, Italy v Uruguay, Natal, 24 June 2014; ten minutes from time Suárez clashed with Chiellini',
    'shoulder2': 'Giorgio Chiellini shows his shoulder while Uruguay 18 Gabriel Ramírez stands beside him, Italy v Uruguay, Natal, 24 June 2014; Chiellini pulled down his shirt and showed the referee his shoulder',
    'ref_thumb': 'Luis Suárez (Uruguay 9, white away shirt) gesturing to referee Marco Rodríguez, Italy v Uruguay, Natal, 24 June 2014; nine international matches and four months from all football',
    'godin': 'Diego Godín celebrating his header with Uruguay team-mates (white away shirts), Italy v Uruguay, Natal, 24 June 2014; Godín headed the winner 1-0',
    'faceoff': 'Luis Suárez (Uruguay, white) and Giorgio Chiellini (Italy, blue) face to face, Italy v Uruguay, Natal, 24 June 2014; what would you have given him',
    'ajax': 'Luis Suárez, Ajax captain (AEGON shirt, armband) in a Champions League match, Amsterdam, autumn 2010 (2010-11 group stage ball); in 2010 at Ajax he bit PSV\'s Otman Bakkal',
    'ivanovic': 'Branislav Ivanović (Chelsea, blue) and Luis Suárez (Liverpool, red) on the pitch, Liverpool v Chelsea, Anfield, 21 April 2013; in 2013 at Liverpool he bit Chelsea\'s Branislav Ivanović',
    'aftermath': 'Luis Suárez sitting on the pitch holding his mouth, Italy players behind, Italy v Uruguay, Natal, 24 June 2014; two days after Natal FIFA banned him',
    'shoulder': 'Giorgio Chiellini (Italy 3) pulls his shirt aside to show his shoulder next to Uruguay 18 Gabriel Ramírez, Italy v Uruguay, Natal, 24 June 2014; FIFA banned him',
    'referee': 'Referee Marco Rodríguez walking past Luis Suárez (Uruguay 9, white), Italy v Uruguay, Natal, 24 June 2014; no card was shown',
    'balcony': 'Luis Suárez on a balcony at the Uruguay team base in Brazil, Uruguay training polo, late June 2014; on 30 June Suárez apologised',
    'cas': 'Château de Béthusy, headquarters of the Court of Arbitration for Sport, Lausanne (building exterior); in August the Court of Arbitration for Sport upheld the ban',
    'barca': 'Luis Suárez holding the SUÁREZ 9 Barcelona shirt at his presentation, Camp Nou, Barcelona, 19 August 2014; by then Barcelona had already signed him',
    'debut': 'Luis Suárez (Barcelona, 2014-15 shirt) with Sergio Ramos and Dani Carvajal (Real Madrid), Real Madrid v Barcelona, Santiago Bernabéu, Madrid, 25 October 2014; he debuted in October against Real Madrid',
    'msn': 'Luis Suárez, Neymar and Lionel Messi celebrating together in the Barcelona 2014-15 shirt, 2015; with Messi and Neymar',
    'berlin': 'Luis Suárez celebrating his goal in front of photographers, Juventus v Barcelona, Champions League final, Olympiastadion, Berlin, 6 June 2015; he scored in the Champions League final in Berlin',
    'trophy': 'Luis Suárez lifting the Champions League trophy, Barcelona, Olympiastadion, Berlin, 6 June 2015; less than a year after Natal he was lifting the trophy',
}
G_URU = {'brightness': .98, 'contrast': 1.08, 'saturate': .85, 'sepia': 0, 'tint': 'rgba(60,110,160,.08)'}     # Uruguay açık mavi
G_TENSE = {'brightness': .9, 'contrast': 1.14, 'saturate': .62, 'sepia': 0, 'tint': 'rgba(8,14,30,.24)'}     # 2014 olay: koyu, gergin (İtalya laciverti)
G_BAN = {'brightness': .74, 'contrast': 1.16, 'saturate': .45, 'sepia': 0, 'tint': 'rgba(30,4,6,.3)'}          # ceza: siyah + kırmızı
G_SPOT = {'brightness': 1.04, 'contrast': 1.1, 'saturate': .7, 'sepia': 0, 'tint': 'rgba(8,14,30,.14)'}      # spotlight sahneleri: ışık zaten çevreyi karartıyor
G_BARCA = {'brightness': 1.08, 'contrast': 1.1, 'saturate': 1.16, 'sepia': 0, 'tint': 'rgba(165,0,68,.06)'}   # Barcelona: canlı blaugrana

# 1) Kanca: net Uruguay 2014 portresi + büyük başlık (ilk kare); "And" ile olay arşiv karesi
SH('full', 'Luis Suárez bit', img='hook', imgs=['teeth'], cuts=['And'], foci={'teeth': [.6, .3]}, lead=0, move='in', kb=.04, focus=[.3, .3], grade=G_URU, fx='none', colors=[URU, '#F5F5F5'], items=[
    K('Luis', 'THE BITE THAT\n*SHOCKED THE WORLD*', 128, style='rise', y=.62, until='And', shift=-.3),
    K('first', 'NOT THE\n*FIRST TIME*', 140, style='rise', slot='top'),
])
SH('pan', 'He had just scored', img='lfc', move='right', focus=[.45, .35], grade=G_URU, fx='none', tr='fade', items=[
    N('31', 0, 31, sub='PREMIER LEAGUE GOALS · LIVERPOOL', size=230, y=.44),
])
SH('full', 'On 24 June 2014', img='natal', move='in', kb=.03, focus=[.5, .75], grade=G_TENSE, fx='none', tr='fade', colors=[URU, ITA], items=[
    K('24 June', '24 JUNE\n*2014*', 150, style='rise', slot='top', until='Uruguay'),
    G('versus', 'Uruguay', names=['URUGUAY', 'ITALY'], subs=['WORLD CUP', 'NATAL'], colors=[URU, ITA], y=.6),
])
# 2) Olay (anahtar an, spotlight): geniş kare → omuz → hakem; kesmeler kelimeye
SH('spotlight', 'Ten minutes from time', img='clash_wide', imgs=['shoulder2', 'referee'], cuts=['Chiellini pulled', 'No card'], foci={'shoulder2': [.6, .3], 'referee': [.5, .3]}, key=True, move='in', kb=.03, focus=[.3, .4], grade=G_SPOT, fx='none', tr={'type': 'dip', 'dur': .5}, items=[
    K('No card', 'NO\n*CARD*', 170, style='slam', slot='top'),
])
SH('parallax', 'Minutes later', img='godin', move='left', focus=[.4, .35], grade=G_TENSE, fx='none', tr='fade', colors=[URU, ITA], items=[
    G('score', '1-0', home='URU', away='ITA', score='1-0', prev='0-0', event='GOAL', colors=[URU, ITA]),
])
SH('pan', 'What would you', img='faceoff', move='in', kb=.03, focus=[.5, .35], grade=G_TENSE, fx='none', tr='fade', items=[
    K('What', 'WHAT WOULD YOU\n*HAVE GIVEN HIM?*', 130, style='rise', slot='top', until='third'),
    K('third', 'THE THIRD\n*TIME*', 160, style='slam', slot='top'),
])
# 3) Üç olay zaman çizelgesi: her satır söylendiği an; Ajax/Liverpool söylendiğinde o kulübün gerçek fotoğrafı
SH('parallax', 'In 2010, at Ajax', img='ajax', imgs=['ivanovic'], cuts=['Liverpool'], foci={'ivanovic': [.6, .35]}, move='in', kb=.02, focus=[.5, .25], grade=G_TENSE, fx='none', tr='fade', items=[
    G('table', 'In 2010', title='THREE INCIDENTS', rows=[['2010', 'AJAX v PSV', 'BAKKAL', 'x'], ['2013', 'LIVERPOOL v CHELSEA', 'IVANOVIĆ', 'x'], ['2014', 'URUGUAY v ITALY', 'CHIELLINI', 'x']], y=.5),
])
# 4) Climax: Natal arşivi (3 farklı gerçek kare, kesmeler kelimeye) → FIFA karar kartı; vuruşlar 9 ve 4'te
SH('full', 'Two days after Natal', img='aftermath', imgs=['shoulder', 'ref_thumb'], cuts=['FIFA', 'nine'], foci={'shoulder': [.45, .25], 'ref_thumb': [.62, .3]}, climax=True, peak=True, move='in', kb=.05, focus=[.55, .35], grade=G_BAN, fx='none', tr={'type': 'dip', 'dur': .4}, items=[
    G('ruling', 'banned', head='FIFA DISCIPLINARY COMMITTEE', date='26 JUNE 2014', items=['THE THIRD INCIDENT', '9 INTERNATIONAL MATCHES', '4-MONTH BAN'], stamp='BANNED', badge='ILLUSTRATION', badgeSize=30, cues=[['banned'], ['nine'], ['four'], ['football']], y=.55),
])
SH('spotlight', 'On 30 June', img='balcony', key=True, move='in', kb=.025, focus=[.4, .35], grade=dict(G_SPOT, saturate=.5), fx='none', tr={'type': 'dip', 'dur': .5}, items=[
    K('suffered', '“SUFFERED THE PHYSICAL\n*RESULT OF A BITE*”', 96, style='fade', slot='top', sub='— LUIS SUÁREZ\nSTATEMENT · 30 JUNE 2014', subSize=38),
])
SH('pan', 'In August', img='cas', move='left', focus=[.5, .5], grade=G_TENSE, fx='none', tr='fade', items=[
    LT('August', 'LAUSANNE', sub='SWITZERLAND', until='upheld'),
    K('upheld', 'BAN UPHELD\n*TRAINING ALLOWED*', 120, style='rise', slot='top', sub='CAS · AUGUST 2014', subSize=40),
])
# 5) Barcelona: canlı blaugrana, müzik parlar
SH('spotlight', 'By then', img='barca', imgs=['debut'], cuts=['He debuted'], foci={'debut': [.75, .3]}, key=True, move='in', kb=.04, focus=[.5, .25], grade=G_BARCA, tr='fade', colors=[BAR_R, BAR_B], items=[
    G('transfer', 'Barcelona', frm='Liverpool', to='Barcelona', colors=['#C8102E', BAR_R], y=.88, until='He debuted'),
    LT('Real', 'BERNABÉU', sub='EL CLÁSICO · DEBUT'),
])
SH('parallax', 'With Messi and Neymar', img='msn', imgs=['berlin'], cuts=['he scored'], foci={'berlin': [.45, .35]}, move='in', kb=.02, card=1.1, focus=[.5, .3], grade=G_BARCA, tr='fade', colors=[BAR_R, BAR_B], items=[
    LT('Messi', 'MESSI · SUÁREZ · NEYMAR', sub='BARCELONA', until='scored'),
    LT('final', 'OLYMPIASTADION', sub='JUVENTUS v BARCELONA'),
])
SH('full', 'Less than a year', img='trophy', move='in', kb=.03, focus=[.4, .3], grade=G_BARCA, tr='fade', colors=[BAR_R, BAR_B], items=[
    G('icons', 'Less', items=[['cup', 'LA LIGA', ''], ['cup', 'COPA DEL REY', ''], ['cup', 'CHAMPIONS LEAGUE', '']], y=.88),
])
