# Christian Eriksen – The Miracle Comeback — FOOTIGMA v1.4 deneme (seri: untold-stories; 3 duygu aşaması)
# Kaynaklar ve görsel kaynakları: README.md. Kompozisyon gerekçeleri: direction.md.
# Saygı: Eriksen'in yerde/sedyede/müdahale altında olduğu hiçbir kare yok; aile kareleri yok. Sağlık krizi bölümünde flaş, sarsıntı, glitch, parçacık yok (fx='none', calm=True).
# Tıbbi: "cardiac arrest" (kalp krizi değil). CPR, EKG ve ICD grafikleri temsilîdir ("MEDICAL ILLUSTRATION" rozeti); süre iddiası yok; tek alıntı: takım doktoru Morten Boesen, "He was gone."
BASLIK = 'Christian Eriksen: the miracle comeback'
GOLD, DK_R, DK_W = '#C9A66B', '#C8102E', '#F5F5F5'
HIGHLIGHT = ['Eriksen', 'Kjær', 'Denmark', 'Finland', 'Inter', 'Brentford', 'Netherlands', 'Amsterdam', 'Manchester', 'United', 'Ajax', 'Tottenham', 'ICD']
RUMOURS = []
IMGINFO = {
    'hook': 'Christian Eriksen (Denmark 10, red Euro 2020 shirt printed Denmark v Finland) on the ball against Finland before his collapse, Parken, Copenhagen, 12 June 2021; his heart stopped in front of millions',
    'hook2': 'Christian Eriksen (Denmark 10, white away shirt) during Netherlands v Denmark, Johan Cruyff Arena, Amsterdam, 26 March 2022; less than a year later he was scoring for his country again',
    'ajax': 'Christian Eriksen celebrating for Ajax (Aegon shirt) in the Champions League v Manchester City, Amsterdam, October 2012; the playmaker of Ajax',
    'spurs': 'Christian Eriksen celebrating for Tottenham Hotspur (AIA shirt), West Ham v Tottenham, London Stadium, 23 September 2017; the playmaker of Tottenham',
    'inter3': 'Christian Eriksen in the Inter 2020-21 home shirt (Pirelli), Serie A, Milan, 2021; the playmaker of Inter',
    'parken': 'Parken Stadium, Copenhagen, dressed for UEFA Euro 2020, June 2021; Denmark faced Finland at Euro 2020 on 12 June 2021',
    'dk_fin': 'Christian Eriksen (Denmark 10, red Euro 2020 shirt) on the ball against Finland (blue), Euro 2020 group match, Parken, Copenhagen, 12 June 2021',
    'parken_empty': 'Parken Stadium interior, Copenhagen, Euro 2020, June 2021; the 43rd minute when Eriksen collapsed (cardiac arrest)',
    'kjaer': 'Simon Kjær, Denmark captain, official UEFA Euro 2020 portrait in the Denmark shirt with captain armband, June 2021; captain Simon Kjær reached him first',
    'circle': 'Denmark players (Mæhle 5, Kjær 4, Delaney 8, Christensen 6, Wind 19) with their backs to the camera forming a wall, Parken, Copenhagen, 12 June 2021; his teammates formed a wall around him',
    'fans_fin': 'Finland supporters holding a Denmark flag in the stands at Parken, Copenhagen, 12 June 2021, during the stoppage after Eriksen collapsed; the team doctor said he was gone, one shock brought him back',
    'fans_bel': 'Belgium fans with a BELGIUM LOVES YOU CHRISTIAN banner at Parken, Copenhagen, Denmark v Belgium, 17 June 2021; would he ever play again',
    'inter_2020': 'Christian Eriksen in the Inter shirt (Pirelli), Serie A, Milan, October 2020; Italian rules barred him from playing with an ICD',
    'inter_title': 'Christian Eriksen with the Serie A trophy and winners medal, Inter, San Siro, Milan, May 2021; Inter ended his contract by mutual consent in December 2021',
    'brent_sign': 'Christian Eriksen holding the Brentford ERIKSEN 21 shirt at his signing presentation, Brentford Community Stadium, London, January 2022; Brentford signed him',
    'brent_back': 'Christian Eriksen (Brentford, Hollywoodbets shirt) running on in front of the home stand, Brentford v Newcastle United, Brentford Community Stadium, London, 26 February 2022; a month later he played again',
    'brent_debut': 'Christian Eriksen (Brentford 21) waiting on the touchline to come on against Newcastle United, Brentford Community Stadium, London, 26 February 2022; he played again',
    'ned_celeb': 'Full stands at the Johan Cruyff Arena with Christian Eriksen (Denmark 10, white) on the pitch, Netherlands v Denmark, Amsterdam, 26 March 2022; Denmark played the Netherlands in Amsterdam',
    'ned_goal': 'Christian Eriksen (Denmark 10, white) with Joakim Mæhle and Netherlands players on the pitch, Netherlands v Denmark, Johan Cruyff Arena, Amsterdam, 26 March 2022; Denmark played the Netherlands',
    'ned_on': 'Christian Eriksen (Denmark 10, white) on the pitch in Amsterdam after coming on at half-time, Netherlands v Denmark, 26 March 2022; he came on at half-time',
    'ned_shot': 'Christian Eriksen (Denmark 10) striking the ball, Netherlands v Denmark, Johan Cruyff Arena, Amsterdam, 26 March 2022; two minutes later he scored',
    'ned_fist': 'Christian Eriksen (Denmark 10) celebrating his goal against the Netherlands, Amsterdam, 26 March 2022; he scored, back',
    'ned_team': 'Christian Eriksen celebrating his goal with a Denmark team-mate, Netherlands v Denmark, Amsterdam, 26 March 2022; he scored',
    'mufc': 'Christian Eriksen in the Manchester United 2022-23 home shirt at his signing, Carrington, Manchester, July 2022; that summer Manchester United signed him',
    'serbia_win': 'Christian Eriksen (Denmark, white) celebrating his goal with team-mates in front of the home fans, Denmark v Serbia, Parken, Copenhagen, 29 March 2022; his greatest victory, the chance to play again',
}
# Aşama renkleri
G_DARK = {'brightness': .86, 'contrast': 1.12, 'saturate': .62, 'sepia': 0, 'tint': 'rgba(10,6,8,.22)'}        # 1: kontrollü gerilim
G_SOFT = {'brightness': .98, 'contrast': 1.02, 'saturate': .78, 'sepia': .08, 'tint': 'rgba(201,166,107,.08)'}  # 2: yumuşak, umut
G_BRIGHT = {'brightness': 1.1, 'contrast': 1.1, 'saturate': 1.18, 'sepia': 0, 'tint': 'rgba(200,16,46,.06)'}    # 3: canlı kırmızı-beyaz
G_CALM = {'brightness': .7, 'contrast': 1.06, 'saturate': .5, 'sepia': 0, 'tint': 'rgba(8,4,6,.3)'}             # sağlık krizi: sakin, karanlık
MED = dict(badge=True, badgeSize=32)   # "MEDICAL ILLUSTRATION" rozeti: animasyon boyunca sol alt köşe

# ── AŞAMA 1: THE DAY FOOTBALL STOOD STILL ──
# 1) Kanca: Danimarka formalı net portre + büyük tipografi (ilk kare); vaadin cevabı: Hollanda maçından kare (climax'ta kullanılmaz)
SH('full', "Christian Eriksen's heart", img='hook', imgs=['hook2'], cuts=['scoring'], lead=0, move='in', kb=.035, focus=[.42, .16], grade=G_DARK, fx='none', items=[
    K('Christian', 'THE DAY FOOTBALL\n*STOOD STILL*', 132, style='rise', y=.56, until='Less', shift=-.3),
    K('scoring', 'BACK FOR\n*DENMARK*', 140, style='rise', slot='top'),
])
# 2) Kariyer: her kulüp söylendiği an o kulübün gerçek fotoğrafı (Ajax → Tottenham → Inter), ikon yok
SH('pan', 'He was the playmaker', img='ajax', imgs=['spurs', 'inter3'], cuts=['Tottenham', 'Inter'], move='right', focus=[.5, .35], grade=G_DARK, fx='none', items=[
    LT('Ajax', 'AJAX', sub='AMSTERDAM', until='Tottenham'),
    LT('Tottenham', 'TOTTENHAM', sub='LONDON', until='Inter'),
    LT('Inter', 'INTER', sub='MILAN'),
])
SH('parallax', 'On 12 June 2021', img='parken', imgs=['dk_fin'], move='in', kb=.03, focus=[.6, .55], grade=G_DARK, fx='none', tr='fade', colors=[DK_R, DK_W], items=[
    K('12 June', '12 JUNE\n*2021*', 150, style='rise', slot='top', until='Denmark faced'),
    LT('Denmark faced', 'EURO 2020', sub='DENMARK v FINLAND · COPENHAGEN'),
])
SH('pan', 'In the 43rd minute', img='parken_empty', move='left', kb=.015, focus=[.5, .5], grade={'brightness': .62, 'contrast': 1.1, 'saturate': .4, 'sepia': 0, 'tint': 'rgba(8,4,6,.35)'}, fx='none', calm=True, tr={'type': 'dip', 'dur': .6}, items=[
    G('clock', '43rd', frm=0, to=43, seconds=False, label='MINUTE', dur=1.0, y=.27, until='cardiac'),
    G('ekg', '43rd', mode='stop', cues=[['collapsed']], y=.55, amp=170, thick=1.8, **MED),
    K('cardiac', 'CARDIAC\n*ARREST*', 130, style='fade', y=.27),
])
SH('parallax', 'Captain Simon Kjær', img='kjaer', move='in', kb=.025, focus=[.5, .3], grade=G_DARK, fx='none', calm=True, tr='fade', items=[
    LT('Simon', 'SIMON KJÆR', sub='DENMARK CAPTAIN'),
])
# 3) CPR + defibrilatör: büyük temsilî şema (gerçek görüntü yok), etiketler söylendiği an
SH('type', 'Medics gave CPR', key=True, calm=True, bg=['#07090A', '#1A0B0D'], fx='none', tr='fade', items=[
    G('cpr', 'Medics', cues=[['CPR'], ['defibrillator']], y=.3, **MED),
])
# 4) Koruma duvarı: gerçek arşiv karesi, oyuncular sırtı dönük; Eriksen ve müdahale kadraj dışında (alt kısım kırpıldı)
SH('parallax', 'His teammates formed', img='circle', move='in', kb=.012, focus=[.45, .5], card=1.13, grade=dict(G_CALM, brightness=.82), fx='none', calm=True, tr='fade', items=[
    K('wall', 'A WALL\n*AROUND HIM*', 128, style='fade', slot='top'),
])
SH('parallax', 'The team doctor', img='fans_fin', move='in', kb=.02, focus=[.55, .45], grade={'brightness': .6, 'contrast': 1.08, 'saturate': .55, 'sepia': 0, 'tint': 'rgba(8,4,6,.3)'}, fx='none', calm=True, tr='fade', items=[
    K('He was', '“HE WAS\n*GONE*.”', 150, style='fade', slot='top', sub='— DR MORTEN BOESEN\nDENMARK TEAM DOCTOR\n13 JUNE 2021', subSize=38, until='One'),
    G('ekg', 'One shock', mode='shock', cues=[['shock'], ['brought']], title='ONE SHOCK', titleSize=72, y=.5, amp=190, thick=2, panel=True, **MED),
])
SH('pan', 'Would you ever', img='fans_bel', move='out', focus=[.5, .4], grade=G_SOFT, fx='none', tr='fade', items=[
    K('Would', 'WOULD YOU\nPLAY *AGAIN*?', 140, style='rise', slot='top'),
])
SH('type', 'Days later', bg=['#0B0F0D', '#22180C'], fx='none', tr={'type': 'dip', 'dur': .6}, items=[
    G('icd', 'ICD', title='ICD', titleSize=80, scale=1.12, dev=1.5, y=.36, sizes=[50, 46],
      lines=['IMPLANTABLE CARDIOVERTER-DEFIBRILLATOR', 'CAN SHOCK THE HEART BACK INTO RHYTHM'], cues=[['shock']], **MED),
])
SH('pan', 'But Italian rules', img='inter_2020', imgs=['inter_title'], move='right', focus=[.4, .4], grade={'brightness': .8, 'contrast': 1.04, 'saturate': .78, 'sepia': .08, 'tint': 'rgba(10,8,6,.25)'}, tr='fade', items=[
    K('Italian', 'BARRED IN\n*SERIE A*', 130, style='rise', slot='top', until='In December'),
    G('career', 'December', nodes=[['JUNE', 'ICD FITTED'], ['DECEMBER', 'INTER EXIT'], ['JANUARY', 'BRENTFORD']], focus=1, y=.56),
])
# ── AŞAMA 3 ──
# 5) Brentford: imza tanıtımı (Ocak 2022) → 26 Şubat 2022 Newcastle maçı, tam ekran, bulanıklık yok
SH('spotlight', 'In January 2022', img='brent_sign', imgs=['brent_back', 'brent_debut'], cuts=['A month', 'played again'], foci={'brent_back': [.5, .22]}, key=True, move='in', kb=.04, focus=[.5, .35], grade=G_SOFT, tr='fade', items=[
    G('transfer', 'Brentford', frm='Inter', to='Brentford', colors=['#0068A8', '#E30613'], year=2022, y=.8, until='A month'),
    LT('played', 'PREMIER LEAGUE', sub='BRENTFORD v NEWCASTLE'),
])
# 6) Climax: 6 gerçek fotoğraf, kesmeler kelimeye oturur; ana kare = gol sevinci (ned_fist)
SH('full', 'On 26 March 2022', img='ned_celeb', imgs=['ned_goal', 'ned_on', 'ned_shot', 'ned_fist', 'ned_team'], cuts=['Denmark played', 'He came', 'Two minutes', 'he scored', 'That summer'], foci={'ned_fist': [.42, .3]},
   climax=True, peak=True, move='in', kb=.06, focus=[.55, .5], grade=G_BRIGHT, colors=[DK_R, DK_W], fx='confetti', tr={'type': 'zoom', 'dur': .4}, items=[
    K('26 March', '26 MARCH\n*2022*', 150, style='slam', slot='top', until='He came'),
    LT('Netherlands', 'AMSTERDAM', sub='NETHERLANDS v DENMARK', until='Two'),
    N('Two minutes', 0, 2, suffix=' MIN', sub='AFTER COMING ON', size=200, slot='top', until='scored'),
    K('scored', '*BACK*', 300, style='slam', y=.66, sub='26 MARCH 2022', subSize=44),
])
SH('pan', 'Manchester United', img='mufc', move='left', focus=[.5, .4], grade=G_BRIGHT, tr='fade', items=[
    G('transfer', 'Manchester', frm='Brentford', to='Man United', colors=['#E30613', '#DA291C'], y=.5),
])
# 7) Final: Parken'de gol sevinci, taraftarın önünde (29 Mart 2022, Danimarka–Sırbistan); climax'ta kullanılmadı
SH('full', 'His greatest victory', img='serbia_win', move='in', kb=.03, focus=[.17, .3], grade=G_BRIGHT, tr='fade', items=[
    K('trophy', 'NOT A\n*TROPHY*', 140, style='rise', slot='low', until='It was'),
    K('chance', 'THE CHANCE\nTO *PLAY*', 140, style='rise', slot='low'),
])
