# Liverpool 2005 Istanbul — FOOTIGMA v1.2 (seri: comebacks). Aynı metin ve kelime zamanları, yeni çekim katmanı.
# Kaynaklar ve görsel kaynakları: README.md. Kompozisyon kararlarının gerekçesi: direction.md.
BASLIK = 'Istanbul 2005: Liverpool 3-0 down at half-time'
MIL, LIV, GOLD = '#FB090B', '#C8102E', '#C9A66B'
HIGHLIGHT = ['Dudek', 'Shevchenko', 'Pirlo', 'Grobbelaar', 'Carragher']

# 1) Kanca: tam ekran net yüz + büyük başlık; skor tabelası devre arasını gösterir
SH('full', 'Liverpool were 3-0 down', img='gerrard', move='in', lead=0, items=[
    K('Liverpool were', 'LIVERPOOL\n*3-0* DOWN', 170),
    G('score', 'at half-time', home='MIL', away='LIV', score='3-0', minute='HALF-TIME', colors=[MIL, LIV]),
])
# 2) Mekân: yatay stadyum görseli -> bulanık arka plan, oran korunur
SH('blur', 'Istanbul, May 2005.', img='ataturk', move='left', items=[
    LT('Istanbul, May', 'Atatürk Olympic Stadium', sub='ISTANBUL · 25 MAY 2005'),
    K('The Champions League final', 'CHAMPIONS LEAGUE\nFINAL', 130),
])
# 3) Milan'ın üç golü: iki golcü karşı karşıya
SH('split', 'Paolo Maldini scored', img='maldini', img2='crespo', colors=[MIL, '#111111'],
   labels=["Maldini · 1'", "Crespo · 39' 44'"])
# 4) Dip noktası: sade tipografi
SH('type', 'It was over.', tr='cut', items=[
    K('It was over', 'IT WAS OVER.', 170, style='fade'),
    K('Until it', 'UNTIL IT\nWASN’T', 150, color=GOLD),
])
# 5-7) Altı dakikada üç gol: her gol kendi çekimi, skor rakamı döner, zirve flaşı ve kalabalık sesi
SH('full', 'Steven Gerrard headed', img='gerrard2', move='in', peak=True, items=[
    LT('Steven Gerrard', 'Steven Gerrard', sub="HEADER · 54'"),
    G('score', 'headed one back', home='MIL', away='LIV', score='3-1', prev='3-0', minute="54'", event='GOAL', colors=[MIL, LIV]),
])
SH('blur', 'Two minutes later', img='smicer', move='right', peak=True, items=[
    LT('Vladimír Šmicer', 'Vladimír Šmicer', sub="LOW SHOT · 56'"),
    G('score', 'Vladimír Šmicer', home='MIL', away='LIV', score='3-2', prev='3-1', minute="56'", event='GOAL', colors=[MIL, LIV]),
])
SH('full', 'Then Xabi', img='alonso', move='in', peak=True, items=[
    LT('Then Xabi', 'Xabi Alonso', sub='PENALTY SAVED · REBOUND'),
    G('score', 'smashed in the rebound', home='MIL', away='LIV', score='3-3', prev='3-2', minute="60'", event='GOAL', colors=[MIL, LIV]),
])
SH('type', 'Three goals in six minutes', items=[
    N('Three goals', 0, 6, suffix=' MIN', sub='THREE GOALS', dur=1.3),
    K('3-3', '*3-3*', 230, style='stamp'),
])
# 8) İkinci perde
SH('type', 'But the real miracle', bg=['#050505', '#2A0B0D'], items=[K('But the real miracle', 'THE REAL\nMIRACLE?', 170, style='rise')])
SH('split', 'In extra time, Jerzy Dudek', img='dudek', img2='shevchenko', colors=[LIV, MIL],
   labels=['Jerzy Dudek', 'Andriy Shevchenko'], move='in', items=[K('twice, from point-blank', 'DOUBLE SAVE', 130, slot='top', style='stamp')])
# 9) Penaltılar: izleyiciye soru
SH('type', 'Then came penalties.', tr='zoom', items=[
    K('Then came penalties', 'PENALTIES', 190),
    K('Would you have stepped', 'WOULD YOU\n*STEP UP?*', 150, style='rise'),
])
SH('parallax', 'Jamie Carragher told', img='carragher', move='left', items=[LT('Jamie Carragher', 'Jamie Carragher', sub='TO DUDEK: "LIKE GROBBELAAR"')])
SH('full', 'Bruce Grobbelaar', img='grobbelaar', move='right', lead=.15, items=[
    LT('Bruce Grobbelaar', 'Bruce Grobbelaar', sub='ROME · 1984 FINAL'),
    K('wobbled on his line', 'WOBBLY\nLEGS', 160),
])
SH('blur', 'Dudek saved from Andrea', img='pirlo', move='in', items=[LT('Andrea Pirlo', 'Andrea Pirlo', sub='PENALTY · SAVED'), K('Andrea Pirlo', 'SAVED', 150, style='stamp')])
SH('full', 'Then from Shevchenko', img='shevchenko', move='out', lead=.15, items=[LT('Then from Shevchenko', 'Andriy Shevchenko', sub='PENALTY · SAVED'), K('Shevchenko', 'SAVED', 150, style='stamp')])
# 10) Zirve: kupa
SH('full', 'Liverpool were champions', img='trophy', move='in', peak=True, items=[
    LT('Liverpool were champions', 'Istanbul · 25 May 2005', sub='3-3 · LIVERPOOL WIN 3-2 ON PENS'),
    K('champions of Europe', 'CHAMPIONS\nOF EUROPE', 150),
])
# 11) Kapanış repliği + soru (slogan kartı motor tarafından eklenir)
SH('type', 'Half-time is not full-time.', items=[K('Half-time is not', 'HALF-TIME IS NOT\n*FULL-TIME*', 150, style='rise')])
SH('type', 'Every legend hides', items=[
    K('Every legend hides', 'EVERY LEGEND\nHIDES A STORY', 110, color=GOLD, style='fade'),
    K('Luck or genius', 'LUCK OR\n*GENIUS?*', 170),
])
