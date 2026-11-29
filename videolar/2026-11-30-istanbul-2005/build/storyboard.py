# Liverpool 2005 Istanbul (FOOTIGMA, dikey). Kaynaklar README'de.
BASLIK = 'Istanbul 2005: Liverpool 3-0 down at half-time'
TL_YEARS, TL_EVERY, TL_START = [1980, 2010], 5, 2005.4
G = '#C9A66B'
SC('board', 'Liverpool were 3-0 down', [
    P('gerrard', 'Liverpool were', 'STEVEN GERRARD · LIVERPOOL', w=1000, crop=[.2, 0, .7, .62], shift=-1.2),
    TI('Liverpool were', 'LIVERPOOL\n3-0 DOWN', 160, x=0, j=1, shift=-1.2, font='cond'),
    SB('at half-time', 'MIL', 'LIV', '3 : 0', 'HALF-TIME'),
], lead=.0, year=2005.4)
SC('board', 'Istanbul, May 2005.', [
    P('ataturk', 'Istanbul, May', 'ATATÜRK OLYMPIC STADIUM', w=900),
    TG('The Champions League final', 'UCL FINAL', '2005', 'ISTANBUL'),
], year=2005.4)
SC('board', 'Paolo Maldini scored', [
    P('maldini', 'Paolo Maldini', 'PAOLO MALDINI · MILAN', w=820),
    P('crespo', 'Hernán Crespo', 'HERNÁN CRESPO', w=820),
    TH('maldini', 'crespo'),
    BD('two more before', 'TWO MORE BEFORE THE BREAK', size=52),
], year=2005.4)
SC('dark', 'It was over.', [
    TI('It was over', 'IT WAS OVER.', 150, font='cond'),
    TI('Until it', 'UNTIL IT\nWASN’T', 140, color=G, font='cond'),
], boom=True)
SC('board', 'Steven Gerrard headed', [
    P('gerrard2', 'Steven Gerrard', 'STEVEN GERRARD', w=900),
    SB('headed one back', 'MIL', 'LIV', '3 : 1', "54'"),
    P('smicer', 'Vladimír Šmicer', 'VLADIMÍR ŠMICER', w=760),
    SB('Šmicer', 'MIL', 'LIV', '3 : 2', "56'"),
], year=2005.4)
SC('board', 'Then Xabi', [
    P('alonso', 'Xabi', 'XABI ALONSO', w=900),
    BD('penalty was saved', 'PENALTY SAVED…', size=66),
    SB('smashed in the rebound', 'MIL', 'LIV', '3 : 3', "60'"),
], year=2005.4, boom=True)
SC('dark', 'Three goals in six minutes.', [
    CT('Three goals', 0, 6, 'v => Math.round(v) + " MIN"', 240, dur=1.4, sub='THREE GOALS'),
    TI('3-3', '3-3', 240, color=G, font='cond'),
], boom=True)
SC('dark', 'But the real miracle', [
    TI('But the real miracle', 'THE REAL\nMIRACLE?', 150, font='cond'),
])
SC('board', 'In extra time, Jerzy Dudek', [
    P('dudek', 'Jerzy Dudek', 'JERZY DUDEK · LIVERPOOL', w=900, crop=[0, 0, .75, 1]),
    P('shevchenko', 'Andriy Shevchenko', 'ANDRIY SHEVCHENKO · MILAN', w=760),
    TH('dudek', 'shevchenko'),
    BD('twice, from point-blank', 'DOUBLE SAVE · EXTRA TIME', size=54),
], year=2005.4)
SC('dark', 'Then came penalties.', [
    TI('Then came penalties', 'PENALTIES', 170, font='cond'),
    TI('Would you have stepped', 'WOULD YOU\nSTEP UP?', 150, color=G, font='cond'),
], boom=True)
SC('board', 'Jamie Carragher told', [
    P('carragher', 'Jamie Carragher', 'JAMIE CARRAGHER', w=820),
    P('grobbelaar', 'Bruce Grobbelaar', 'BRUCE GROBBELAAR · 1984', w=820),
    TH('carragher', 'grobbelaar'),
    TI('wobbled on his line', 'WOBBLY\nLEGS', 140, font='cond'),
], year=1984)
SC('board', 'Dudek saved from Andrea', [
    P('pirlo', 'Dudek saved', 'ANDREA PIRLO · MILAN', w=820),
    ST('Andrea Pirlo', 'PIRLO', 'Pirlo', 130),
    ST('Then from Shevchenko', 'SHEVCHENKO', 'Shevchenko', 120),
], year=2005.4)
SC('board', 'Liverpool were champions', [
    P('trophy', 'Liverpool were champions', 'ISTANBUL · 25 MAY 2005', w=960),
    BD('champions of Europe', '3-3 · LIVERPOOL WIN 3-2 ON PENS', size=46),
], year=2005.4, boom=True)
SC('dark', 'Half-time is not full-time.', [
    TI('Half-time is not', 'HALF-TIME IS\nNOT FULL-TIME', 130, font='cond'),
])
SC('dark', 'Every legend hides', [
    TI('Every legend hides', 'EVERY LEGEND\nHIDES A STORY', 120, color=G),
    TI('Luck or genius', 'LUCK OR\nGENIUS?', 160, font='cond'),
    BD('Comment below', 'COMMENT BELOW', size=70),
])
