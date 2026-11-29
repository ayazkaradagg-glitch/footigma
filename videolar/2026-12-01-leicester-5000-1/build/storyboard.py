# Leicester City 2015-16, 5000-to-1 — FOOTIGMA v1.2 (seri: legendary-moments)
# Kaynaklar ve görsel kaynakları: README.md. Kompozisyon kararlarının gerekçesi: direction.md.
BASLIK = 'Leicester City: 5000-to-1 champions'
LEI, CHE, TOT, GRE, FRO, GOLD = '#1D4FB8', '#034694', '#F2F2F2', '#0D5EAF', '#C8102E', '#C9A66B'
HIGHLIGHT = ['Leicester', 'Ranieri', 'Vardy', 'Mahrez', 'Hazard', 'Greece', 'Faroe', 'Tottenham', 'Chelsea', 'Spurs']

# 1) Kanca (0-4 sn): tam ekran net yüz + oran, hemen ardından vaadin cevabı
SH('full', 'Leicester City were 5000-to-1', img='vardy', move='in', lead=0, focus=[.7, .32], items=[
    K('Leicester City were', '*5000*-TO-1', 180, style='slam', y=.14),
    K('They won the league', 'THEY WON\nTHE *LEAGUE*', 150, style='stamp', slot='low'),
])
# 2) Bir yıl önce: dibe vurmuş kulüp, yatay stadyum görseli -> blur
SH('blur', 'A year earlier, in April', img='stadium', move='left', tr='dip', items=[
    LT('A year earlier', 'April 2015', sub='PREMIER LEAGUE TABLE'),
    K('bottom of the Premier', '*20TH*\nOF 20', 190, style='rise'),
])
# 3) Kurtuluş: sayaç
SH('type', 'They escaped by winning', img='vardyaug', items=[
    N('seven of their last', 0, 7, suffix=' OF 9', sub='LAST NINE GAMES WON', dur=1.0),
])
# 4) Yeni teknik direktör
SH('full', 'Then they hired Claudio', img='ranieri', move='in', items=[
    LT('Claudio Ranieri', 'Claudio Ranieri', sub='LEICESTER MANAGER · JULY 2015'),
])
# 5) Yunanistan dönemi: Faroe Adaları yenilgisi
SH('blur', 'a manager sacked by Greece', img='ranierigr', move='right', items=[
    K('sacked by Greece', 'SACKED', 150, style='stamp', slot='low'),
    G('score', 'after losing to the', home='GRE', away='FRO', score='0-1', minute='NOV 2014', label='EURO 2016 QUALIFIER', colors=[GRE, FRO]),
])
# 6) İkinci merak boşluğu (~19 sn)
SH('type', 'So how did this squad', img='trophy', tr='zoom', items=[K('So how did', 'HOW?', 260, style='slam')])
# 7) Vardy rekoru
SH('full', 'Jamie Vardy scored in 11', img='vardy2', move='in', focus=[.45, .35], peak=True, items=[
    N('11 Premier League games', 0, 11, suffix=' IN A ROW', sub='JAMIE VARDY · PREMIER LEAGUE RECORD', dur=1.2, size=190, slot='low'),
])
# 8) Mahrez
SH('parallax', 'Riyad Mahrez was voted', img='mahrez', move='up', items=[
    LT('Riyad Mahrez', 'Riyad Mahrez', sub='PFA PLAYER OF THE YEAR · 2016'),
])
# 9) İzleyiciye soru (type, ağustos 2015 fotoğrafı bulanık arka plan)
SH('type', 'Would you have bet', img='vardyaug', items=[
    K('Would you have bet', 'WOULD YOU\nBET *£1?*', 180, style='rise'),
])
# 10) 2 Mayıs 2016: Chelsea-Tottenham, Spurs kazanmak zorunda
SH('blur', 'On 2 May 2016', img='hazard', move='in', tr='push', items=[
    LT('On 2 May', '2 May 2016', sub="SQUAD WATCHING AT VARDY'S HOUSE"),
    K('to watch Chelsea against', 'CHELSEA v\n*TOTTENHAM*', 120, style='rise', slot='top', until='Spurs had'),
    G('score', 'They led 2-0', home='CHE', away='TOT', score='0-2', minute='HALF-TIME', colors=[CHE, TOT]),
])
# 11) Hazard eşitliği: zirve
SH('type', 'Then Eden Hazard struck', peak=True, items=[
    G('score', 'Then Eden Hazard', home='CHE', away='TOT', score='2-2', prev='1-2', minute='FULL-TIME', event='GOAL', colors=[CHE, TOT]),
    K('stunning equaliser', 'EDEN\n*HAZARD*', 170, style='slam', slot='low'),
])
# 12) Şampiyonluk: zirve
SH('full', 'Leicester City were champions', img='trophy', move='in', peak=True, items=[
    K('champions of England', 'CHAMPIONS\nOF *ENGLAND*', 150),
])
# 13) Kapanış repliği + soru (slogan kartı motor tarafından eklenir)
SH('type', 'The odds were never', img='ranieri2', items=[
    K('The odds were never', 'THE ODDS WERE\nNEVER *THE STORY*', 130, style='rise'),
    K('Every legend hides', 'EVERY LEGEND\nHIDES A STORY', 110, color=GOLD, style='fade'),
    K('Luck or belief', 'LUCK OR\n*BELIEF?*', 170),
])
