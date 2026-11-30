# Carlos Kaiser: The Footballer Who Fooled Everyone — FOOTIGMA v1.4 deneme (seri: dark-side + vintage Brezilya override)
# Kaynaklar ve görsel kaynakları: README.md. Kompozisyon gerekçeleri: direction.md.
# Kaiser'in kendi anlattıkları ve tek kaynaklı olaylar rivayet diliyle (reportedly / according to the story / the story goes).
BASLIK = 'Carlos Kaiser: the footballer who fooled everyone'
GOLD, RED = '#C9A66B', '#C8102E'
HIGHLIGHT = ['Kaiser', 'Botafogo', 'Flamengo', 'Fluminense', 'Vasco', 'Renato', 'Bebeto', 'Bangu', 'Castor']
RUMOURS = ['phone', 'injury', 'injured', 'fake', 'fought', 'never played', 'toy', 'dentist']
IMGINFO = {
    'kaiser_ajaccio': 'Carlos Kaiser (Carlos Henrique Raposo) leaning on a goalpost in a Gazélec Ajaccio shirt, 1980s, archive photo (built a career avoiding football)',
    'maracana': 'Maracanã stadium, Rio de Janeiro, vintage aerial photo; home of the big Rio clubs Botafogo, Flamengo, Fluminense and Vasco da Gama',
    'kaiser_later': 'Carlos Kaiser (Carlos Henrique Raposo), born Raposo, in later years with a football, Rio de Janeiro',
    'renato': 'Renato Gaúcho, star friend of Carlos Kaiser, in Flamengo kit, 1980s, Rio de Janeiro',
    'bebeto': 'Bebeto, star friend of Carlos Kaiser, young Flamengo player portrait, 1980s, Rio de Janeiro',
    'kaiser_green': 'Carlos Kaiser at a training session with a ball in a green shirt, 1980s (muscle injury stories)',
    'kaiser_party': 'Carlos Kaiser at a party in Rio de Janeiro nightlife, 1980s; nobody noticed',
    'kaiser_red': 'Carlos Kaiser in a red kit with a ball, 1980s archive photo (toy mobile phone story)',
    'bangu_1985': 'Bangu Atlético Clube squad, 1985, Placar magazine poster; Bangu, the club of patron Castor de Andrade',
    'kaiser_green_b': 'Carlos Kaiser, the new signing Castor de Andrade wanted to see play, in a green training shirt with a ball, 1980s',
    'maracana_old': 'Maracanã stadium, Rio de Janeiro, vintage black-and-white postcard; the big Rio clubs Botafogo, Flamengo, Fluminense, Vasco da Gama',
    'clipping': 'Newspaper clipping about Carlos Kaiser ("Kayser: Um futebol de campeão"), Brazil, 1980s; new contract, rewarded',
}

# 1) Kanca: net yüz + büyük tipografi (soru biçimi = rivayet)
SH('full', 'Carlos Kaiser reportedly', img='kaiser_ajaccio', move='in', lead=0, focus=[.5, .3], items=[
    K('Carlos Kaiser', 'THE *FAKE*\nFOOTBALLER?', 150, style='slam', slot='low'),
])
# 2) Kim: oyuncu kartı → Rio kulüpleri (yalnız doğrulanmış kulüpler, yıl yok — kaynaklar yıllarda uyuşmuyor)
SH('type', 'Born Carlos Henrique', img='maracana', imgs=['maracana_old'], items=[
    G('player', 'Born Carlos', img='kaiser_later', name='Carlos Kaiser', sub='CARLOS HENRIQUE RAPOSO'),
    G('career', 'Botafogo', nodes=[['BOTAFOGO', 'RIO'], ['FLAMENGO', 'RIO'], ['FLUMINENSE', 'RIO'], ['VASCO', 'RIO']], focus=None, dur=2.6),
])
# 3) Bağlantılar: ünlü arkadaşlar
SH('split', 'His secret', img='renato', img2='bebeto', labels=['RENATO GAÚCHO', 'BEBETO'], colors=[RED, GOLD], vs='&', focus=[.5, .3], focus2=[.5, .3], items=[
    K('His secret', 'FRIENDS.', 140, style='stamp', slot='top'),
])
# 4) ANAHTAR AN 1: sahte sakatlıklar (spotlight)
SH('parallax', 'Then came the injuries', img='kaiser_green', key=True, focus=[.5, .2], grade={'brightness': 1.3}, items=[
    G('icons', 'injuries', items=[['medical', 'MUSCLE INJURY', 'ACCORDING TO THE STORIES']]),
])
# 5) Kanıt panosu (tek pano sahnesi): temsili sağlık raporu — gerçek belge değil
SC('board', 'at his first training', [
    DC('at his first training', ['MEDICAL NOTE', 'ILLUSTRATION', 'NOT A REAL DOCUMENT'], 'REPRESENTATION', keyAt='signed',
       stamp=dict(text='ILLUSTRATION', t='muscle', x=.1, y=.3, rot=-.12)),
], board=True)
# 6) ~28 sn: izleyiciyi içine çeken soru
SH('type', 'How did nobody', img='kaiser_party', items=[
    K('How did nobody', 'HOW DID NOBODY\n*NOTICE?*', 130, style='type'),
])
# 7) ANAHTAR AN 2: oyuncak telefon (rivayet)
SH('parallax', 'The story goes', img='kaiser_red', key=True, focus=[.5, .2], grade={'brightness': 1.3}, about='toy mobile phone story Kaiser', items=[
    G('icons', 'toy mobile phone', items=[['phone', 'TOY PHONE', 'THE STORY GOES']]),
])
# 8) Bangu (Castor de Andrade'nin kulübü) — 1985 Bangu kadrosu, Placar posteri
SH('pan', 'Then came Bangu', img='bangu_1985', move='right', items=[
    K('Then came Bangu', '*BANGU*', 150, style='stamp', slot='top'),
])
# 9) Patron yeni transferini oynarken görmek istiyor — "yeni transfer" = Kaiser
SH('parallax', 'Castor de Andrade', img='kaiser_green_b', move='up', items=[
    LT('Castor de Andrade', 'Castor de Andrade', sub="BANGU'S PATRON"),
])
# 10) CLIMAX: ısınma → tribünde kavga → kırmızı kart (rivayet; sembollerle, gerçek görüntü yok)
SH('type', 'Kaiser was sent', climax=True, items=[
    G('icons', 'Kaiser was sent', items=[['whistle', 'WARM-UP', 'BANGU'], ['flame', 'THE STANDS', 'THE STORY'], ['x', 'RED CARD', 'NEVER ON']],
      title='The Bangu story'),
    K('sent off', 'SENT *OFF*', 140, style='stamp', slot='top', color=RED),
])
# 12) ANAHTAR AN 3: bahane ve yeni sözleşme (temsili sözleşme sembolü)
SH('full', 'His excuse', img='clipping', key=True, grade={'brightness': 1.2}, items=[
    K('His excuse', 'HIS EXCUSE?', 110, style='type', slot='top'),
    G('icons', 'rewarded', items=[['document', 'NEW CONTRACT', 'REPORTEDLY']]),
])
# 13) Kapanış repliği (slogan + soru kapanış kartında, motor ekler)
SH('type', 'Kaiser never needed', items=[
    K('Kaiser never needed', 'PEOPLE ONLY\nHAD TO *BELIEVE*', 130, style='rise'),
])
