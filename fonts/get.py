"""Downloads the free fonts of the styles (Open Font License, a few Apache) from Google Fonts into fonts/lib.
Overlapping parts of letters are merged, because an outlined letter would show them."""
import os, re, sys, urllib.parse, urllib.request
from concurrent.futures import ProcessPoolExecutor
from fontTools.ttLib import TTFont
from fontTools.ttLib.removeOverlaps import removeOverlaps
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'lib')
# family, or family:axes@values
FONTS = '''Monsieur La Doulaise|Luxurious Script|Imperial Script|Birthstone|Mrs Saint Delafield|Reenie Beanie|Over the Rainbow|Nanum Pen Script|Covered By Your Grace|Rock Salt|Knewave|Solitreo
Abril Fatface|Bodoni Moda:wght@900|Bodoni Moda:ital,wght@1,900|Gloock|Instrument Serif|Instrument Serif:ital@1|Tinos:wght@700|Playfair Display SC:wght@900|Elsie Swash Caps:wght@900|David Libre:wght@700
Marcellus|Cinzel:wght@500|Viaoda Libre|Bellefair|Federo|Shrikhand|Caprasimo|Chango|Chicle|Spicy Rice|Gasoek One|Special Elite|Libre Barcode 39 Text
Six Caps|League Gothic|Sofia Sans Extra Condensed:wght@900|Antonio:wght@700|Archivo:wdth,wght@125,900|Archivo Black|Syne:wght@800|Dela Gothic One|Climate Crisis
Hanken Grotesk:wght@800|Instrument Sans:wght@600|Geist Mono:wght@500|Rajdhani:wght@700|Chakra Petch:wght@600|Secular One|Noto Serif Hebrew:wdth,wght@62.5,900|Noto Sans Hebrew:wdth,wght@62.5,900
Frank Ruhl Libre:wght@700|JetBrains Mono:wght@700|Karantina:wght@700|Suez One|Rubik:wght@700|Rubik:wght@900
Hanken Grotesk:wght@900|Inter Tight:wght@600|Inter Tight:ital,wght@1,800|Pirata One|UnifrakturCook:wght@700|Grenze Gotisch:wght@800|Gaegu:wght@700|Just Me Again Down Here|Sedgwick Ave Display|Unbounded:wght@800|Rethink Sans:wght@800|Archivo:wdth,wght@100,600|Archivo:wdth,wght@125,700|IBM Plex Mono:wght@500|Cormorant Garamond:wght@400|Cormorant Garamond:ital,wght@1,400|Antonio:wght@200|Heebo:wght@900|Heebo:wght@600|Bagel Fat One|Titan One'''.replace('\n', '|').split('|')

def fetch(url):
    # an old browser is given plain .ttf files
    return urllib.request.urlopen(urllib.request.Request(url, headers={'User-Agent': 'Mozilla/4.0'}), timeout=60).read()
def one(spec):
    out = os.path.join(OUT, re.sub(r'\W+', '_', spec) + '.ttf')
    if os.path.exists(out): return
    css = fetch('https://fonts.googleapis.com/css2?family=' + urllib.parse.quote(spec, safe=':@,;')).decode()
    with open(out + '.part', 'wb') as f: f.write(fetch(re.search(r'url\((\S+?\.ttf)\)', css).group(1)))
    font = TTFont(out + '.part')
    if len(font.getGlyphOrder()) < 4000: removeOverlaps(font, ignoreErrors=True)
    font.save(out); os.remove(out + '.part')
if __name__ == '__main__':
    os.makedirs(OUT, exist_ok=True)
    with ProcessPoolExecutor() as ex: list(ex.map(one, FONTS))
    print(len(FONTS), 'fonts in', OUT)
