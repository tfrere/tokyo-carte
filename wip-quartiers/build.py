"""Écrit tokyo-quartiers.json : textes rédigés ici, photos reprises de final.json (métadonnées lues dans l'API de Commons)."""
import json, re, sys

READ = '2026-12-03'
OUT = 'tokyo-quartiers.json'
final = json.load(open('wip-quartiers/photos-commons.json'))

GT = 'https://www.gotokyo.org/en/destinations/%s/index.html'
def gt(slug, what):
    return {'url': GT % slug, 'read': READ, 'what': 'Guide officiel de Tokyo (GO TOKYO), en anglais : ' + what}
SUN = {'url': 'https://api.sunrise-sunset.org/json?lat=35.6812&lng=139.7671&date=2026-12-10&formatted=0', 'read': READ, 'what': 'Heures du soleil à Tokyo en décembre 2026 : coucher à 16 h 27 le 3, 16 h 28 le 10, 16 h 31 le 20, 16 h 37 le 31 ; fin du crépuscule civil vers 17 h. Direction du couchant (ouest-sud-ouest, environ 241°) et hauteur du soleil à midi (environ 32°) calculées pour ces dates.'}
POLICE = {'url': 'https://www.keishicho.metro.tokyo.lg.jp/kotsu/doro/hoko.html', 'read': READ, 'what': 'Police de Tokyo, en japonais (page mise à jour le 12 décembre 2025) : jours, heures et tronçons des rues piétonnes d’Akihabara, de Ginza et de Shinjuku ; suspension possible par mauvais temps et en fin d’année.'}

MONTHS = {m: i + 1 for i, m in enumerate('January February March April May June July August September October November December'.split())}
def iso(date):
    m = re.search(r'((?:19|20)\d\d)-(\d\d)-(\d\d)', date)
    if m: return None if m.group(1) == '1970' else m.group(0)
    m = re.search(r'(\d{1,2}) (%s) ((?:19|20)\d\d)' % '|'.join(MONTHS), date)
    if m: return '%s-%02d-%02d' % (m.group(3), MONTHS[m.group(2)], int(m.group(1)))
    m = re.search(r'((?:19|20)\d\d)-(\d\d)', date)
    if m: return m.group(0)
    m = re.search(r'(?:19|20)\d\d', date)
    return m.group(0) if m else None

def author(a):
    a = re.sub(r'\s+from\s.+$', '', a)
    a = re.sub(r'\s*\((Flickr|user:[^)]+)\)', '', a)
    return a.strip()

def photo(q, key, caption, focus=None):
    hits = [x for x in final[q] if key in x['title']]
    if len(hits) != 1: sys.exit(f'photo {q} / {key}: {len(hits)} correspondances')
    x = hits[0]
    lic = x['licenseUrl']
    lic = ('https:' + lic) if lic.startswith('//') else lic.replace('http://', 'https://')
    out = {'caption': caption, 'thumb': x['thumb'].split('?')[0], 'full': x['full'].split('?')[0], 'page': x['page'], 'author': author(x['artist']), 'license': x['license'], 'licenseUrl': lic}
    d = iso(x['date'])
    if d: out['date'] = d
    out['width'], out['height'] = x['w'], x['h']
    if focus: out['focus'] = focus
    return out

Q = []
def quartier(key, **f):
    f['photos'] = [photo(key, *p) for p in f.pop('photos')]
    order = ['name', 'ja', 'hook', 'lat', 'lon', 'coordinateSource', 'why', 'shoot', 'when', 'december', 'station', 'practical', 'keywords', 'source', 'photos']
    Q.append({k: f[k] for k in order if k in f})

quartier('shinjuku', name='Shinjuku', ja='新宿', hook='néons, ruelles et gratte-ciel', lat=35.69026, lon=139.70051,
  coordinateSource='OpenStreetMap node/2389061844 (JR新宿駅, gare JR de Shinjuku) via Nominatim',
  why='Trois villes autour d’une même gare. À l’ouest, Nishi-Shinjuku : une forêt de tours de bureaux autour de la mairie de Tokyo. À l’est, les grands magasins, puis Kabukichō et son dédale d’enseignes au néon. Et, dans les interstices, des ruelles de comptoirs minuscules : Omoide Yokochō, Golden Gai. C’est le Tokyo vertical et saturé, celui qui dit le mieux l’échelle de la ville.',
  shoot='La porte rouge de Kabukichō et ses enseignes empilées, de face, au grand-angle. Yasukuni-dōri pour le mur de néons au-dessus des taxis. Omoide Yokochō et Golden Gai au 50 mm : lanternes, fumée, comptoirs (demander avant de viser quelqu’un). D’en haut, la vue gratuite depuis la mairie, à 202 m, vers l’ouest et le Fuji.',
  when='De nuit, et surtout à l’heure bleue : les enseignes sont allumées avant que le ciel soit noir, et le bleu équilibre le néon. Sous la pluie, le sol double les couleurs. Les tours de Nishi-Shinjuku se regardent plutôt de jour.',
  december='Soleil couché vers 16 h 30, nuit vers 17 h : l’heure bleue tombe quand les rues sont pleines. Depuis la mairie, le soleil se couche juste à gauche du Fuji, que l’observatoire dit visible surtout de décembre à février : y être vers 15 h 45, en comptant 20 à 30 min d’attente.',
  station='Shinjuku (lignes JR, Keiō, Odakyū, métro Marunouchi, Toei Shinjuku et Ōedo). Shinjuku-sanchōme (métro Marunouchi et Fukutoshin, Toei Shinjuku) pour le côté est.',
  practical={'mairie de Tokyo': 'observatoires gratuits à 202 m, sans réservation. Sud : 9 h 30 à 22 h (entrée jusqu’à 21 h 30). Nord : 9 h 30 à 17 h 30. Fermés en décembre 2026 : le sud le 15, le nord les 14 et 28, les deux du 29 au 31. Trépied interdit.',
             'rue piétonne': 'une partie de Shinjuku 3-chōme, dimanches et jours fériés, 12 h à 17 h d’octobre à mars ; peut être suspendue par mauvais temps et en fin d’année.'},
  keywords='kabukicho golden gai omoide yokocho tocho mairie observatoire nishi-shinjuku néon nuit',
  source=[gt('western-tokyo/shinjuku', 'tours de Nishi-Shinjuku à l’ouest, grands magasins et Kabukichō à l’est, observatoires de la mairie, lignes de la gare.'),
          {'url': 'https://www.zaimu.metro.tokyo.lg.jp/tochousha/goannai/tenbou', 'read': READ, 'what': 'Mairie de Tokyo, en japonais : observatoires à 202 m, gratuits, horaires, jours de fermeture de décembre 2026, attente de 20 à 30 min, trépied interdit, Fuji à l’ouest visible surtout de décembre à février.'},
          POLICE, SUN],
  photos=[('Kabukicho red gate', 'La porte rouge de Kabukichō et ses enseignes, de nuit'),
          ('Buildings with colorful neon street signs at blue hour', 'Façades et enseignes à l’heure bleue, vues depuis l’avenue Kōshū-kaidō'),
          ('Omoide Yokocho (53149322177)', 'Omoide Yokochō : comptoirs et lanternes, un soir de juillet'),
          ('Golden Gai', 'Une ruelle de Golden Gai à la tombée de la nuit'),
          ('Westward view', 'Depuis l’observatoire nord de la mairie, vers l’ouest'),
          ('Skyscrapers of Nishi Shinjuku', 'Les tours de Nishi-Shinjuku au-dessus de Yasukuni-dōri, sous la pluie')])

quartier('shibuya', name='Shibuya', ja='渋谷', hook='le carrefour, d’en bas et d’en haut', lat=35.6595, lon=139.7005,
  coordinateSource='OpenStreetMap way/1335178864 (Shibuya Crossing, Wikidata Q21083961) via Nominatim',
  why='Le carrefour le plus photographié du Japon : toutes les deux minutes, une vague de piétons le traverse dans tous les sens sous des écrans géants. Autour, des rues pleines d’enseignes (Center-gai), une ruelle de bars à lanternes (Nonbei Yokochō) et une tour récente, Shibuya Scramble Square, dont le toit ouvert, Shibuya Sky, donne à 360° sur la ville depuis environ 230 m.',
  shoot='Le carrefour en pose lente, au ras du sol, pour le flou des passants devant les écrans ; puis d’en haut, depuis un café ou un bâtiment de la gare, pour le dessin des passages piétons. Center-gai sous la pluie, parapluies et néons. Nonbei Yokochō pour les lanternes. Shibuya Sky pour l’échelle : la Tokyo Tower à l’est, le parc Yoyogi et les tours de Shinjuku au nord.',
  when='Le carrefour marche à toute heure ; le plus graphique est l’heure bleue, quand les écrans éclairent la foule. Shibuya Sky se joue au coucher du soleil : la lumière rasante vient du sud-ouest et éclaire de face la Tokyo Tower et les tours de Minato, comme sur la photo prise un 4 décembre à 16 h 08.',
  december='Coucher du soleil vers 16 h 30 : pour Shibuya Sky, réserver en ligne un créneau d’entrée vers 15 h 40 (créneaux datés de 20 min, en vente deux semaines avant). Illuminations Ao no Dōkutsu du 11 au 27 décembre, de 17 h à 22 h : environ 500 000 lumières bleues, de Kōen-dōri à l’allée de zelkovas du parc Yoyogi.',
  station='Shibuya (JR Yamanote, Keiō Inokashira, Tōkyū Tōyoko et Den-en-toshi, métro Ginza, Hanzōmon et Fukutoshin).',
  practical={'Shibuya Sky': '229 m, 10 h à 22 h 30 (dernière entrée 21 h 20). Billet en ligne 2 700 yens avant 15 h, 3 400 yens à partir de 15 h. Le toit peut fermer par mauvais temps.',
             'appareil sur le toit': 'autorisé avec une sangle au cou ; trépied, monopode, perche, sacs et chapeaux interdits, casiers au 46e étage. Lu dans un guide tiers qui résume la FAQ officielle : à confirmer sur place.'},
  keywords='scramble crossing carrefour shibuya sky center gai nonbei yokocho hachiko vue observatoire',
  source=[gt('western-tokyo/shibuya', 'le carrefour (une vague de piétons toutes les deux minutes, à photographier d’en haut ou du sol), Shibuya Sky à environ 230 m, lignes de la gare.'),
          {'url': 'https://www.gotokyo.org/en/spot/1749/index.html', 'read': READ, 'what': 'Fiche GO TOKYO de Shibuya Sky : horaires, dernière entrée.'},
          {'url': 'https://www.shibuya-scramble-square.com/assets/pdf/about/20250325scsq.pdf', 'read': READ, 'what': 'Communiqué de Shibuya Scramble Square : hauteur de 229 m, tarifs des billets en ligne avant et après 15 h, créneaux de 20 min vendus deux semaines avant.'},
          {'url': 'https://travel.tickmark.jp/ja/articles/shibuya-sky-tickets-guide/', 'read': READ, 'what': 'Guide tiers en japonais (mis à jour le 23 novembre 2026) qui résume la FAQ officielle : appareil photo avec sangle, trépieds, sacs et chapeaux interdits sur le toit, casiers au 46e étage. Source secondaire.'},
          {'url': 'https://shibuya-aonodokutsu.jp/', 'read': READ, 'what': 'Site de l’illumination Ao no Dōkutsu SHIBUYA : dates, heures, parcours, nombre de lumières ; peut changer selon la pluie et l’affluence.'},
          SUN],
  photos=[('Scramble Crossing 2018', 'Le carrefour en pose lente, depuis la place Hachikō'),
          ('Shibuya Crossing, Aerial', 'Le carrefour vu d’en haut, un 4 décembre à 17 h 11'),
          ('Minato City', 'La Tokyo Tower et les tours de Minato au soleil couchant, un 4 décembre à 16 h 08'),
          ('Taking In the View', 'Sur le toit de Shibuya Sky'),
          ('Nonbei Yokocho', 'Nonbei Yokochō, ruelle de bars à lanternes', '50% 62%'),
          ('Center Gai', 'Center-gai un après-midi de pluie')])

quartier('harajuku', name='Harajuku et Omotesandō', ja='原宿・表参道', hook='rue Takeshita, avenue d’architectes, forêt du sanctuaire', lat=35.67116, lon=139.70496,
  coordinateSource='OpenStreetMap way/26604007 (rue Takeshita, Wikidata Q3179287) via Nominatim',
  why='Trois ambiances à dix minutes de marche. La rue Takeshita, étroite, bondée, couverte d’enseignes : le berceau de la mode kawaii. L’avenue Omotesandō, large et bordée de grands arbres, où les marques ont fait construire leurs boutiques par des architectes connus (Tadao Andō pour Omotesandō Hills, SANAA pour Dior, Herzog & de Meuron pour Prada). Et, tout près de la gare, la forêt du sanctuaire Meiji et ses grands torii de bois.',
  shoot='L’arche d’entrée de la rue Takeshita et la foule compacte derrière. Les miroirs à facettes de l’entrée du Tokyu Plaza, qui découpent la rue en éclats (au grand-angle). Les façades d’Omotesandō, une par une. Au sanctuaire Meiji, les torii dans la forêt et le mur de tonneaux de saké.',
  when='La rue Takeshita en plein après-midi, quand elle est pleine. Le sanctuaire le matin, quand la lumière passe en biais entre les arbres. Omotesandō en fin de journée, quand les vitrines s’allument.',
  december='Illuminations d’Omotesandō du 1er au 27 décembre, du coucher du soleil à 22 h : 154 zelkovas éclairés sur environ 1 km, du carrefour Jingūbashi au carrefour d’Omotesandō. Les deux passerelles de l’avenue sont fermées pendant l’événement : la vue en enfilade se fait depuis les passages piétons, pas depuis la passerelle de la photo d’août.',
  station='Harajuku (JR Yamanote), Meiji-jingūmae (métro Chiyoda et Fukutoshin), Omotesandō (métro Ginza, Hanzōmon et Chiyoda).',
  keywords='takeshita omotesando meiji jingu sanctuaire torii tokyu plaza kawaii architecture illuminations',
  source=[gt('western-tokyo/harajuku', 'rue Takeshita et mode kawaii, sanctuaire Meiji, accès par Harajuku et Meiji-jingūmae.'),
          gt('western-tokyo/aoyama-and-omotesando', 'avenue Omotesandō, architectes des boutiques (Andō, SANAA, Herzog & de Meuron), arbres illuminés en hiver, lignes de la station.'),
          {'url': 'https://omotesando.or.jp/illumi/', 'read': READ, 'what': 'Association des commerçants d’Omotesandō, en japonais : illumination 2026 du 1er au 27 décembre, du coucher du soleil à 22 h, parcours, passerelles fermées.'},
          {'url': 'https://www.shibukei.com/headline/20325/', 'read': READ, 'what': 'Shibuya Keizai Shimbun, en japonais : 154 zelkovas sur environ 1 km, dates et heures de l’illumination 2026.'}],
  photos=[('polyhedral mirrors', 'La foule dans les miroirs à facettes de l’entrée du Tokyu Plaza Omotesandō'),
          ('Takeshita Street.jpg', 'L’entrée de la rue Takeshita', '50% 22%'),
          ('Omotesando Avenue at sunset', 'L’avenue Omotesandō et ses zelkovas un soir d’août, depuis une passerelle'),
          ('Meiji-jingu Torii', 'Un torii du sanctuaire Meiji, dans la forêt'),
          ('Sake barrel', 'Tonneaux de saké offerts au sanctuaire Meiji')])

quartier('asakusa', name='Asakusa', ja='浅草', hook='portes rouges, lanternes, et la Skytree en face', lat=35.71113, lon=139.79637,
  coordinateSource='OpenStreetMap way/173154849 (Kaminarimon, Wikidata Q2378708) via Nominatim',
  why='Le Tokyo des temples et des échoppes. On entre par Kaminarimon, la porte du Tonnerre et sa lanterne rouge géante, on remonte la rue marchande Nakamise jusqu’à la porte Hōzōmon, la pagode à cinq étages et le pavillon principal du Sensō-ji. À deux pas, la Sumida : depuis le pont rouge Azuma-bashi, la Tokyo Skytree (634 m) et la sculpture dorée de Philippe Starck sur le toit de l’immeuble Asahi.',
  shoot='Kaminarimon de face, la lanterne dans l’axe. Hōzōmon et la pagode : de jour pour la foule (une mer de parapluies quand il pleut), de nuit pour le rouge éclairé sur ciel noir. Les ruelles de restaurants, lanternes et tables dehors. Les pousse-pousse et leurs tireurs. Depuis la rive, la Skytree et l’immeuble Asahi au-dessus de l’eau.',
  when='En journée pour la foule ; le soir, les portes et la pagode sont éclairées et l’allée se vide, comme sur les photos de nuit (le pavillon principal, lui, ferme à 17 h). Kaminarimon regarde le sud : en hiver elle est éclairée de face presque toute la journée. La Skytree est à l’est de la rivière : c’est en fin d’après-midi qu’elle prend la lumière.',
  december='Vers 16 h, le soleil bas dore la Skytree et l’immeuble Asahi vus de la rive d’Asakusa ; vers 17 h, c’est l’heure bleue de la photo. Du 17 au 19 décembre, le marché aux hagoita (raquettes décorées) se tient au Sensō-ji.',
  station='Asakusa (métro Ginza, Toei Asakusa, Tōbu Skytree Line). L’embarcadère des bateaux-bus est à trois minutes à pied.',
  practical={'Sensō-ji': 'pavillon principal de 6 h 30 à 17 h d’octobre à mars (dès 6 h le reste de l’année).'},
  keywords='sensoji senso-ji kaminarimon nakamise hozomon pagode temple sumida skytree asahi azumabashi pousse-pousse',
  source=[gt('eastern-tokyo/asakusa', 'Kaminarimon, Nakamise, Sensō-ji, pont Azuma-bashi, vue sur la Skytree et l’immeuble Asahi (sculpture de Philippe Starck), lignes de la station, embarcadère.'),
          gt('eastern-tokyo/skytree-and-around', 'Tokyo Skytree, 634 m.'),
          {'url': 'https://www.senso-ji.jp/guide/guide01.html', 'read': READ, 'what': 'Site du Sensō-ji, en japonais : heures d’ouverture du pavillon principal.'},
          {'url': 'https://www.senso-ji.jp/english/', 'read': READ, 'what': 'Site du Sensō-ji, en anglais : marché aux hagoita du 17 au 19 décembre.'},
          SUN],
  photos=[('Kaminarimon the Thunder Gate by night', 'Kaminarimon, la porte du Tonnerre, de nuit'),
          ('Five-storied pagoda', 'La pagode à cinq étages et la porte Hōzōmon, de nuit'),
          ('Hozomon with visitors', 'Hōzōmon un jour de pluie'),
          ('Asakusa Restaurant Street', 'Une ruelle de restaurants, le soir'),
          ('Asahi Breweries', 'L’immeuble Asahi et la Skytree à l’heure bleue, depuis la rive d’Asakusa'),
          ('Rickshaw in Asakusa', 'Un pousse-pousse et son tireur')])

quartier('ueno', name='Ueno et Ameyoko', ja='上野・アメ横', hook='un marché bruyant le long des voies', lat=35.71002, lon=139.77454,
  coordinateSource='OpenStreetMap node/4496960001 (Ameya-Yokochō, Wikidata Q864815) via Nominatim',
  why='Ameyoko est une rue de marché de 500 m qui suit les voies de la ligne Yamanote entre les gares d’Ueno et d’Okachimachi. Né du marché noir de l’après-guerre, il vend de tout, poisson, épices, vêtements, cosmétiques, et les vendeurs crient leurs prix. Juste à côté de la gare, le parc d’Ueno : musées, zoo et l’étang Shinobazu.',
  shoot='Les enseignes « アメ横 » des entrées, la foule dans l’allée, les vendeurs derrière des étals couverts de prix au feutre, de près, au 50 mm. De nuit, les néons des entrées. Au parc, l’étang Shinobazu.',
  when='En fin d’après-midi et en début de soirée, quand les étals sont éclairés et l’allée pleine.',
  december='La nuit tombe vers 17 h, en pleine activité du marché : enseignes allumées et foule dans la même image. L’étang couvert de lotus de la photo est une image de septembre ; les lotus fleurissent en été.',
  station='Ueno (JR Yamanote, métro Ginza et Hibiya), Keisei-Ueno ; Okachimachi (JR Yamanote) à l’autre bout d’Ameyoko.',
  keywords='ameyoko ameya yokocho marché okachimachi parc ueno shinobazu étang musées',
  source=[gt('northern-tokyo/ueno', 'Ameyoko (500 m, ancien marché noir, le long des voies vers Okachimachi), parc d’Ueno, étang Shinobazu et ses lotus en été, lignes de la gare.'), SUN],
  photos=[('Nighttime Shoppers', 'L’entrée sud d’Ameyoko, le soir'),
          ('Ameyoko Shopping Streets', 'Ameyoko en fin d’après-midi'),
          ('Ameya Yokocho Shopping Street (53074765369)', 'Un étal d’Ameyoko : tout à 1 000 yens'),
          ('Ameya-Yokocho shopping street entrance on the Ueno Station side', 'L’entrée d’Ameyoko côté gare d’Ueno, de nuit', '50% 40%'),
          ('Pelican', 'L’étang Shinobazu couvert de lotus, en septembre')])

quartier('yanaka', name='Yanaka', ja='谷中', hook='le vieux Tokyo, à hauteur de piéton', lat=35.72765, lon=139.76717,
  coordinateSource='OpenStreetMap way/33440592 (escalier Yūyake Dandan, Wikidata Q11430153) via Nominatim',
  why='Un quartier du shitamachi, la ville basse, largement épargné par les guerres et les séismes : ruelles étroites, maisons de bois, temples, petits commerces. La rue marchande Yanaka Ginza aligne une soixantaine de boutiques sur 170 m, au pied de l’escalier Yūyake Dandan, « les marches du couchant ». À côté, le grand cimetière de Yanaka et ses allées d’arbres.',
  shoot='Yanaka Ginza depuis le haut de l’escalier : la rue en contrebas, les toits, les fils électriques. Dans la rue, devantures et enseignes. Les portes et les pavillons des petits temples. Au cimetière, stèles et statues de pierre.',
  when='L’après-midi, pour finir en haut des marches au coucher du soleil : l’escalier regarde l’ouest-sud-ouest, et le guide officiel conseille d’y être à ce moment-là.',
  december='En décembre le soleil se couche presque dans l’axe de la rue, vers 16 h 30 : y être dès 16 h, la lumière rasante vient de face.',
  station='Nippori (JR Yamanote, Keihin-Tōhoku et Jōban, Keisei, Nippori-Toneri Liner) ; Sendagi ou Nezu (métro Chiyoda).',
  keywords='yanaka ginza yuyake dandan escalier cimetière temples shitamachi nippori yanesen',
  source=[gt('northern-tokyo/yanaka-and-nezu', 'quartier épargné par les guerres et les séismes, Yanaka Ginza (environ 60 boutiques sur 170 m), escalier Yūyake Dandan au couchant, cimetière, lignes d’accès.'), SUN],
  photos=[('Yanaka Ginza entrance', 'Yanaka Ginza vue du haut de l’escalier Yūyake Dandan'),
          ('Yanaka Ginza, Yanaka (53417016334)', 'L’entrée de Yanaka Ginza'),
          ('Yanaka Ginza (52493036385)', 'L’escalier au bout de Yanaka Ginza', '50% 55%'),
          ('Yanaka cemetery 4', 'Statue de pierre au cimetière de Yanaka'),
          ('Renge-ji', 'Le temple Renge-ji, à Yanaka')])

quartier('akihabara', name='Akihabara', ja='秋葉原', hook='des immeubles couverts de personnages', lat=35.6984, lon=139.77262,
  coordinateSource='OpenStreetMap node/9956308555 (JR秋葉原駅 電気街改札, sortie Electric Town de la gare JR) via Nominatim',
  why='La « ville électrique » : marché noir de composants après la guerre, puis vitrine de l’électronique japonaise, aujourd’hui capitale des otaku, les passionnés de jeux, de mangas et d’anime. Pour l’œil, ce sont des immeubles entiers couverts d’affiches et de personnages géants le long de Chūō-dōri, et à l’opposé les allées très étroites du Radio Center, où l’on vend encore composants et matériel radio.',
  shoot='Les façades de Chūō-dōri depuis le trottoir d’en face : au grand-angle pour l’empilement, au 50 mm pour isoler une affiche. Les allées du Radio Center, étals de composants sous les néons. Les enseignes verticales serrées, aux couleurs franches.',
  when='À la tombée de la nuit, quand les panneaux s’éclairent ; de jour par ciel bleu, les couleurs claquent aussi. Le dimanche après-midi, Chūō-dōri est fermée aux voitures : on photographie depuis le milieu de la chaussée.',
  december='Rue piétonne le dimanche de 13 h à 17 h : la dernière demi-heure tombe sur le coucher du soleil (vers 16 h 30) et l’allumage des façades. Elle peut être suspendue par mauvais temps et en fin d’année.',
  station='Akihabara (JR Yamanote, Keihin-Tōhoku et Sōbu, métro Hibiya, Tsukuba Express), sortie Electric Town (電気街口).',
  practical={'rue piétonne': 'Chūō-dōri, du carrefour Sotokanda 5-chōme au carrefour Mansei-bashi (environ 570 m), le dimanche de 13 h à 17 h d’octobre à mars.'},
  keywords='akiba electric town chuo-dori radio center otaku anime manga jeux électronique',
  source=[gt('central-tokyo/akihabara', 'du marché noir de composants à la culture otaku, Radio Kaikan et Radio Center, lignes de la gare.'), POLICE, SUN],
  photos=[('Akihabara Night', 'Chūō-dōri à la tombée de la nuit'),
          ('Akihabara 15-09-2024 (1)', 'Façades couvertes d’affiches, un matin de septembre'),
          ('Radio Center', 'Une allée du Radio Center'),
          ('Shop signs flood', 'Enseignes empilées, à Akihabara')])

quartier('ginza', name='Ginza et Yūrakuchō', ja='銀座・有楽町', hook='vitrines, façades de verre, arches de brique', lat=35.67122, lon=139.76504,
  coordinateSource='OpenStreetMap node/6346639685 (carrefour de Ginza 4-chōme) via Nominatim',
  why='Le quartier des grands magasins et des maisons de luxe, bâti sur le site d’un atelier de monnaie d’argent de l’époque d’Edo. Au carrefour de Ginza 4-chōme, l’immeuble Wako et son horloge ; autour, des façades faites pour être regardées, comme la Maison Hermès en briques de verre. À cinq minutes, sous les voies de la gare de Yūrakuchō, des restaurants logés dans les arches de brique : l’envers du décor.',
  shoot='Le carrefour de Ginza 4-chōme et l’horloge de Wako, à l’heure bleue. Les façades éclairées de l’intérieur, en cadrage serré. Chūō-dōri sans voitures le week-end : passants au milieu de la chaussée, perspective d’immeubles. Les arches de brique de Yūrakuchō.',
  when='En fin de journée et de nuit : ces façades sont dessinées pour être vues éclairées. Le week-end à partir de midi pour l’avenue piétonne.',
  december='Avenue piétonne samedi, dimanche et jours fériés de 12 h à 17 h : la fin du créneau tombe sur le coucher du soleil (vers 16 h 30) et l’allumage des vitrines. Elle peut être suspendue par mauvais temps et en fin d’année.',
  station='Ginza (métro Ginza, Marunouchi et Hibiya), Ginza-itchōme (métro Yūrakuchō), Higashi-Ginza (métro Hibiya, Toei Asakusa) ; gare JR de Yūrakuchō à cinq minutes à pied.',
  practical={'avenue piétonne': 'Chūō-dōri, du carrefour Ginza-dōri-guchi à Ginza 8-chōme (environ 1 100 m), samedi, dimanche et jours fériés, 12 h à 17 h d’octobre à mars.'},
  keywords='ginza wako hermès chuo-dori piéton yurakucho gado-shita vitrines luxe architecture',
  source=[gt('central-tokyo/ginza', 'histoire du quartier (atelier de monnaie d’argent d’Edo), grands magasins dont Wako, Maison Hermès, avenue piétonne le week-end, lignes d’accès, Yūrakuchō à cinq minutes.'),
          {'url': 'https://www.ginza.jp/townguide/pedestrian-zone', 'read': READ, 'what': 'Association de Ginza, en japonais : jours et heures de l’avenue piétonne.'},
          POLICE, SUN],
  photos=[('Illuminated street corner at blue hour', 'Le carrefour de Harumi-dōri et Sotobori-dōri à l’heure bleue'),
          ('Ginza 4-Chome Crossing', 'Le carrefour de Ginza 4-chōme et l’horloge de Wako'),
          ('Maison Hermès, Ginza', 'La façade en briques de verre de la Maison Hermès, de nuit'),
          ('Ginza Sunday Afternoon', 'Chūō-dōri sans voitures, un dimanche après-midi'),
          ('Ginza at night, Tokyo', 'Une rue de Ginza, le soir'),
          ('Yurakucho (29242227107)', 'Sous les arches de brique de la voie ferrée, à Yūrakuchō')])

quartier('marunouchi', name='Marunouchi et la gare de Tokyo', ja='丸の内・東京駅', hook='la gare de brique rouge entre les tours de verre', lat=35.68115, lon=139.76598,
  coordinateSource='OpenStreetMap relation/4856156 (bâtiment Marunouchi de la gare de Tokyo) via Nominatim',
  why='La façade de brique rouge de la gare de Tokyo, restaurée, face aux tours de verre et d’acier du quartier d’affaires : le contraste le plus net de la ville entre deux époques. Devant, une grande place piétonne, à deux pas du palais impérial ; à côté, l’avenue Naka-dōri, bordée d’arbres ; sous les deux dômes de la gare, des plafonds à reliefs.',
  shoot='La gare de face depuis la place, au grand-angle. La gare d’en haut depuis le jardin du toit de KITTE, au 6e étage, gratuit : brique rouge, place et tours dans la même image. Le plafond des dômes, à la verticale. Naka-dōri en enfilade.',
  when='À la tombée de la nuit, quand la façade est éclairée et les bureaux encore allumés. De jour, la façade regarde l’ouest : à l’ombre le matin, au soleil l’après-midi.',
  december='Illuminations de Marunouchi jusqu’au 14 février : les arbres de Naka-dōri en or champagne sur environ 1,2 km, de 16 h à 24 h en décembre. Gyokō-dōri, l’avenue en face de la gare, est éclairée du 27 novembre au 25 décembre. Vers 17 h, on a à la fois l’heure bleue, la gare éclairée et les arbres illuminés.',
  station='Tokyo (JR Yamanote et autres lignes JR, Shinkansen, métro Marunouchi), sorties Marunouchi.',
  practical={'jardin de KITTE': 'toit du 6e étage, face à la gare, gratuit. En semaine 11 h à 23 h ; samedi, dimanche et jours fériés 11 h à 22 h. Peut fermer par mauvais temps.'},
  keywords='gare de tokyo tokyo station kitte naka-dori nakadori illuminations brique dôme palais impérial',
  source=[gt('central-tokyo/tokyo-station-and-marunouchi', 'façade de brique rouge restaurée face aux tours, sorties Marunouchi à l’ouest vers le palais impérial, KITTE, lignes de la gare.'),
          {'url': 'https://marunouchi.jp-kitte.jp/guide/facilities.jsp', 'read': READ, 'what': 'KITTE Marunouchi, en japonais : jardin du toit au 6e étage, gratuit, horaires, fermeture possible par mauvais temps.'},
          {'url': 'https://www.marunouchi.com/lp/brightholiday2026/illumination/marunouchi_illumination_2026.pdf', 'read': READ, 'what': 'Marunouchi Illumination 2026, en japonais : dates, heures, longueur du parcours de Naka-dōri, dates de Gyokō-dōri.'},
          {'url': 'https://www.gotokyo.org/en/spot/ev002/index.html', 'read': READ, 'what': 'Fiche GO TOKYO de Marunouchi Illumination : dates et couleur des lumières.'},
          SUN],
  photos=[('Marunouchi Central Plaza', 'La gare de Tokyo et sa place, vues depuis la JP Tower (KITTE)'),
          ('2024 Tokyo Station Marunouchi Building at night (1)', 'La façade éclairée, en décembre 2024'),
          ('Marunouchi Illumination 2022 (52646781944)', 'Illuminations de Marunouchi, en décembre 2022'),
          ('Marunouchi Nakadori Street at night', 'Naka-dōri sous la pluie, en décembre 2019'),
          ('Relief of North and South domes', 'Le plafond d’un des deux dômes de la gare'),
          ('Night view1 201912', 'La gare et les tours de nuit, depuis la JP Tower (KITTE)')])

quartier('roppongi', name='Roppongi', ja='六本木', hook='la ville vue d’en haut, la Tokyo Tower en face', lat=35.66046, lon=139.72928,
  coordinateSource='OpenStreetMap way/153924771 (Roppongi Hills Mori Tower, Wikidata Q1771772) via Nominatim',
  why='Deux visages : un quartier de sorties bruyant autour du carrefour de Roppongi, sous l’autoroute surélevée, et deux grands ensembles récents, Roppongi Hills et Tokyo Midtown, avec leurs musées. Pour la photo, l’intérêt est la Mori Tower de Roppongi Hills : au 52e étage, l’observatoire intérieur Tokyo City View donne sur toute la ville, la Tokyo Tower au premier plan.',
  shoot='Depuis Tokyo City View : la Tokyo Tower au milieu de la nappe d’immeubles, les silhouettes des visiteurs devant les vitres. En bas, la rue Keyakizaka et ses arbres, la Tokyo Tower dans l’axe. Le carrefour de Roppongi sous l’autoroute, de nuit.',
  when='Monter avant le coucher du soleil et rester jusqu’à la nuit : la Tokyo Tower est à l’est, donc éclairée de face par le soleil couchant, puis elle s’allume. Derrière une vitre, coller l’objectif au verre pour éviter les reflets.',
  december='Coucher du soleil vers 16 h 30 : monter vers 15 h 45. Illuminations de Keyakizaka « Snow & Blue » jusqu’au 25 décembre, de 17 h à 22 h : environ 970 000 LED sur 400 m, avec la Tokyo Tower au bout de la rue comme sur les photos de décembre 2024.',
  station='Roppongi (métro Hibiya, Toei Ōedo) ; Nogizaka (métro Chiyoda) à courte distance.',
  practical={'Tokyo City View': '52e étage de la Mori Tower, en intérieur, 10 h à 22 h (dernière entrée 21 h 30). Un avis du 2 décembre 2026 sur le site annonce des horaires particuliers pour la fin d’année et le Nouvel An (non lu). Tarif non vérifié.'},
  keywords='roppongi hills mori tower tokyo city view keyakizaka illuminations midtown vue observatoire',
  source=[gt('southern-tokyo/roppongi', 'les deux visages du quartier, carrefour sous l’autoroute, Roppongi Hills (Mori Tower, Tokyo City View en intérieur), illuminations de Keyakizaka, lignes d’accès.'),
          {'url': 'https://tcv.roppongihills.com/en/', 'read': READ, 'what': 'Tokyo City View, en anglais : 52e étage, 10 h à 22 h, dernière entrée 21 h 30 ; avis du 2 décembre 2026 sur les horaires de fin d’année.'},
          {'url': 'https://www.roppongihills.com/sp/christmashills/102/', 'read': READ, 'what': 'Roppongi Hills, en japonais : illumination de Keyakizaka 2026, dates, heures, longueur, nombre de LED ; les heures peuvent changer selon l’affluence.'},
          SUN],
  photos=[('Illumination 2024 (3)', 'Illuminations de Keyakizaka, la Tokyo Tower au bout de la rue (décembre 2024)'),
          ('Illumination 2024 (5)', 'Keyakizaka en décembre 2024'),
          ('at dusk P2187510', 'La Tokyo Tower au crépuscule, depuis la Mori Tower'),
          ('Tokyo Tower as seen from Mori Tower', 'La Tokyo Tower dans la nappe d’immeubles, depuis la Mori Tower'),
          ('Tokyo City View P5144278', 'Silhouettes devant les vitres de Tokyo City View'),
          ('JAP Tokio Roppongi 1', 'Le carrefour de Roppongi sous l’autoroute, de nuit')])

quartier('shiba', name='Shiba et la Tokyo Tower', ja='芝・東京タワー', hook='un temple de 1393 au pied de la tour', lat=35.65728, lon=139.74834,
  coordinateSource='OpenStreetMap way/744348814 (Zōjō-ji, Wikidata Q249139) via Nominatim',
  why='La Tokyo Tower, 333 m, construite en 1958 sur le modèle de la tour Eiffel, et à ses pieds le Zōjō-ji, temple fondé en 1393. Le grand toit de tuiles devant le treillis rouge et blanc : le Tokyo ancien et le Tokyo moderne dans le même cadre. Autour, les pelouses du parc de Shiba.',
  shoot='Le pavillon principal du Zōjō-ji avec la tour derrière, depuis la cour, en reculant. La porte Sangedatsumon, rouge. La tour en contre-plongée depuis son pied, et entre les arbres depuis le parc de Shiba. De nuit, la tour éclairée.',
  when='Le matin : le pavillon regarde l’est, il est éclairé de face, et la tour derrière lui aussi. L’après-midi, la même vue est à contre-jour. Le soir, la tour s’allume.',
  december='Soleil bas toute la journée (environ 32° au plus haut, à midi) : la lumière du matin reste rasante longtemps. La nuit tombe vers 17 h, la tour éclairée se photographie donc dès la fin d’après-midi. Par temps clair, le guide officiel dit qu’on voit le Fuji depuis ses plateformes.',
  station='Akabanebashi (Toei Ōedo, 5 min de la tour), Onarimon (Toei Mita, 6 min), Daimon (Toei Ōedo et Asakusa, 10 min), Hamamatsuchō (JR Yamanote et Keihin-Tōhoku, 15 min).',
  practical={'Tokyo Tower': 'Main Deck (150 m) de 9 h à 23 h, dernière entrée 22 h 30. Tarif non vérifié.'},
  keywords='tokyo tower tour zojoji zojo-ji temple shiba parc sangedatsumon',
  source=[gt('southern-tokyo/tokyo-tower-and-around', 'Tokyo Tower (1958, 333 m, plateformes à 150 et 250 m, Fuji visible par temps clair), Zōjō-ji fondé en 1393, parc de Shiba, stations et temps de marche.'),
          {'url': 'https://www.tokyotower.co.jp/en/price/', 'read': READ, 'what': 'Site de la Tokyo Tower : horaires du Main Deck affichés le 3 décembre 2026.'},
          SUN],
  photos=[('Main Hall and Tokyo Tower', 'Le pavillon principal du Zōjō-ji et la Tokyo Tower, en janvier'),
          ('2018 Zōjō-ji 2', 'Le Zōjō-ji par ciel bleu'),
          ('Zojo-ji sanmon', 'La porte Sangedatsumon du Zōjō-ji'),
          ('from below at night', 'La tour éclairée, vue d’en bas', '50% 45%'),
          ('seen from Shiba Park', 'La tour depuis le parc de Shiba, en hiver', '50% 55%')])

quartier('odaiba', name='Odaiba', ja='お台場', hook='la baie, le Rainbow Bridge et la ville en face', lat=35.63108, lon=139.77735,
  coordinateSource='OpenStreetMap relation/13893938 (parc marin d’Odaiba, Wikidata Q5368576) via Nominatim',
  why='Une île artificielle de la baie de Tokyo, créée dans les années 1850 pour défendre la ville, devenue quartier de loisirs. Son intérêt pour la photo est le recul : depuis la plage du parc marin, on a le Rainbow Bridge et toute la ligne des tours de l’autre côté de l’eau. S’y ajoutent une réplique de la statue de la Liberté et l’immeuble de Fuji TV.',
  shoot='Le Rainbow Bridge depuis la plage ou la promenade, la Tokyo Tower derrière. La statue de la Liberté devant le pont. Au crépuscule, les silhouettes des promeneurs sur le sable. Le Yurikamome, train aérien, donne une autre vue du pont.',
  when='En fin de journée : le soleil se couche au sud-ouest, à gauche du pont vu de la plage, puis le pont et la ville s’allument en face. C’est un lieu d’heure bleue et de pose longue (à poser sur une rambarde à défaut de trépied).',
  december='Coucher du soleil vers 16 h 30. Depuis mars 2026, un spectacle de fontaines gratuit, Tokyo Aqua Symphony, joue chaque jour au parc marin, éclairé après le coucher du soleil (horaires sur son site officiel, non vérifiés ici). Les éclairages spéciaux du pont et les événements de décembre n’ont pas été vérifiés.',
  station='Odaiba-kaihinkōen (Yurikamome) ; Tokyo Teleport (ligne Rinkai) ; bateau-bus depuis Asakusa ou Hinode.',
  keywords='odaiba rainbow bridge baie plage statue de la liberté fuji tv yurikamome fontaines',
  source=[gt('southern-tokyo/odaiba', 'île créée dans les années 1850, Rainbow Bridge de nuit, statue de la Liberté, immeuble Fuji TV, Tokyo Aqua Symphony (ouvert en mars 2026, gratuit, chaque jour), Yurikamome, ligne Rinkai et bateaux-bus.'), SUN],
  photos=[('Rainbow Bridge by night seen from Odaiba side', 'Le Rainbow Bridge de nuit, depuis Odaiba'),
          ('Views of Rainbow Bridge and Tokyo Tower', 'Le Rainbow Bridge et la Tokyo Tower, de nuit'),
          ('Odaiba Marine Park (52651882267)', 'La plage du parc marin un 25 décembre, le pont au fond'),
          ('Statue of Liberty', 'La statue de la Liberté d’Odaiba devant le Rainbow Bridge'),
          ('Odaiba beach at dusk', 'Le parc marin en fin de journée')])

quartier('tsukiji', name='Tsukiji', ja='築地', hook='le marché extérieur, serré et bruyant', lat=35.66539, lon=139.77047,
  coordinateSource='OpenStreetMap way/606978548 (marché extérieur de Tsukiji, Wikidata Q859471) via Nominatim',
  why='Jusqu’en 2018, Tsukiji abritait un des marchés aux poissons les plus célèbres du monde. Le marché de gros est parti à Toyosu, mais le marché extérieur est resté : des centaines de boutiques dans quelques rues étroites, poisson, coquillages, algues, couteaux, et des comptoirs de sushi ouverts tôt. À côté, le temple Tsukiji Hongan-ji, bâti en 1934 dans un style inspiré de l’Inde.',
  shoot='Les allées pleines : visages, tabliers, caisses, prix au feutre, au 50 mm et de près. Les étals vus de haut, pour la couleur. La façade de pierre du Hongan-ji, de face. Les images de la grande halle et des enchères au thon datent d’avant 2018 : ce marché-là n’est plus ici.',
  when='Le matin : c’est là que le marché vit (le guide officiel parle de sushi au petit-déjeuner). Sur la photo prise un soir de juin à 18 h 30, les rideaux sont baissés.',
  december='Le site du marché prévient que décembre est son mois le plus chargé, avec les achats pour les repas du Nouvel An : foule dense, comme sur les photos du 29 décembre 2011. Il demande de ne pas manger en marchant. Beaucoup de boutiques ferment les jours de fermeture du marché de gros : regarder le calendrier du site avant d’y aller.',
  station='Tsukiji (métro Hibiya), Tsukijishijō (Toei Ōedo), Higashi-Ginza (métro Hibiya, Toei Asakusa) ; dix minutes à pied depuis Ginza.',
  keywords='tsukiji marché poisson jogai outer market hongan-ji honganji sushi matin',
  source=[gt('central-tokyo/tsukiji', 'marché intérieur parti à Toyosu fin 2018, marché extérieur toujours en place, Tsukiji Hongan-ji (1934), stations, dix minutes à pied de Ginza.'),
          {'url': 'https://www.tsukiji.or.jp/english/', 'read': READ, 'what': 'Site du marché extérieur, en anglais : décembre très chargé (achats du Nouvel An), ne pas manger en marchant.'},
          {'url': 'https://www.tsukiji.or.jp/', 'read': READ, 'what': 'Site du marché extérieur, en japonais : calendrier des jours de fermeture. Les heures d’ouverture des boutiques n’ont pas été vérifiées.'}],
  photos=[('Tsukiji Outer Market -06', 'Une rue du marché extérieur, le 29 décembre 2011'),
          ('Tsukiji Outer Market -02', 'La foule des achats de fin d’année, le 29 décembre 2011'),
          ('Tsukiji Outer Market -05', 'Le marché extérieur, le 29 décembre 2011'),
          ('Tsukiji Outer Market 2', 'Un étal de crabes et de coquillages'),
          ('Tsukiji Honganji', 'Le temple Tsukiji Hongan-ji'),
          ('Alleyway', 'Une ruelle du marché un soir de pluie, rideaux baissés')])

quartier('nakameguro', name='Nakameguro et Daikanyama', ja='中目黒・代官山', hook='une rivière en canal, des rues calmes', lat=35.64414, lon=139.69883,
  coordinateSource='OpenStreetMap node/243887391 (gare de Nakameguro, Wikidata Q1132605) via Nominatim',
  why='La Meguro coule dans un canal de béton bordé de cerisiers, de cafés et de petites boutiques : c’est l’axe de Nakameguro. Sous les voies, 700 m de bars et de magasins (Nakameguro Kōkashita). À dix minutes à pied, Daikanyama : rues arborées, boutiques, et la librairie Tsutaya de T-Site, trois pavillons reliés entre eux.',
  shoot='La rivière dans l’axe depuis les petits ponts : murs de béton, branches qui se rejoignent, reflets. Les devantures ouvertes sur le quai. Le bâtiment du Starbucks Reserve Roastery, dessiné par Kengo Kuma. À Daikanyama, les façades et les terrasses de T-Site.',
  when='En journée, par beau temps. Le quartier est surtout connu pour ses cerisiers en fleur, fin mars et début avril ; le reste de l’année il est calme.',
  december='Pas de fleurs : des branches nues et les dernières feuilles rousses, comme sur les photos prises un 8 décembre. Le soleil bas laisse vite le canal à l’ombre : y aller en milieu de journée. Aucune illumination d’hiver n’a pu être vérifiée ici pour cette année.',
  station='Nakameguro (Tōkyū Tōyoko, métro Hibiya) ; Daikanyama (Tōkyū Tōyoko), à 10 min à pied de Nakameguro et 15 min de Shibuya.',
  keywords='meguro rivière canal cerisiers daikanyama t-site tsutaya starbucks roastery kengo kuma koukashita',
  source=[gt('southern-tokyo/nakameguro', 'rivière Meguro et ses cerisiers (fin mars, début avril), Nakameguro Kōkashita (700 m sous les voies), Starbucks Reserve Roastery dessiné par Kengo Kuma, lignes de la gare.'),
          gt('western-tokyo/daikanyama', 'rues arborées et boutiques, Daikanyama Tsutaya Books (T-Site, trois bâtiments reliés), accès et temps de marche.'), SUN],
  photos=[('near Nakameguro 8', 'La Meguro un 8 décembre : dernières feuilles rousses'),
          ('near Nakameguro 4', 'Le canal de la Meguro, un 8 décembre', '50% 55%'),
          ('Daikanyama T-Site (52501525906)', 'Une terrasse de Daikanyama T-Site', '50% 45%'),
          ('Streetview in Daikanyama', 'La librairie Tsutaya de Daikanyama, en fin de journée'),
          ('Starbucks Reserve Roastery Tokyo - Sep 09 2019', 'Le Starbucks Reserve Roastery de Nakameguro')])

quartier('shimokitazawa', name='Shimokitazawa', ja='下北沢', hook='fripes, petites rues, fils électriques', lat=35.65963, lon=139.66741,
  coordinateSource='OpenStreetMap way/31856617 (下北沢南口商店街, rue commerçante de la sortie sud) via Nominatim',
  why='Un quartier bas et serré, à quelques minutes de Shinjuku et de Shibuya : friperies, librairies, magasins de musique, cafés et bars, dans des rues étroites où l’on marche au milieu de la chaussée. Il ne s’anime vraiment qu’à partir de midi. Autour de la gare refaite, de nouveaux ensembles, Mikan Shimokita et Reload, ce dernier sur l’ancienne emprise des voies Odakyū.',
  shoot='Les rues commerçantes pleines d’enseignes, de poteaux et de fils. Les portants de vêtements sortis dehors et les marchés de fripes en plein air. Les fresques et les devantures peintes, comme celle du Shimokita Garage Department (grand magasin Toyo). Le soir, les vitrines éclairées dans les rues calmes.',
  when='L’après-midi pour la foule et les fripes, le début de soirée pour les lumières. Le matin, le quartier dort.',
  december='Nuit vers 17 h : les deux ambiances, jour puis soir, tiennent dans le même après-midi.',
  station='Shimo-Kitazawa (Odakyū, Keiō Inokashira) ; 7 min de Shinjuku par l’Odakyū.',
  keywords='shimokita fripes vintage friperies librairies musique cafés reload mikan',
  source=[gt('western-tokyo/shimokitazawa', 'quartier bohème de fripes, librairies, magasins de musique et cafés, qui s’anime à partir de midi ; Mikan Shimokita et Reload ; lignes de la gare.'), SUN],
  photos=[('Shimokitazawa Street (2026', 'Une rue de Shimokitazawa, un soir de février 2026'),
          ('Walk in Shimokitazawa 5', 'Une rue commerçante en plein après-midi'),
          ('Walk in Shimokitazawa 6', 'Portants de fripes en plein air'),
          ('Street Mural', 'La fresque du Shimokita Garage Department (grand magasin Toyo), le soir'),
          ('Dense Street', 'Une rue commerçante de Shimokitazawa (2013)')])

quartier('ikebukuro', name='Ikebukuro', ja='池袋', hook='la gare, les enseignes, la vue de Sunshine 60', lat=35.73076, lon=139.71314,
  coordinateSource='OpenStreetMap node/2203471943 (Ikebukuro Station East Exit, arrêt de bus de la sortie est) via Nominatim',
  why='Un des grands nœuds de transport de la ville, que le guide officiel décrit comme un quartier dynamique et sans façons. La gare est prise entre deux grands magasins, Tōbu et Seibu. Côté est, Sunshine City et sa tour de 60 étages ; autour, des rues de restaurants et de cinémas sous des arches d’enseignes. C’est aussi, avec Akihabara, un quartier de boutiques d’anime et de manga.',
  shoot='La sortie est de la gare et sa foule. Les arches d’entrée des rues commerçantes, comme celle de Nishi-ichibangai. Les enseignes de nuit. Depuis l’observatoire du 60e étage de Sunshine 60, la ville à 360° : une nappe d’immeubles bas d’où sortent quelques tours.',
  when='En fin de journée : monter à l’observatoire avant le coucher du soleil, redescendre pour les enseignes allumées.',
  december='Coucher du soleil vers 16 h 30 : monter vers 15 h 45. Le 3 décembre, l’observatoire affichait 11 h à 21 h, dernière entrée 20 h 30.',
  station='Ikebukuro (JR Yamanote, Saikyō et Shōnan-Shinjuku, Tōbu Tōjō, Seibu Ikebukuro, métro Marunouchi, Yūrakuchō et Fukutoshin).',
  practical={'Sunshine 60': 'observatoire Tenbou-Park au 60e étage, à 251 m d’altitude, vue à 360°. Horaires affichés le 3 décembre 2026 : 11 h à 21 h, dernière entrée 20 h 30. Tarif non vérifié.'},
  keywords='ikebukuro sunshine city sunshine 60 observatoire tenbou-park otome road anime seibu tobu',
  source=[gt('northern-tokyo/ikebukuro', 'quartier « dynamique et terre à terre », grands magasins Tōbu et Seibu, Sunshine City et son observatoire au 60e étage (251 m d’altitude, 360°), boutiques d’anime, lignes de la gare.'),
          {'url': 'https://sunshinecity.jp/en/observatory/', 'read': READ, 'what': 'Sunshine 60 Observatory Tenbou-Park, en anglais : horaires du jour affichés le 3 décembre 2026.'},
          SUN],
  photos=[('2024-05 099', 'L’arche d’entrée de Nishi-ichibangai'),
          ('east exit close up', 'La sortie est de la gare'),
          ('Sunshine City entrance', 'L’entrée de Sunshine City, le soir'),
          ('View of the Tokyo skyline from the top of Sunshine City', 'La ville au crépuscule, depuis le sommet de Sunshine City'),
          ('Ikebukuro at night - panoramio', 'Enseignes d’Ikebukuro, de nuit (2007)')])

quartier('kagurazaka', name='Kagurazaka', ja='神楽坂', hook='ruelles pavées, lanternes, ancien quartier de geishas', lat=35.70141, lon=139.73946,
  coordinateSource='OpenStreetMap way/1270865653 (temple Zenkoku-ji, Wikidata Q11418909) via Nominatim',
  why='Une rue en pente et, de part et d’autre, un réseau de ruelles pavées. C’est un ancien quartier de geishas, où des restaurants traditionnels aux enseignes discrètes (ryōtei) voisinent avec des tables françaises. Au milieu de la rue principale, le temple rouge Zenkoku-ji, dédié à Bishamonten. Les ruelles Kakurenbo Yokochō et Hyōgo Yokochō ont gardé leurs pavés et leurs palissades de bois noir.',
  shoot='Les ruelles pavées à la tombée du jour : lanternes, rideaux noren, palissades noires, un passant de dos. Les devantures éclairées des petits restaurants. Le Zenkoku-ji, rouge vif entre les immeubles.',
  when='Entre chien et loup, quand les lanternes sont allumées et qu’il reste du bleu dans le ciel. Le week-end, la rue principale est fermée aux voitures.',
  december='Heure bleue entre 16 h 45 et 17 h 15 environ : arriver vers 16 h, repérer les ruelles de jour, photographier quand les lanternes s’allument.',
  station='Kagurazaka (métro Tōzai) ; Iidabashi (JR Chūō-Sōbu, métro, Toei Ōedo), en bas de la rue ; Ushigome-Kagurazaka (Toei Ōedo).',
  keywords='kagurazaka ruelles pavés geisha ryotei zenkoku-ji bishamonten kakurenbo yokocho hyogo yokocho iidabashi',
  source=[gt('central-tokyo/kagurazaka', 'ancien quartier de geishas, ruelles pavées Kakurenbo Yokochō et Hyōgo Yokochō, temple Zenkoku-ji, rue principale fermée aux voitures le week-end, stations.'), SUN],
  photos=[('DSC04447', 'Kakurenbo Yokochō, ruelle pavée, à la tombée du jour'),
          ('DSC04547', 'Une ruelle de Kagurazaka, le soir'),
          ('DSC04489', 'Un restaurant éclairé au coin d’une ruelle'),
          ('Zenkoku-ji', 'Le temple Zenkoku-ji'),
          ('Kagurazaka (52364367900)', 'Kagurazaka, en fin d’après-midi')])

quartier('koenji', name='Kōenji', ja='高円寺', hook='galeries marchandes, fripes, petits bars', lat=35.70459, lon=139.64906,
  coordinateSource='OpenStreetMap way/702156692 (KOENJI pal, galerie marchande Pal) via Nominatim',
  why='Un quartier de la ligne Chūō resté local : des galeries marchandes et des rues commerçantes (Pal, Look, Junjō, Nakadōri), des friperies, des bars minuscules et des salles de concert où le punk est chez lui. Rien de monumental : tout se passe à hauteur de rue.',
  shoot='L’entrée de la galerie Pal et son toit vitré. Les abords de la gare de nuit, enseignes et carrefour. Les devantures de bars et de friperies : détails bricolés, vélos, plantes. Le soir, les ruelles autour des izakaya.',
  when='En fin d’après-midi pour les fripes ouvertes, puis le soir, quand les rues se remplissent d’habitants venus manger et boire.',
  december='Nuit vers 17 h. Une photo de novembre 2017 montre des décorations de Noël à l’entrée de la galerie Pal ; non vérifié pour cette année. La grande fête du quartier, l’Awa Odori, a lieu fin août.',
  station='Kōenji (JR Chūō, environ 15 min de Shinjuku) ; Shin-Kōenji (métro Marunouchi) à 15 min à pied.',
  keywords='koenji pal look junjo fripes vintage punk izakaya chuo awa odori',
  source=[gt('western-tokyo/koenji', 'rues commerçantes Pal, Look, Junjō et Nakadōri, fripes, bars et salles de concert (punk), Awa Odori le dernier week-end d’août, accès par la ligne Chūō.'), SUN],
  photos=[('At Kōenji Station', 'Devant la gare de Kōenji, côté nord, de nuit'),
          ('Koenji pal 2019', 'L’entrée de la galerie marchande Pal'),
          ('Steppen Stone', 'Un bar de Kōenji-kita, le soir'),
          ('Koenji Street Scene', 'Une devanture bricolée, à Kōenji'),
          ('Christmas illuminations', 'Décorations de Noël à l’entrée de la galerie Pal, en novembre 2017')])

doc = {
  'schema': 'tokyo-carte-quartiers/1',
  'note': 'Calque « Quartiers en photo » de la carte de Tokyo : les grands quartiers à photographier, chacun avec ce qu’il est, quoi photographier, quand, ce que décembre change, sa station et quelques photos. Pour ajouter ou corriger un quartier, modifier ce fichier seul (index.html le lit tel quel) : `name`, `ja`, `hook` (la ligne courte), `lat`/`lon` avec `coordinateSource`, les textes `why`, `shoot`, `when`, `december`, `station`, `practical` (libellé : texte), `keywords` (mots pour la recherche), `source` (pages lues, avec la date) et `photos`. Chaque photo vient de Wikimedia Commons : `thumb` (vignette de 500 px affichée dans la fiche), `full` (1280 px, ouverte au toucher), `page` (page du fichier, pour le crédit), `author`, `license`, `licenseUrl`, `date` de prise de vue, `caption`, et `focus` si le cadrage de la vignette doit être déplacé (valeur CSS object-position). Auteur, licence et adresses des images sont ceux que renvoie l’API de Commons (action=query, prop=imageinfo) ; les photos ne sont pas copiées dans ce dépôt.',
  'read': READ,
  'quartiers': Q,
}
json.dump(doc, open(OUT, 'w'), ensure_ascii=False, indent=2)
open(OUT, 'a').write('\n')
print(len(Q), 'quartiers,', sum(len(q['photos']) for q in Q), 'photos')
