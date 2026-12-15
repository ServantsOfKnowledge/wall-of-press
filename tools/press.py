"""Hand-picked list of newspaper and press archives, printing houses, type foundries and print museums for the Wall. Writes data/press.json.

Each row: id, name, kind, city, country, region, lat, lon, founded, url, about, events.
Coordinates are city or building level. Event months are the usual month; `when` is only set where a dated
announcement was checked. Ongoing ways to take part have no month. Written from memory: check before relying on a detail.
"""
import json, sys

SA, EA, EU, NA, LA, AF, OC = 'South Asia', 'East and Southeast Asia', 'Europe', 'North America', 'Latin America', 'Africa and the Middle East', 'Oceania'

def E(t, k, m=None, when=None, u=None):
    return {k2: v for k2, v in dict(t=t, k=k, m=m, when=when, u=u).items() if v is not None}

OPEN = E('Open to researchers and readers', 'open')
MUSEUM = E('Open to visitors', 'open')
READ = E('Read old newspapers online', 'online')
FIX = E('Correct the text of old newspapers online', 'volunteer')

A = [
 # South Asia
 ('mumbai-samachar', 'Mumbai Samachar', 'newspaper', 'Mumbai', 'India', SA, 18.9322, 72.8347, 1822, 'https://bombaysamachar.com',
  'A Gujarati daily started by Fardunjee Marzban in 1822, still printed from its red building at Horniman Circle in the Fort.', []),
 ('kesari-wada', 'Kesari Wada', 'newspaper', 'Pune', 'India', SA, 18.5136, 73.8530, 1881, None,
  'The house in Narayan Peth where Lokmanya Tilak edited the Marathi paper Kesari; the paper is still published from here, with a museum of Tilak’s life.', [MUSEUM]),
 ('the-hindu', 'The Hindu Archives', 'newspaper', 'Chennai', 'India', SA, 13.0569, 80.2620, 1878, 'https://www.thehindu.com',
  'The archive and photo library of the English daily started in Madras in 1878, kept at Kasturi Buildings on Anna Salai.', [READ]),
 ('deccan-herald', 'Deccan Herald and Prajavani', 'newspaper', 'Bengaluru', 'India', SA, 12.9752, 77.6057, 1948, 'https://www.deccanherald.com',
  'Bengaluru’s English and Kannada dailies, both started in 1948 on MG Road, with decades of the city’s news and photographs in their library.', []),
 ('pmml', 'Prime Ministers’ Museum and Library', 'newspaper', 'New Delhi', 'India', SA, 28.6025, 77.1995, 1964, 'https://www.pmml.nic.in',
  'The former Nehru Memorial Museum and Library at Teen Murti, with one of India’s largest runs of newspapers on microfilm.', [OPEN]),
 ('basel-mission-press', 'Basel Mission Press', 'printing', 'Mangaluru', 'India', SA, 12.8700, 74.8430, 1841, None,
  'The mission press at Balmatta that printed Mangalooru Samachara, the first Kannada newspaper, in 1843, and Ferdinand Kittel’s Kannada–English dictionary.', []),
 ('gundert', 'Gundert Bungalow', 'museum', 'Thalassery', 'India', SA, 11.7700, 75.4900, None, None,
  'The house at Illikkunnu where Hermann Gundert lived, wrote a Malayalam dictionary and grammar and printed Rajyasamacharam, the first Malayalam newspaper, in 1847.', [MUSEUM]),
 ('cms-press', 'CMS Press', 'printing', 'Kottayam', 'India', SA, 9.5850, 76.5220, 1821, None,
  'The Church Mission Society press where Benjamin Bailey cut Malayalam type by hand and printed the first Malayalam books in Kerala.', []),
 ('mannanam', 'St. Joseph’s Press, Mannanam', 'printing', 'Mannanam', 'India', SA, 9.6300, 76.5300, 1846, None,
  'The press set up by Kuriakose Elias Chavara, the first in Kerala built and run by Keralites, which printed the newspaper Nasrani Deepika.', []),
 ('malayala-manorama', 'Malayala Manorama', 'newspaper', 'Kottayam', 'India', SA, 9.5916, 76.5222, 1888, 'https://www.manoramaonline.com',
  'The Malayalam daily started in Kottayam in 1888, one of the most read newspapers in India.', []),
 ('tranquebar', 'Ziegenbalg Museum', 'museum', 'Tharangambadi', 'India', SA, 11.0290, 79.8550, None, None,
  'The house in Tranquebar of Bartholomäus Ziegenbalg, whose mission press printed the first books in an Indian script in India, in Tamil, from 1713.', [MUSEUM]),
 ('serampore', 'Carey Library and Research Centre', 'printing', 'Serampore', 'India', SA, 22.7505, 88.3406, 1800, None,
  'At Serampore College on the Hooghly: the books of William Carey’s mission press, which cast type and printed in dozens of Asian languages from 1800.', [OPEN]),
 ('naval-kishore', 'Munshi Newal Kishore Press', 'printing', 'Lucknow', 'India', SA, 26.8467, 80.9462, 1858, None,
  'Once the largest press in Asia, it printed thousands of books in Urdu, Persian, Hindi and Sanskrit, and the Oudh Akhbar newspaper.', []),
 ('gita-press', 'Gita Press', 'printing', 'Gorakhpur', 'India', SA, 26.7606, 83.3732, 1923, 'https://www.gitapress.org',
  'A press that prints Hindu scriptures in many Indian languages and sells them at low prices; visitors can see the Leela Chitra Mandir gallery.', [MUSEUM]),
 ('navajivan', 'Navajivan Press', 'printing', 'Ahmedabad', 'India', SA, 23.0395, 72.5770, 1919, 'https://www.navajivantrust.org',
  'The press Gandhi founded to print his journals and books; it still prints, and has a café and art space in its old press hall.', [MUSEUM]),
 ('mpp', 'Madan Puraskar Pustakalaya', 'newspaper', 'Lalitpur', 'Nepal', SA, 27.6770, 85.3170, 1955, 'https://www.mpp.org.np',
  'The largest archive of the Nepali language, with Nepali newspapers and magazines going back over a century.', [OPEN]),
 ('saoa', 'South Asia Open Archives', 'digital', 'Online', 'India', SA, 20.5937, 78.9629, 2018, 'https://www.jstor.org/site/saoa/',
  'A free online collection of South Asian newspapers, periodicals and books, built by libraries around the world.', [READ]),
 # East and Southeast Asia
 ('cheongju', 'Cheongju Early Printing Museum', 'museum', 'Cheongju', 'South Korea', EA, 36.6497, 127.4702, 1992, None,
  'On the site of Heungdeoksa temple, where the Jikji, the oldest surviving book printed with movable metal type, was made in 1377.', [MUSEUM, E('Jikji Korea festival', 'festival', 9)]),
 ('haeinsa', 'Haeinsa Janggyeong Panjeon', 'printing', 'Hapcheon', 'South Korea', EA, 35.8013, 128.0977, 1398, None,
  'The halls at Haeinsa temple that keep the Tripitaka Koreana, the Buddhist canon carved on woodblocks in the 13th century; a World Heritage Site.', [MUSEUM]),
 ('dege', 'Dege Parkhang', 'printing', 'Dege', 'China', EA, 31.8060, 98.5810, 1729, None,
  'The Sutra Printing House of Dege, where monks still print Tibetan scriptures by hand from carved woodblocks.', [MUSEUM]),
 ('china-printing', 'China Printing Museum', 'museum', 'Beijing', 'China', EA, 39.7290, 116.3350, 1996, None,
  'A museum of printing from Chinese woodblocks and Bi Sheng’s movable type to the computer typesetting of Wang Xuan.', [MUSEUM]),
 ('printing-tokyo', 'Printing Museum, Tokyo', 'museum', 'Tokyo', 'Japan', EA, 35.7020, 139.7423, 2000, 'https://www.printing-museum.org',
  'Toppan’s museum of printing, with a working letterpress studio where visitors can set type and print.', [MUSEUM, E('Letterpress workshops', 'open')]),
 ('newspark', 'Japan Newspaper Museum (NEWSPARK)', 'museum', 'Yokohama', 'Japan', EA, 35.4459, 139.6413, 2000, 'https://newspark.jp',
  'A museum of newspapers in Yokohama, where Japan’s first daily paper was published in 1871.', [MUSEUM]),
 ('newspapersg', 'NewspaperSG', 'digital', 'Singapore', 'Singapore', EA, 1.2976, 103.8545, None, 'https://eresources.nlb.gov.sg/newspapers/',
  'The National Library of Singapore’s online archive of Singapore and Malaya newspapers since 1831.', [READ]),
 # Europe
 ('gutenberg', 'Gutenberg Museum', 'museum', 'Mainz', 'Germany', EU, 49.9996, 8.2754, 1900, 'https://www.gutenberg-museum.de',
  'The museum of printing in Gutenberg’s own city, with a working copy of his press and printing shown every day.', [MUSEUM, E('Johannisnacht, Mainz’s festival for Gutenberg', 'festival', 6)]),
 ('plantin', 'Museum Plantin-Moretus', 'printing', 'Antwerp', 'Belgium', EU, 51.2181, 4.3976, 1555, 'https://www.museumplantinmoretus.be',
  'The house and workshop of Christophe Plantin’s printing firm, which ran here for three centuries; a World Heritage Site.', [MUSEUM]),
 ('st-bride', 'St Bride Library', 'printing', 'London', 'United Kingdom', EU, 51.5137, -0.1056, 1895, 'https://www.sbf.org.uk',
  'A library of printing and typography off Fleet Street, the old home of Britain’s newspapers.', [OPEN, E('Talks and type events', '')]),
 ('bna', 'British Newspaper Archive', 'digital', 'London', 'United Kingdom', EU, 51.5290, -0.1270, 2011, 'https://www.britishnewspaperarchive.co.uk',
  'The British Library’s newspapers put online with Findmypast: millions of pages from three centuries.', [READ]),
 ('smail', 'Robert Smail’s Printing Works', 'letterpress', 'Innerleithen', 'United Kingdom', EU, 55.6195, -3.0629, 1866, None,
  'A Victorian jobbing printer in the Scottish Borders, kept working by the National Trust for Scotland; visitors can set type by hand.', [MUSEUM]),
 ('lyon', 'Musée de l’Imprimerie et de la Communication graphique', 'museum', 'Lyon', 'France', EU, 45.7640, 4.8357, 1964, 'https://www.imprimerie.lyon.fr',
  'Lyon’s museum of printing, in the city that was one of the great printing centres of the 16th century.', [MUSEUM]),
 ('retronews', 'RetroNews', 'digital', 'Paris', 'France', EU, 48.8337, 2.3758, 2016, 'https://www.retronews.fr',
  'The Bibliothèque nationale de France’s site for French newspapers since 1631, built on Gallica.', [READ]),
 ('leipzig', 'Museum für Druckkunst', 'letterpress', 'Leipzig', 'Germany', EU, 51.3310, 12.3620, 1994, 'https://www.druckkunst-museum.de',
  'A working museum of printing in Leipzig’s old printing quarter, where type is still cast and printed on historic machines.', [MUSEUM]),
 ('klingspor', 'Klingspor Museum', 'museum', 'Offenbach am Main', 'Germany', EU, 50.1060, 8.7660, 1953, None,
  'A museum of modern book art, type design and lettering, named after the Klingspor type foundry of Offenbach.', [MUSEUM]),
 ('ifz-dortmund', 'Institut für Zeitungsforschung', 'newspaper', 'Dortmund', 'Germany', EU, 51.5136, 7.4653, 1926, None,
  'The city of Dortmund’s institute for newspaper research, with a large collection of German newspapers since the 17th century.', [OPEN]),
 ('wadgassen', 'Deutsches Zeitungsmuseum', 'museum', 'Wadgassen', 'Germany', EU, 49.2640, 6.7870, 2005, None,
  'Germany’s newspaper museum, in a former abbey in the Saarland.', [MUSEUM]),
 ('anno', 'ANNO: Austrian Newspapers Online', 'digital', 'Vienna', 'Austria', EU, 48.2066, 16.3664, 2003, 'https://anno.onb.ac.at',
  'The Austrian National Library’s free archive of historic newspapers and magazines.', [READ]),
 ('delpher', 'Delpher', 'digital', 'The Hague', 'Netherlands', EU, 52.0812, 4.3270, 2013, 'https://www.delpher.nl',
  'The KB’s free archive of Dutch newspapers, books and magazines since the 17th century.', [READ]),
 ('digi-fi', 'Digi, National Library of Finland', 'digital', 'Helsinki', 'Finland', EU, 60.1700, 24.9500, None, 'https://digi.kansalliskirjasto.fi',
  'Finland’s digitised newspapers and journals since 1771, free to read and to correct.', [READ, FIX]),
 ('hemeroteca-madrid', 'Hemeroteca Municipal de Madrid', 'newspaper', 'Madrid', 'Spain', EU, 40.4276, -3.7105, 1918, None,
  'Madrid’s city newspaper library in the Conde Duque barracks, with Spanish papers since the 17th century.', [OPEN]),
 ('bodoni', 'Museo Bodoniano', 'museum', 'Parma', 'Italy', EU, 44.8037, 10.3279, 1963, None,
  'The museum of Giambattista Bodoni, printer to the Duke of Parma, in the Palazzo della Pilotta.', [MUSEUM]),
 ('tipoteca', 'Tipoteca Italiana', 'museum', 'Cornuda', 'Italy', EU, 45.8310, 12.0050, 1995, 'https://www.tipoteca.it',
  'A museum of type and printing in a former mill, with metal and wood type from Italian foundries and a working print shop.', [MUSEUM]),
 ('soncino', 'Museo della Stampa', 'museum', 'Soncino', 'Italy', EU, 45.4000, 9.8720, None, None,
  'In the town that gave its name to the Soncino family, who printed some of the first Hebrew books in the 15th century.', [MUSEUM]),
 ('porto', 'Museu Nacional da Imprensa', 'museum', 'Porto', 'Portugal', EU, 41.1465, -8.5850, 1997, None,
  'Portugal’s museum of the press and printing, with old presses that are still worked for visitors.', [MUSEUM]),
 ('basel-paper', 'Basler Papiermühle', 'museum', 'Basel', 'Switzerland', EU, 47.5545, 7.6015, 1980, 'https://www.papiermuseum.ch',
  'The Swiss Museum of Paper, Writing and Printing in a medieval mill, where visitors make paper, set type and print.', [MUSEUM]),
 # North America
 ('chronicling', 'Chronicling America', 'digital', 'Washington, DC', 'United States', NA, 38.8887, -77.0047, 2007, 'https://chroniclingamerica.loc.gov',
  'The Library of Congress’s free archive of historic American newspapers, built with libraries in every state.', [READ]),
 ('aas', 'American Antiquarian Society', 'newspaper', 'Worcester', 'United States', NA, 42.2753, -71.8076, 1812, 'https://www.americanantiquarian.org',
  'A research library that holds the largest collection of American newspapers printed before 1877.', [OPEN]),
 ('crl', 'Center for Research Libraries', 'newspaper', 'Chicago', 'United States', NA, 41.7900, -87.6000, 1949, 'https://www.crl.edu',
  'A library of libraries in Chicago, with foreign and historic newspapers from around the world, India among them.', [OPEN, READ]),
 ('hamilton', 'Hamilton Wood Type and Printing Museum', 'letterpress', 'Two Rivers', 'United States', NA, 44.1530, -87.5670, 1999, 'https://woodtype.org',
  'The museum of the Hamilton company, which made wood type for American posters and newspapers, with working presses.', [MUSEUM, E('Wayzgoose, a gathering of letterpress printers', 'festival', 11)]),
 ('mh-type', 'M&H Type', 'foundry', 'San Francisco', 'United States', NA, 37.8010, -122.4580, 1915, 'https://arionpress.com',
  'A hot-metal type foundry, now part of Arion Press in the Presidio, that still casts type on Monotype machines.', [E('Tours of the foundry and press', 'open')]),
 ('hatch', 'Hatch Show Print', 'letterpress', 'Nashville', 'United States', NA, 36.1580, -86.7760, 1879, 'https://hatchshowprint.com',
  'A letterpress poster shop that has printed posters for circuses, country music and blues shows since 1879, from its own wood type.', [MUSEUM, E('Letterpress workshops', 'open')]),
 ('museum-printing', 'Museum of Printing', 'museum', 'Haverhill', 'United States', NA, 42.7762, -71.0773, 1978, 'https://museumofprinting.org',
  'A museum of printing and typesetting machines, from hand presses to Linotypes and phototypesetters.', [MUSEUM]),
 ('ipm', 'International Printing Museum', 'museum', 'Carson', 'United States', NA, 33.8300, -118.2600, 1988, 'https://printmuseum.org',
  'A museum of antique presses near Los Angeles, with printing shown to school groups and visitors.', [MUSEUM]),
 # Latin America
 ('primera-imprenta', 'Casa de la Primera Imprenta de América', 'museum', 'Mexico City', 'Mexico', LA, 19.4353, -99.1310, None, None,
  'The house near the Zócalo where Juan Pablos set up the first printing press in the Americas in 1539.', [MUSEUM]),
 ('hemeroteca-mexico', 'Hemeroteca Nacional de México', 'newspaper', 'Mexico City', 'Mexico', LA, 19.3133, -99.1848, 1944, 'https://www.hndm.unam.mx',
  'UNAM’s national newspaper library, with Mexican papers since the 18th century, many of them online.', [OPEN, READ]),
 ('hdb', 'Hemeroteca Digital Brasileira', 'digital', 'Rio de Janeiro', 'Brazil', LA, -22.9097, -43.1753, 2012, 'https://bndigital.bn.gov.br/hemeroteca-digital/',
  'The National Library of Brazil’s free archive of Brazilian newspapers and magazines.', [READ]),
 # Africa and the Middle East
 ('phoenix', 'Phoenix Settlement', 'printing', 'Durban', 'South Africa', AF, -29.7000, 30.9700, 1904, None,
  'The farm at Inanda where Gandhi moved the press of his newspaper Indian Opinion in 1904; his house and the press are kept as a museum.', [MUSEUM]),
 ('lovedale', 'Lovedale Press', 'printing', 'Alice', 'South Africa', AF, -32.7900, 26.8300, 1823, None,
  'A mission press in the Eastern Cape that printed many of the first books and papers by Black South African writers, in isiXhosa and English.', []),
 ('morija', 'Morija Museum and Archives', 'museum', 'Morija', 'Lesotho', AF, -29.6200, 27.5200, 1956, None,
  'A museum and archive beside the Morija printing works, which has printed in Sesotho since the 1860s, including the paper Leselinyana.', [MUSEUM, OPEN]),
 # Oceania
 ('trove', 'Trove', 'digital', 'Canberra', 'Australia', OC, -35.2966, 149.1295, 2009, 'https://trove.nla.gov.au',
  'The National Library of Australia’s free archive of Australian newspapers, whose text is corrected by volunteers.', [READ, FIX]),
 ('papers-past', 'Papers Past', 'digital', 'Wellington', 'New Zealand', OC, -41.2765, 174.7782, 2001, 'https://paperspast.natlib.govt.nz',
  'The National Library of New Zealand’s free archive of New Zealand newspapers, including papers in te reo Māori.', [READ]),
]

GOV = {'pmml', 'gundert', 'cheongju', 'china-printing', 'newspapersg', 'gutenberg', 'plantin', 'bna', 'lyon', 'retronews', 'klingspor', 'ifz-dortmund', 'wadgassen',
       'anno', 'delpher', 'digi-fi', 'hemeroteca-madrid', 'bodoni', 'chronicling', 'primera-imprenta', 'hemeroteca-mexico', 'hdb', 'trove', 'papers-past'}

DAYS = [
 E('Indian Newspaper Day (29 January)', 'day', 1),
 E('World Book and Copyright Day (23 April)', 'day', 4),
 E('World Press Freedom Day (3 May)', 'day', 5, None, 'https://www.unesco.org/en/days/press-freedom'),
 E('National Press Day, India (16 November)', 'day', 11),
 E('World Day for Audiovisual Heritage (27 October)', 'day', 10),
]
# One thing each place keeps that a visitor would not expect: shown on the Treasures deck, the place of the day and the back of each card.
TREASURE = {
    'gutenberg': 'Copies of the 42-line Gutenberg Bible, printed in Mainz in the 1450s.',
    'plantin': 'The two oldest surviving printing presses in the world, still in the room where they were worked.',
    'cheongju': 'The story of the Jikji, printed with metal type in 1377, decades before Gutenberg; the book itself is in Paris.',
    'haeinsa': 'Over 80,000 carved woodblocks of the Buddhist canon, kept for six centuries in halls that let the air through.',
    'dege': 'Hundreds of thousands of carved woodblocks, still inked and printed by hand every day.',
    'primera-imprenta': 'The site of the first printing press in the Americas, working from 1539.',
    'serampore': 'Bibles, grammars and dictionaries in some forty Asian languages, many of them the first books ever printed in their script.',
    'mumbai-samachar': 'It has come out since 1822: the oldest newspaper in Asia still being published.',
    'hamilton': 'Over a million pieces of wood type, one of the largest collections in the world.',
    'phoenix': 'The press of Gandhi’s Indian Opinion, worked here by the people of the settlement.',
    'bodoni': 'Giambattista Bodoni’s own punches and matrices, the tools of his famous typefaces.',
    'trove': 'Hundreds of millions of lines of newspaper text corrected by volunteers, one line at a time.',
    'basel-mission-press': 'The first Kannada newspaper, Mangalooru Samachara, came off its press in 1843.',
    'kesari-wada': 'The rooms where Tilak edited Kesari, a paper still published from the same house.',
}

APPROX = {'saoa': 'country', 'bna': 'city', 'naval-kishore': 'city', 'gundert': 'city', 'mannanam': 'city', 'tranquebar': 'city', 'dege': 'city',
          'china-printing': 'city', 'crl': 'city', 'mh-type': 'city', 'ipm': 'city', 'phoenix': 'city', 'lovedale': 'city', 'morija': 'city', 'soncino': 'city',
          'basel-mission-press': 'city', 'cms-press': 'city', 'digi-fi': 'city', 'wadgassen': 'city', 'klingspor': 'city', 'porto': 'city', 'tipoteca': 'city'}

def build(out):
    keys = 'id name kind city country region lat lon founded url about events'.split()
    rows = [dict(zip(keys, r)) for r in A]
    ids = [r['id'] for r in rows]
    assert len(ids) == len(set(ids)), 'duplicate id'
    for d in (GOV, TREASURE, APPROX):
        assert not (set(d) - set(ids)), set(d) - set(ids)
    kinds = {'newspaper', 'digital', 'printing', 'museum', 'foundry', 'letterpress', 'press'}  # = KINDS in app.js
    try:  # keep what the weekly Action added (Wikidata id, photo, logo, state, website)
        before = {r['id']: r for r in json.load(open(out))['press']}
    except (OSError, KeyError, ValueError):
        before = {}
    for r in rows:
        assert r['kind'] in kinds, r['id']
        if r['id'] in APPROX: r['approx'] = APPROX[r['id']]
        if r['id'] in TREASURE: r['treasure'] = TREASURE[r['id']]
        r['own'] = 'government' if r['id'] in GOV else 'private'
        assert (r['lat'] is None) == (r['lon'] is None) and (r['lat'] is None or (-90 <= r['lat'] <= 90 and -180 <= r['lon'] <= 180)), r['id']
        for e in r['events']:
            assert e.get('m') is None or 1 <= e['m'] <= 12, r['id']
        for k in ('wikidata', 'photo', 'logo', 'state'):
            if before.get(r['id'], {}).get(k) and not r.get(k): r[k] = before[r['id']][k]
        if not r['url'] and before.get(r['id'], {}).get('url'): r['url'] = before[r['id']]['url']
    json.dump({'press': [{k: v for k, v in r.items() if v is not None} for r in rows], 'days': DAYS}, open(out, 'w'), ensure_ascii=False, separators=(',', ':'))
    print(len(rows), 'press places', len({r['country'] for r in rows}), 'countries')

if __name__ == '__main__':
    build(sys.argv[1] if len(sys.argv) > 1 else 'data/press.json')
