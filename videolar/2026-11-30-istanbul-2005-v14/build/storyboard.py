# Istanbul 2005: Liverpool 3-0 geriden — FOOTIGMA v1.4 (seri: comebacks). Sıfırdan yazıldı (eski istanbul klasörleri kullanılmadı).
# Kaynaklar ve görsel kaynakları: README.md. Kompozisyon gerekçeleri: direction.md.
BASLIK = 'Istanbul 2005: Liverpool were 3-0 down at half-time'
MIL, LIV = '#FB090B', '#C8102E'
HIGHLIGHT = ['Liverpool', 'Maldini', 'Crespo', 'Milan', 'Gerrard', 'Šmicer', 'Alonso', 'Shevchenko', 'Dudek', 'Pirlo', 'Serginho']
RUMOURS = ['celebrating', 'celebrated', 'celebration', 'heard', 'singing']
IMGINFO = {
    'gerrard_crouch': 'Steven Gerrard, Liverpool captain, Champions League final v AC Milan, Atatürk Olympic Stadium, Istanbul, 25 May 2005 (Liverpool 3-0 down)',
    'ataturk': 'Atatürk Olympic Stadium, Istanbul, Champions League final night, 25 May 2005',
    'maldini': 'Paolo Maldini, AC Milan captain, celebrates scoring in the first minute, Champions League final v Liverpool, Istanbul, 25 May 2005',
    'crespo': 'Hernán Crespo, AC Milan, celebrates one of his two goals, Champions League final v Liverpool, Istanbul, 25 May 2005',
    'scoreboard_30': 'Stadium scoreboard Milan 3-0 Liverpool at half-time, Maldini and Crespo, Champions League final, Istanbul, 25 May 2005',
    'milan_xi': 'AC Milan players line up before the Champions League final v Liverpool, Istanbul, 25 May 2005',
    'fans_banner': "Liverpool fans and banner in the stands singing You'll Never Walk Alone, Champions League final, Istanbul, 25 May 2005",
    'gerrard_dejected': 'Steven Gerrard and Liverpool players dejected, 3-0 down, Champions League final v Milan, Istanbul, 25 May 2005 (would you still have believed)',
    'gerrard_header': 'Steven Gerrard heads in Liverpool goal, 54 minutes, 3-1, Champions League final v Milan, Istanbul, 25 May 2005',
    'smicer': 'Vladimír Šmicer, Liverpool, celebrates his long-range goal, 56 minutes, 3-2, Champions League final v Milan, Istanbul, 25 May 2005',
    'alonso': 'Xabi Alonso, Liverpool, scores the rebound of his own saved penalty v Milan, 3-3, Champions League final, Istanbul, 25 May 2005',
    'smicer_strike': 'Vladimír Šmicer, Liverpool, strikes from distance for his goal, 56 minutes, Champions League final v Milan, Istanbul, 25 May 2005',
    'shevchenko_header': 'Andriy Shevchenko, AC Milan, point-blank chance saved by Jerzy Dudek, extra time, winner denied, Champions League final, Istanbul, 25 May 2005',
    'dudek_double': 'Jerzy Dudek, Liverpool goalkeeper, double save from Andriy Shevchenko rebound, extra time, saved twice, Champions League final, Istanbul, 25 May 2005',
    'pirlo_pen': 'Andrea Pirlo, AC Milan, penalty saved by Jerzy Dudek, penalties shootout, Champions League final, Istanbul, 25 May 2005',
    'dudek_dive': 'Jerzy Dudek saves the decisive Andriy Shevchenko penalty, shootout seen from behind the goal, Champions League final, Istanbul, 25 May 2005',
    'alonso_goal': 'Luis García and Liverpool celebrate Xabi Alonso equaliser as Dida lies beaten, 3-3, Champions League final v Milan, Istanbul, 25 May 2005',
    'shevchenko_pen': 'Andriy Shevchenko, AC Milan, decisive penalty saved by Jerzy Dudek, shootout, Champions League final, Istanbul, 25 May 2005',
    'gerrard_lift': 'Steven Gerrard, Liverpool captain, lifts the European Cup trophy, champions of Europe, Champions League final, Istanbul, 25 May 2005',
    'team_confetti': 'Liverpool players celebrate with the trophy in confetti, champions of Europe, Istanbul, 25 May 2005',
    'dudek_cup': 'Jerzy Dudek, Liverpool goalkeeper, with the trophy, champions of Europe, Istanbul, 25 May 2005',
    'gerrard_smile': 'Steven Gerrard with the European Cup after the comeback from 3-0 down at half-time, Istanbul, 25 May 2005',
}

# 1) Kanca (0-3,4 sn): tam ekran net yüz + büyük başlık + devre skoru
SH('full', 'Liverpool were', img='gerrard_crouch', move='in', lead=0, focus=[.55, .2], items=[
    K('Liverpool were', 'LIVERPOOL\n*3-0* DOWN', 160, style='slam', y=.57),
    G('score', 'at half-time', home='MIL', away='LIV', score='3-0', minute='HALF-TIME', label='CHAMPIONS LEAGUE FINAL', colors=[MIL, LIV]),
])
# 2) Yer ve yıl (vaadin bağlamı) — gece stadyumu, belgesel taraması
SH('pan', 'Champions League final', img='ataturk', move='right', items=[
    LT('Champions League final', 'Atatürk Olympic Stadium', sub='ISTANBUL · 2005'),
])
# 3) Maldini, ilk dakika
SH('parallax', 'Paolo Maldini scored', img='maldini', move='up', items=[
    LT('Paolo Maldini', 'Paolo Maldini', sub='AC MILAN · CAPTAIN'),
    K('in the first minute', 'MINUTE *1*', 130, style='stamp', slot='top'),
])
# 4) Crespo iki gol
SH('full', 'Hernán Crespo added', img='crespo', move='in', items=[
    K('added two more', 'CRESPO *×2*', 140, style='slam', slot='top'),
])
# 5) Rivayet: devre arasında kutlama (Milan reddediyor)
SH('pan', 'So the story goes', img='scoreboard_30', imgs=['milan_xi'], move='left', items=[
    K('So the story goes', 'ALREADY\n*CELEBRATING?*', 140, style='rise', slot='top'),
    K('Milan deny it', 'MILAN: *DENIED*', 110, style='stamp', slot='low'),
])
# 6) Rivayet: soyunma odasından duyulan şarkı
SH('parallax', 'In the dressing room', img='fans_banner', move='up', grade={'brightness': 1.08}, items=[
    K('reportedly heard', '“YOU’LL NEVER\n*WALK ALONE*”', 120, style='fade', slot='top', sub='REPORTEDLY HEARD AT HALF-TIME'),
])
# 7) ~23 sn: izleyiciyi içine çeken soru
SH('type', 'Would you still', img='gerrard_dejected', items=[
    K('Would you still', 'WOULD YOU\nSTILL *BELIEVE?*', 130, style='rise'),
])
# 8) ANAHTAR AN 1: Gerrard'ın kafa golü
SH('pan', '54 minutes', img='gerrard_header', move='right', key=True, peak=True, items=[
    LT('Steven Gerrard', 'Steven Gerrard', sub='LIVERPOOL · CAPTAIN'),
    G('score', 'heads one in', home='MIL', away='LIV', score='3-1', prev='3-0', minute="54'", event='GOAL', colors=[MIL, LIV]),
])
# 9) Šmicer
SH('parallax', '56 minutes', img='smicer_strike', imgs=['smicer'], move='in', peak=True, items=[
    LT('Vladimír Šmicer', 'Vladimír Šmicer', sub='LIVERPOOL'),
    G('score', '3-2', home='MIL', away='LIV', score='3-2', prev='3-1', minute="56'", event='GOAL', colors=[MIL, LIV]),
])
# 10) Alonso, kurtarılan penaltının dönüşü → 3-3, altı dakika
SH('pan', 'Then Xabi Alonso', img='alonso', imgs=['alonso_goal'], move='left', peak=True, items=[
    LT('Xabi Alonso', 'Xabi Alonso', sub='LIVERPOOL', until='3-3'),
    G('score', '3-3', home='MIL', away='LIV', score='3-3', prev='3-2', event='GOAL', colors=[MIL, LIV]),
    K('Six minutes', '*3* GOALS · *6* MINUTES', 100, style='stamp', slot='top'),
])
# 11) Uzatma: Shevchenko'nun burnunun dibindeki fırsatı
SH('parallax', 'Late in extra time', img='shevchenko_header', move='in', items=[
    LT('Andriy Shevchenko', 'Andriy Shevchenko', sub='AC MILAN'),
    K('had the winner', 'POINT-BLANK', 140, style='slam', slot='top'),
])
# 12) ANAHTAR AN 2: Dudek'in çift kurtarışı
SH('pan', 'Jerzy Dudek saved', img='dudek_double', move='right', key=True, items=[
    K('saved twice', '*2* SAVES', 150, style='stamp', slot='top', sub='JERZY DUDEK'),
])
# 13) ANAHTAR AN 3: penaltılar — mobil tablo, sembollü, satırlar söylendiği an
SH('type', 'Penalties', img='pirlo_pen', imgs=['shevchenko_pen', 'dudek_dive'], key=True, items=[
    G('table', 'Penalties', rows=[['Serginho', 'MILAN', 'OVER', 'x'], ['Pirlo', 'MILAN', 'SAVED', 'x'], ['Shevchenko', 'MILAN', 'SAVED', 'x']],
      title='Milan · shootout misses', hl=2),
])
# 14) CLIMAX: kupa — montaj
SH('full', 'Liverpool were champions', img='gerrard_lift', imgs=['team_confetti', 'dudek_cup'], climax=True, move='in', items=[
    K('champions of Europe', 'CHAMPIONS\nOF *EUROPE*', 150, style='slam', slot='top'),
])
# 15) Kapanış repliği (slogan + soru kapanış kartında, motor ekler)
SH('type', 'Never call it', img='gerrard_smile', items=[
    K('Never call it', 'NEVER CALL\nIT *OVER*', 140, style='rise'),
])
