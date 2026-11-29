# Benfica & the curse of Béla Guttmann — FOOTIGMA v1.3 (seri: mysteries, nostaljik ton)
# Kaynaklar ve görsel kaynakları: README.md. Kompozisyon kararlarının gerekçesi: direction.md.
BASLIK = 'Benfica: the 100-year curse of Béla Guttmann'
BEN, MIL, SEV, GOLD = '#E31B23', '#111111', '#F2F2F2', '#C9A66B'
HIGHLIGHT = ['Guttmann', 'Benfica', 'Eusébio', 'Vienna', 'Milan', 'Sevilla']
IMGINFO = {
    'guttmann': 'Béla Guttmann, Benfica coach, early 1960s, archive photo (the man who cursed the club)',
    'luz': 'Estádio da Luz, Benfica stadium in Lisbon, night match and fans (the curse still lives today)',
    'guttmann_arms': 'Béla Guttmann, Benfica coach, arms crossed, early 1960s',
    'guttmann_cups': 'Béla Guttmann holding the two European Cups won by Benfica, 1961 and 1962',
    'cup1962': 'Benfica player with the European Cup, Benfica 1961 1962 era',
    'guttmann_portrait': 'Béla Guttmann, Benfica coach, early 1960s; he walked out of the club, pay rise refused',
    'final1963': 'European Cup final 1963, Benfica v AC Milan, Wembley; Benfica reached the final and lost',
    'final1963b': 'European Cup final 1963, Wembley, Benfica v AC Milan, goalmouth action; Benfica lost the final',
    'eusebio_wembley': 'Eusébio of Benfica in action at Wembley, 1960s finals; lost again',
    'eusebio': 'Eusébio, Benfica legend, portrait',
    'final1990': 'AC Milan captain lifts the European Cup after beating Benfica, final in Vienna, 1990',
    'final2014': 'Sevilla and Benfica line up before the 2014 Europa League final, Turin',
    'final2014b': 'Sevilla v Benfica, 2014 Europa League final, Turin',
    'final2014c': 'Sevilla v Benfica, 2014 Europa League final, Turin, lost on penalties',
}

# 1) Kanca (0-2,8 sn): tam ekran net yüz + kanca cümlesi (kullanıcının birebir cümlesi)
SH('full', 'One man cursed', img='guttmann', move='in', lead=0, focus=[.27, .38], items=[
    K('One man cursed', 'ONE MAN CURSED\nA *FOOTBALL CLUB*', 150, style='rise', y=.14),
])
# 2) Bugün: Estádio da Luz, kırmızı ışıklar
SH('parallax', 'And more than sixty', img='luz', move='up', grade={'brightness': 1.2}, about='Benfica curse today', items=[
    K('the curse still lives', 'THE CURSE\nSTILL *LIVES*', 160, style='fade'),
])
# 3) İsim
SH('pan', 'His name was', img='guttmann_arms', move='right', items=[
    LT('Béla Guttmann', 'Béla Guttmann', sub='BENFICA COACH'),
])
# 4) 1961 ve 1962: iki Avrupa Kupası (görsel üstte, zaman çizelgesi altta)
SH('type', 'In 1961 and 1962', img='guttmann_cups', imgs=['cup1962'], items=[
    G('career', 'In 1961 and', nodes=[[1961, 'BERN'], [1962, 'AMSTERDAM']], focus=1, slot='low'),
    K('two European Cups', '*2* EUROPEAN CUPS', 100, y=.67),
])
# 5) Araştırma panosu: maaş artışı (rivayet)
SC('board', 'Then, reportedly, he asked', [
    P('guttmann_portrait', 'Then, reportedly', 'BÉLA GUTTMANN', w=1000, shift=-.6),
    ST('The club said', 'PAY RISE', 'no', 120),
], board=True)
# 6) Ayrılış + rivayetteki uyarı
SH('full', 'Guttmann walked out', img='guttmann_portrait', imgs=['guttmann_cups'], move='in', focus=[.5, .35], items=[
    K('legend says', 'LEGEND SAYS…', 110, style='fade', slot='top'),
    K('not in a hundred', '“NOT IN *100*\nYEARS”', 160, style='stamp', slot='low'),
])
# 7) 1963: bir sonraki yıl final ve yenilgi
SH('pan', 'The very next year', img='final1963', imgs=['final1963b'], move='left', items=[
    LT('reached the final', 'European Cup final', sub='WEMBLEY · v AC MILAN', until='And lost'),
    K('And lost', 'LOST.', 170, style='stamp', slot='top'),
])
# 8) Again, and again
SH('full', 'Then again', img='eusebio_wembley', move='in', focus=[.45, .3], items=[
    K('Then again', 'AGAIN.', 150, style='slam', slot='top'),
    K('And again', 'AND *AGAIN.*', 150, style='slam', slot='low'),
])
# 9) Sekiz final: tablo + seri + izleyiciye soru
SH('type', 'Eight European finals', items=[
    G('table', 'Eight European finals', rows=[[1963, 'AC Milan', 'EUROPEAN CUP'], [1965, 'Inter', 'EUROPEAN CUP'], [1968, 'Man United', 'EUROPEAN CUP'],
       [1983, 'Anderlecht', 'UEFA CUP'], [1988, 'PSV', 'EUROPEAN CUP'], [1990, 'AC Milan', 'EUROPEAN CUP'], [2013, 'Chelsea', 'EUROPA LEAGUE'], [2014, 'Sevilla', 'EUROPA LEAGUE']],
       title='European finals since 1962'),
    G('streak', 'Eight defeats', n=8, label='8 finals lost', sub='SINCE GUTTMANN LEFT'),
    K('Would you still', 'COINCIDENCE?', 150, style='rise', y=.63),
])
# 10) 1990 Viyana: Eusébio'nun mezar ziyareti (rivayet)
SH('full', 'In 1990, before the final', img='eusebio', imgs=['guttmann_arms'], move='in', focus=[.5, .4], items=[
    K('In 1990', 'VIENNA · *1990*', 130, style='rise', slot='top', sub="EUSÉBIO · REPORTEDLY AT GUTTMANN'S GRAVE"),
])
SH('parallax', 'Benfica lost to AC Milan', img='final1990', move='up', items=[
    LT('Benfica lost', 'AC Milan', sub='EUROPEAN CUP FINAL · VIENNA'),
])
# 11) Climax: sekizinci yenilgi, 2014 (montaj)
SH('full', 'The eighth came', img='final2014', imgs=['final2014b', 'final2014c'], climax=True, move='in', items=[
    K('The eighth came', 'THE *EIGHTH*', 150, style='stamp', slot='top'),
    K('in 2014', '*2014* · SEVILLA', 120, slot='low'),
    K('on penalties', 'ON PENALTIES', 110, style='fade', slot='low'),
])
# 12) Kapanış repliği (slogan + soru kapanış kartında, motor ekler)
SH('type', 'Some debts are never', img='guttmann', about='Guttmann curse debt', items=[
    K('Some debts are', 'SOME DEBTS ARE\nNEVER *PAID*', 130, style='rise'),
])
