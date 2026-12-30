"""Studio: extra-wide heavy capitals, small typewriter notes, one mint light. Made for photographers and film makers."""
from styles import S, layer, rgb
G = 'Studio'
def styles(A):
    SNOW, MINT, WARM, INK, GREY = 'f1f3ee', 'a3ff9c', 'f8f5ef', '151412', 'b9beb8'
    # everything rises out of an edge or comes into focus, slowly at the end, and never bounces
    rise = dict(InAnim=A['Behind a Line'], From=1, InTime=1.0, Ease=.15, Stagger=.45)
    focus = dict(InAnim=A['Into Focus'], InTime=1.1, Stagger=.35)
    note = lambda t, c=SNOW, size=.021, **k: layer(k.pop('label', 'Small note'), t, 'IBM Plex Mono Medium', 'Regular', c, size, dict(dict(LetterSpace=.12, LineSpace=1.15, KeepIn=1, By=2, InAnim=A['Soft Fade'], InTime=.7), **k))
    wide = lambda t, size=.14, c=SNOW, **k: layer(k.pop('label', 'Wide word'), t, 'Archivo Expanded', 'Black', c, size, rise, dict(dict(KeepIn=1, By=0, LetterSpace=-.045, LineSpace=.72), **k))
    serif = lambda t, size=.075, c=WARM, st='Regular', **k: layer(k.pop('label', 'Serif line'), t, 'Cormorant Garamond', st, c, size, rise, dict(dict(KeepIn=1, By=2, LetterSpace=-.02, LineSpace=.78), **k))
    return {
    'Wide Opener': S('One extra-wide word across the foot of the picture with small typewriter notes. The opening frame of a sports or travel film.', [
        layer('Wide word', 'SNOW', 'Archivo Expanded', 'Black', SNOW, .2, rise, FillW=.9, FillH=.36, By=0, LetterSpace=-.05, Pin=7, Margin=.05),
        note('FREESTYLE SKI & SNOWBOARD', Pin=1, Align=0, Margin=.055, Delay=.7),
        note('01 / 04', MINT, Pin=3, Align=2, Margin=.055, Delay=.9, label='Counter')], 'photo:snow:.4:.55', 60, G),
    'Speed Light': S('A clear sentence where one word lights up like a lamp. For a promise, a slogan or the reason you make films.', [
        layer('Sentence', 'So you feel\nthe *speed,*\nnot just see it.', 'Archivo', 'SemiBold', SNOW, .066, KeepIn=1, Align=0, Center=(.07, .3), LetterSpace=-.04, LineSpace=.86, By=1, CapMode=4, CapPop=0, InAnim=A['Into Focus'], InTime=.45, **rgb('Acc', MINT), Glow=.55, GlowR=.7),
        note('(THE WORK)', GREY, Align=0, Center=(.07, .3), OffY=.12)], 'photo:jump:.45', 66, G),
    'Shoot Card': S('A chapter title: number, name, place and date, set like the contact page of a photographer. For recaps and portfolios.', [
        note('(SHOOT 03)', GREY, Align=0, Center=(.06, .4), OffY=.055, label='Chapter'),
        wide('ON THE\nRAILS', .125, Align=0, Center=(.06, .4), OffY=-.055, Delay=.15),
        note('ABSOLUT PARK, AUSTRIA\nWINTER 25/26\n*13 FRAMES*', SNOW, Align=0, Center=(.06, .4), OffY=-.18, Delay=.8, label='Place and date', **rgb('Acc', MINT))], 'photo:rail:.45', 62, G),
    'Quiet Serif': S('A fine large serif sentence that rises line by line. For hotels, food, weddings and slow films.', [
        serif('Make guests\nwant to be\nthere.', .1, Align=0, Center=(.07, .68)),
        note('VISUAL DIRECTION', WARM, Align=0, Center=(.075, .68), OffY=.145, Delay=.6)], 'photo:poolside:.12:.45', 60, G),
    'Thin Name': S('A name in tall hair-thin capitals with two wide-spaced words. For signing a film.', [
        layer('Name', 'YOUR NAME', 'Antonio', 'ExtraLight', 'ffffff', .105, focus, KeepIn=1, Align=0, By=0, LetterSpace=.01, Center=(.07, .19), SlowSpread=.12),
        layer('Trade', 'PHOTO  &  FILM', 'Archivo', 'SemiBold', 'ffffff', .021, KeepIn=1, Align=0, LetterSpace=.3, Center=(.075, .19), OffY=-.07, By=2, InAnim=A['Soft Fade'], InTime=.8, Delay=.7)], 'photo:moto:.12:.66', 60, G),
    'Reading Light': S('A paragraph that starts dim and lights up as you read it. For voice-over and honest thoughts.', [
        layer('Paragraph', 'Guests don\'t book rooms.\nThey book a feeling\nthey saw somewhere\nand couldn\'t stop\nthinking about.', 'Cormorant Garamond', 'Regular', WARM, .078, Align=0, LetterSpace=-.015, LineSpace=.8, KeepIn=1, Center=(.07, .3), CapMode=3, CapPop=0, By=1, InAnim=A['Soft Fade'], InTime=.3),
        ], 'photo:bed:.25', 60, G),
    'Frame Count': S('A giant number rolls up next to camera notes. For results, stats and behind the scenes.', [
        wide('39', .3, Align=0, Center=(.055, .34), Count=1, CountTime=1.4, label='Number'),
        note('FRAMES KEPT', MINT, .028, Align=0, Center=(.065, .34), OffY=-.145, Delay=.4),
        note('1/2000   F4   ISO 100\nSONY A7 IV', SNOW, Pin=3, Align=2, Margin=.055, Delay=.9, label='Camera notes')], 'photo:filmer:.28', 62, G),
    'Fast Pass': S('A wide slanted word crosses the picture like a rider and stops dead, with its trail behind it. For action cuts.', [
        layer('Wide word', 'FULL SEND', 'Archivo Expanded', 'Black', SNOW, .12, KeepIn=1, LetterSpace=-.05, Slant=.24, By=3, InAnim=A['Speed Streak'], From=3, InTime=.55, MBlur=1.2, Center=(.5, .3), Rows=2, RowStay=1, RowFade=.75, RowGap=-.1, RowSpeed=0, **rgb('Row', MINT)),
        note('KICKER 02  /  SWITCH BACK 7', MINT, Center=(.5, .3), OffY=.2, Delay=.6)], 'photo:ramp:.25', 55, G),
    'Picture Inside': S('The film shows only through giant wide letters, then the title card holds. For intros and teasers.', [
        layer('Wide letters', 'DUSK', 'Archivo Expanded', 'Black', SNOW, .2, FillW=.92, FillH=.5, LetterSpace=-.05, Strip=3, StripShape=11, StripCut=1, StripTex=0, StripShade=0, StripTime=.05, **rgb('Paper', '050605'), **rgb('PaperB', '050605'), SlowZoom=.35, InAnim=A['None'], By=3),
        note('LAST LIGHT ON THE MOUNTAIN', SNOW, Pin=7, Margin=.06, Delay=.5)], 'photo:dusk', 60, G),
    'Worn Stamp': S('Wide letters printed badly on purpose, with scratches and missing ink. For merch, crews and skate films.', [
        layer('Wide word', 'NO DAYS\nOFF', 'Archivo Expanded', 'Black', SNOW, .135, KeepIn=1, By=3, LetterSpace=-.05, LineSpace=.7, Center=(.5, .72), InAnim=A['Stamp'], InTime=.35, Wear=.38, WearScale=.35, Look=2, Rough=.12, RoughSpeed=6, Grain=.3),
        note('ESTD', SNOW, .02, Center=(.5, .72), OffY=.115, Delay=.35, label='Small word above'), note('2001', SNOW, .02, Center=(.5, .72), OffY=-.145, Delay=.45, label='Small word below')], 'photo:jet:0:.35', 50, G),
    'Place Line': S('A small place name with a thin line that draws itself. For the first shot of every location.', [
        layer('Line', '', None, 'Regular', WARM, .1, Marks=6, MarkW=.06, MarkSize=.2, Center=(.62, .2), InTime=1.0, OffY=.012),
        serif('Venice', .13, By=0, Center=(.62, .2), OffY=.055, st='Italic', label='Place'),
        note('ITALY  ·  07:40', WARM, Center=(.62, .2), OffY=-.035, Delay=.7)], 'photo:venice:.25:.9', 58, G),
    'Studio Captions': S('Spoken words in a heavy, tight sans at the lower left, the important one in mint. For interviews and behind the scenes.', [
        layer('Spoken text', 'you get\none run\nand *one*\n*frame*', 'Archivo Expanded', 'Bold', SNOW, .07, KeepIn=1, Align=0, Center=(.07, .26), LetterSpace=-.05, LineSpace=.76, By=1, CapMode=4, CapPop=.03, InAnim=A['Behind a Line'], InTime=.35, **rgb('Acc', MINT)),
        note('PHOTOGRAPHER', GREY, Align=0, Center=(.075, .26), OffY=.115, label='Who is talking')], 'photo:lift:.35:.45', 66, G),
    'Hebrew Studio': S('The wide card in Hebrew, with typewriter notes. For local clients and series.', [
        layer('Chapter', '(פרק 02)', 'Heebo', 'SemiBold', GREY, .026, KeepIn=1, Align=2, By=2, InAnim=A['Soft Fade'], InTime=.7, Center=(.94, .42), OffY=.06),
        layer('Big line', 'שעה לפני\nהשקיעה', 'Rubik', 'Black', WARM, .115, rise, KeepIn=1, By=2, Align=2, LineSpace=.76, LetterSpace=-.03, Center=(.94, .42), OffY=-.045, Delay=.15),
        layer('Credit', 'צילום ובימוי', 'Heebo', 'SemiBold', MINT, .03, KeepIn=1, Align=2, By=2, InAnim=A['Soft Fade'], InTime=.7, Center=(.94, .42), OffY=-.175, Delay=.8)], 'photo:court:.42:.45', 62, G),
    }
