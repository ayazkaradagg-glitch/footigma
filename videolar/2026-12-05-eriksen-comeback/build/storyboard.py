# Christian Eriksen – The Miracle Comeback — FOOTIGMA v1.4 deneme (seri: untold-stories; 3 duygu aşaması)
# Kaynaklar ve görsel kaynakları: README.md. Kompozisyon gerekçeleri: direction.md.
# Saygı: Eriksen'in yerde/sedyede/müdahale altında olduğu hiçbir kare yok; aile kareleri yok. Sağlık krizi bölümünde flaş, sarsıntı, glitch, parçacık yok (fx='none', calm=True).
# Tıbbi: "cardiac arrest" (kalp krizi değil). EKG ve ICD grafikleri temsilîdir ("ILLUSTRATION"); süre iddiası yok; tek alıntı: takım doktoru Morten Boesen, "He was gone."
BASLIK = 'Christian Eriksen: the miracle comeback'
GOLD, DK_R, DK_W = '#C9A66B', '#C8102E', '#F5F5F5'
HIGHLIGHT = ['Eriksen', 'Kjær', 'Denmark', 'Finland', 'Inter', 'Brentford', 'Netherlands', 'Amsterdam', 'Manchester', 'United', 'Ajax', 'Tottenham', 'ICD']
RUMOURS = []
IMGINFO = {
    'hook': 'Christian Eriksen in the Denmark Euro 2020 home shirt (hummel, RESPECT armband patch), Parken, Copenhagen, June 2021; his heart stopped in front of millions',
    'goal_preview': 'Christian Eriksen (Denmark 10, white shirt) shooting against the Netherlands, Johan Cruyff Arena, Amsterdam, 26 March 2022; less than a year later he was scoring for his country again',
    'ajax': 'Christian Eriksen celebrating for Ajax (Aegon shirt) in the Champions League v Manchester City, Amsterdam, October 2012; the playmaker of Ajax, Tottenham and Inter',
    'parken': 'Parken Stadium, Copenhagen, dressed for UEFA Euro 2020, June 2021; Denmark faced Finland at Euro 2020 on 12 June 2021',
    'dk_fin': 'Christian Eriksen (Denmark 10, red Euro 2020 shirt) on the ball against Finland (blue), Euro 2020 group match, Parken, Copenhagen, 12 June 2021',
    'parken_empty': 'Parken Stadium interior, Copenhagen, Euro 2020, June 2021; the 43rd minute when Eriksen collapsed (cardiac arrest)',
    'kjaer': 'Simon Kjær, Denmark captain, official UEFA Euro 2020 portrait in the Denmark shirt with captain armband, June 2021; captain Simon Kjær reached him first',
    'fans_fin': 'Finland supporters holding a Denmark flag in the stands at Parken, Copenhagen, 12 June 2021, during the stoppage after Eriksen collapsed; the team doctor said he was gone, one shock brought him back',
    'fans_bel': 'Belgium fans with a BELGIUM LOVES YOU CHRISTIAN banner at Parken, Copenhagen, Denmark v Belgium, 17 June 2021; would he ever play again',
    'inter_2020': 'Christian Eriksen in the Inter shirt (Pirelli), Serie A, Milan, October 2020; Italian rules barred him from playing with an ICD',
    'inter_title': 'Christian Eriksen with the Serie A trophy and winners medal, Inter, San Siro, Milan, May 2021; Inter ended his contract by mutual consent in December 2021',
    'brent_sign': 'Christian Eriksen holding the Brentford ERIKSEN 21 shirt at his signing presentation, Brentford Community Stadium, London, January 2022; Brentford signed him',
    'brent_debut': 'Christian Eriksen (Brentford 21) coming on as a substitute against Newcastle United, Brentford Community Stadium, London, 26 February 2022; a month later he played again',
    'ned_goal': 'Christian Eriksen (Denmark 10, white shirt) with Joakim Mæhle after scoring against the Netherlands, Johan Cruyff Arena, Amsterdam, 26 March 2022',
    'ned_fist': 'Christian Eriksen (Denmark 10) celebrating his goal against the Netherlands, Amsterdam, 26 March 2022; Denmark played the Netherlands, he scored',
    'ned_celeb': 'Christian Eriksen (Denmark 10, white shirt) on the pitch at the Johan Cruyff Arena during Netherlands v Denmark, Amsterdam, 26 March 2022; he came on at half-time',
    'ned_team': 'Christian Eriksen celebrating with a Denmark team-mate, Netherlands v Denmark, Amsterdam, 26 March 2022; two minutes later he scored',
    'mufc': 'Christian Eriksen in the Manchester United 2022-23 home shirt at his signing, Carrington, Manchester, July 2022; that summer Manchester United signed him',
    'spurs': 'Christian Eriksen celebrating for Tottenham Hotspur (AIA shirt), West Ham v Tottenham, London Stadium, 23 September 2017; the playmaker of Tottenham',
    'parken_back': 'Denmark and Serbia players walk out at Parken under a VELKOMMEN TILBAGE CHRISTIAN (welcome back Christian) banner, Copenhagen, 29 March 2022; the chance to play again',
}
# Aşama renkleri
G_DARK = {'brightness': .86, 'contrast': 1.12, 'saturate': .62, 'sepia': 0, 'tint': 'rgba(10,6,8,.22)'}        # 1: kontrollü gerilim
G_SOFT = {'brightness': .98, 'contrast': 1.02, 'saturate': .78, 'sepia': .08, 'tint': 'rgba(201,166,107,.08)'}  # 2: yumuşak, umut
G_BRIGHT = {'brightness': 1.1, 'contrast': 1.1, 'saturate': 1.18, 'sepia': 0, 'tint': 'rgba(200,16,46,.06)'}    # 3: canlı kırmızı-beyaz

# ── AŞAMA 1: THE DAY FOOTBALL STOOD STILL ──
# 1) Kanca: Danimarka formalı net portre + büyük tipografi (ilk kare), sonra vaadin cevabı: Hollanda maçındaki şut
SH('full', "Christian Eriksen's heart", img='hook', imgs=['goal_preview'], lead=0, move='in', kb=.035, focus=[.5, .38], grade=G_DARK, fx='none', items=[
    K('Christian', 'THE DAY FOOTBALL\n*STOOD STILL*', 132, style='rise', slot='top', until='Less', shift=-.3),
    K('scoring', 'BACK FOR\n*DENMARK*', 140, style='rise', slot='top'),
])
# 2) Kariyer: tek fotoğraf (Ajax) + kulüpler söylendiği an gelen semboller (aynı kişinin art arda fotoğrafları yerine)
SH('pan', 'He was the playmaker', img='ajax', move='right', focus=[.5, .4], grade=G_DARK, fx='none', items=[
    G('icons', 'playmaker', items=[['ball', 'AJAX'], ['ball', 'TOTTENHAM'], ['ball', 'INTER']], y=.42),
])
# 3) 12 Haziran 2021: Parken → Danimarka–Finlandiya
SH('parallax', 'On 12 June 2021', img='parken', imgs=['dk_fin'], move='in', kb=.03, focus=[.6, .55], grade=G_DARK, fx='none', tr='fade', colors=[DK_R, DK_W], items=[
    K('12 June', '12 JUNE\n*2021*', 150, style='rise', slot='top', until='Denmark faced'),
    LT('Denmark faced', 'EURO 2020', sub='DENMARK v FINLAND · COPENHAGEN'),
])
# 4) 43. dakika: maç saati → temsilî EKG düzleşir. Flaş/sarsıntı yok, yavaş kamera, karartma geçişi
SH('pan', 'In the 43rd minute', img='parken_empty', move='left', kb=.015, focus=[.5, .5], grade={'brightness': .62, 'contrast': 1.1, 'saturate': .4, 'sepia': 0, 'tint': 'rgba(8,4,6,.35)'}, fx='none', calm=True, tr={'type': 'dip', 'dur': .6}, items=[
    G('clock', '43rd', frm=0, to=43, seconds=False, label='MINUTE', dur=1.0, y=.3, until='cardiac'),
    G('ekg', '43rd', mode='stop', cues=[['collapsed']], y=.6),
    K('cardiac', 'CARDIAC\n*ARREST*', 130, style='fade', y=.3),
])
# 5) Kjær ilk ulaşan: yalnız portre + isim bandı (müdahale karesi yok)
SH('full', 'Captain Simon Kjær', img='kjaer', move='in', kb=.025, focus=[.5, .3], grade=G_DARK, fx='none', calm=True, tr='fade', items=[
    LT('Simon', 'SIMON KJÆR', sub='DENMARK CAPTAIN'),
])
# 6) ANAHTAR AN 1 (sade, flaşsız): CPR + defibrilatör sembolleri → takım arkadaşlarının koruma çemberi (şematik; merkezde kimse çizilmez)
RING = [[.5 + .2 * __import__('math').cos(a * 0.6283), .5 + .19 * __import__('math').sin(a * 0.6283), 0] for a in range(10)]
SH('type', 'Medics gave CPR', key=True, calm=True, bg=['#07090A', '#1A0B0D'], fx='none', tr='fade', items=[
    G('icons', 'CPR', items=[['medical', 'CPR'], ['pulse', 'DEFIBRILLATOR']], until='His'),
    G('tactic', 'teammates', players=RING, colors=[DK_R, DK_W], title='A WALL AROUND HIM'),
])
# 7) Takım doktorunun sözü (birebir, atıflı) → tek şok: EKG yeniden atar
SH('parallax', 'The team doctor', img='fans_fin', move='in', kb=.02, focus=[.55, .45], grade={'brightness': .72, 'contrast': 1.08, 'saturate': .55, 'sepia': 0, 'tint': 'rgba(8,4,6,.3)'}, fx='none', calm=True, tr='fade', items=[
    K('He was', '“HE WAS\n*GONE*.”', 150, style='fade', slot='top', sub='DR MORTEN BOESEN · DENMARK TEAM DOCTOR', until='One'),
    G('ekg', 'One shock', mode='restart', cues=[['brought']], title='ONE SHOCK', y=.6, amp=180),
])
# 8) İzleyiciyi içine çeken soru (~35 sn)
SH('pan', 'Would you ever', img='fans_bel', move='out', focus=[.5, .4], grade=G_SOFT, fx='none', tr='fade', items=[
    K('Would', 'WOULD YOU\nPLAY *AGAIN*?', 140, style='rise', slot='top'),
])

# ── AŞAMA 2: THE FIGHT TO RETURN ──
# 9) ICD: göğüs silueti + küçük cihaz şeması (ILLUSTRATION), yalnız doğrulanmış işlev
SH('type', 'Days later', bg=['#0B0F0D', '#22180C'], fx='none', tr={'type': 'dip', 'dur': .6}, items=[
    G('icd', 'ICD', title='ICD', lines=['IMPLANTED DEFIBRILLATOR', 'CAN SHOCK THE HEART BACK INTO RHYTHM'], cues=[['shock']]),
])
# 10) Italya kuralı + Inter feshi; kronolojik çizelge (Haziran ICD → Aralık Inter → Ocak Brentford)
SH('pan', 'But Italian rules', img='inter_2020', imgs=['inter_title'], move='right', focus=[.4, .4], grade={'brightness': .8, 'contrast': 1.04, 'saturate': .78, 'sepia': .08, 'tint': 'rgba(10,8,6,.25)'}, tr='fade', items=[
    K('Italian', 'BARRED IN\n*SERIE A*', 130, style='rise', slot='top', until='In December'),
    G('career', 'December', nodes=[['JUNE', 'ICD FITTED'], ['DECEMBER', 'INTER EXIT'], ['JANUARY', 'BRENTFORD']], focus=1, y=.56),
])
# 11) ANAHTAR AN 2: Brentford imzası → Newcastle maçında oyuna giriş
SH('parallax', 'In January 2022', img='brent_sign', imgs=['brent_debut'], key=True, move='in', kb=.04, focus=[.5, .4], grade=G_SOFT, tr='fade', items=[
    G('transfer', 'Brentford', frm='Inter', to='Brentford', colors=['#0068A8', '#E30613'], year=2022, until='A month'),
    LT('played', 'PREMIER LEAGUE', sub='BRENTFORD v NEWCASTLE'),
])

# ── AŞAMA 3: THE MIRACLE COMEBACK ──
# 12) CLIMAX: Hollanda karşısında gol — 4 gerçek fotoğraf, kırmızı-beyaz, büyük tipografi
SH('full', 'On 26 March 2022', img='ned_celeb', imgs=['ned_fist', 'ned_goal', 'ned_team'], climax=True, peak=True, move='in', kb=.06, focus=[.55, .5], grade=G_BRIGHT,
   colors=[DK_R, DK_W], fx='confetti', tr={'type': 'zoom', 'dur': .4}, items=[
    K('26 March', '26 MARCH\n*2022*', 150, style='slam', slot='top', until='He came'),
    LT('Netherlands', 'AMSTERDAM', sub='NETHERLANDS v DENMARK', until='Two'),
    N('Two minutes', 0, 2, suffix=' MIN', sub='AFTER COMING ON', size=200, slot='top', until='scored'),
    K('scored', '*BACK*', 300, style='slam', y=.6),
])
# 13) Manchester United (kısa)
SH('pan', 'That summer', img='mufc', move='left', focus=[.5, .4], grade=G_BRIGHT, tr='fade', items=[
    G('transfer', 'Manchester', frm='Brentford', to='Man United', colors=['#E30613', '#DA291C'], y=.5),
])
# 14) Final repliği: "Velkommen tilbage Christian" pankartı altında Parken
SH('parallax', 'His greatest victory', img='parken_back', move='in', kb=.03, focus=[.5, .3], grade=G_BRIGHT, tr='fade', items=[
    K('trophy', 'NOT A\n*TROPHY*', 140, style='rise', slot='low', until='It was'),
    K('chance', 'THE CHANCE\nTO *PLAY*', 140, style='rise', slot='low'),
])
