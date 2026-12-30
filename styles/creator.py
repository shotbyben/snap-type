"""Creator: small tight sentences, one fat word, a pen line and a spark. Made for talking and travel videos."""
from styles import S, layer, rgb
G = 'Creator'
FAT, FATS = 'Hanken Grotesk', 'Black'
def styles(A):
    SUN, COBALT, LIME, MIST, WHITE = 'ffe60a', '3a5cff', 'd3f36b', 'e9eaee', 'ffffff'
    top = dict(Center=(.5, .74))
    # letters fall into place one after the other, still half see-through
    fall = dict(InAnim=A['Glide'], From=0, By=0, InTime=.75, Stagger=.62, Distance=.55, KeepIn=1)
    talk = dict(InAnim=A['Glide'], From=1, By=1, InTime=.6, Stagger=.6, Distance=.7, KeepIn=1, LetterSpace=-.045)
    fat = lambda c, w=.17: dict(rgb('Stroke', c), StrokeW=w, LetterSpace=-.04)
    small = lambda t, c=WHITE, size=.034, **k: layer(k.pop('label', 'Small sentence'), t, 'Inter Tight', 'SemiBold', c, size, top, talk, **k)
    slant = lambda t, c=WHITE, size=.07, **k: layer(k.pop('label', 'Slanted line'), t, 'Inter Tight', 'ExtraBold Italic', c, size, top, fall, LetterSpace=-.06, **k)
    hand = lambda t, c=WHITE, size=.036, **k: layer(k.pop('label', 'Handwriting'), t, 'Gaegu', 'Bold', c, size, top, KeepIn=1, LetterSpace=.05, WordSpace=.1, By=0, InAnim=A['Soft Fade'], InTime=.8, Stagger=.8, WAmount=.05, WSpeed=5, Look=2, **k)
    big = lambda t, c=SUN, size=.15, w=.17, **k: layer(k.pop('label', 'Fat word'), t, FAT, FATS, c, size, top, fall, fat(c, w), **k)
    pen = lambda c, shape, **k: dict(rgb('Paper', c), **rgb('PaperB', c), Strip=3, StripShape=shape, StripShade=0, StripTex=0, StripTime=.55, **k)
    # the sparks are their own layer: the same width as the word they jump around, without its letters
    spark = lambda t, size, c=WHITE, shape=12, **k: layer('Sparks', t, FAT, FATS, c, size, top, KeepIn=1, FillOp=0, By=3, InAnim=A['None'], **pen(c, shape, StripPad=.1), follow=k.pop('follow', 'Fat word'), **k)
    ring = lambda t, size, font=FAT, c=COBALT, **k: layer('Pen ring', t, font, FATS, c, size, top, KeepIn=1, FillOp=0, By=3, InAnim=A['None'], LetterSpace=-.04, **pen(c, 13, StripPad=.3), follow='Fat word', **k)
    low = dict(Center=(.5, .34))  # over the chest, clear of the face
    return {
    'Sticker Word': S('One fat, soft word with a slanted line over its bottom edge, a pen ring and sparks. The opening second of a talking video.', [
        small('do you want better', OffY=.095, label='Sentence before'),
        ring('hooks', .17, Delay=1.0, OffY=-.012),
        big('hooks', SUN, .17, Delay=.4, OffY=-.012),
        slant('in two minutes', WHITE, .07, Delay=.7, OffY=-.072),
        spark('hooks', .17, Delay=.5, OffY=-.012),
        hand('LET ME SHOW YOU HOW', Delay=1.4, OffY=-.128)], 'video:selfie:.05:.53', 50, G),
    'Two Tone Talk': S('A calm sentence that arrives word by word and changes color on the part that matters. For explaining things.', [
        small('you don\'t need', WHITE, .044, OffY=.024, label='First line'),
        small('a better camera', COBALT, .044, Delay=.55, OffY=-.022, label='Second line'),
        hand('(YOU NEED A BETTER REASON)', Delay=1.3, OffY=-.075)], 'video:sea:.12:.6', 62, G),
    'Old Print and Block': S('Old printed letters tucked onto heavy capitals. For series names, product drops and intros.', [
        layer('Heavy line', '24 FRAMES', FAT, FATS, WHITE, .105, low, fall, fat(WHITE, .16), Delay=.3, OffY=-.022),
        layer('Old letters', 'hand made', 'Pirata One', 'Regular', SUN, .085, low, KeepIn=1, By=0, InAnim=A['Ink Soak'], InTime=.7, OffY=.045, LetterSpace=0),
        spark('24 FRAMES', .105, SUN, follow='Heavy line', Delay=.7, Center=(.5, .34), OffY=-.022)], 'video:camera:.25:.6', 55, G),
    'Crossed Out': S('Says a thing, strikes it out with a pen, then gives the real answer underneath. For myths and mistakes.', [
        layer('Wrong answer', 'expensive gear', 'Inter Tight', 'ExtraBold Italic', SUN, .07, top, fall, LetterSpace=-.06, OffY=.05, **pen(SUN, 4, StripDelay=1.0, StripPad=.12, StripTilt=.3)),
        big('good light', WHITE, .12, Delay=1.25, OffY=-.038)], 'video:watch:.3:.72', 66, G),
    'Three Fonts': S('Three words stacked tight, each in its own lettering, with one long pen loop around them. For lists of three.', [
        small('all you change is the', WHITE, .034, OffY=.105),
        layer('Word one', 'FONT', 'Unbounded', 'ExtraBold', COBALT, .083, top, fall, LetterSpace=-.05, Delay=.35, OffY=.047),
        layer('Word two', 'color', FAT, FATS, 'ff5a36', .12, top, fall, fat('ff5a36', .22), Delay=.65, OffY=-.02),
        layer('Word three', 'SPEED', 'Inter Tight', 'ExtraBold Italic', WHITE, .1, top, fall, LetterSpace=-.05, Slant=.12, Delay=.95, OffY=-.095, **pen(LIME, 13, StripDelay=1.3, StripPad=.5))], 'video:peaks:.15', 68, G),
    'Comment This': S('Asks for a comment: the word in fat letters, a handwritten promise and an arrow to the button. For the last seconds.', [
        small('just comment', WHITE, .04, OffY=.085),
        big('"GUIDE"', SUN, .13, w=.14, Delay=.35, OffY=.012),
        hand("AND I'LL SEND IT STRAIGHT\nTO YOUR MESSAGES", WHITE, .037, Delay=.9, OffY=-.082, LineSpace=.8),
        layer('Arrow', '"GUIDE"', FAT, FATS, SUN, .13, top, KeepIn=1, FillOp=0, By=3, InAnim=A['None'], OffX=-.05, OffY=-.055, follow='Fat word', **pen(COBALT, 8, StripDelay=1.4, StripPad=0))], 'video:selfie2:.05:.53', 68, G),
    'Word Sandwich': S('A small slanted sentence squeezed between two fat words. For opinions and reviews.', [
        layer('Top word', 'honest', FAT, FATS, SUN, .13, low, fat(SUN, .24), KeepIn=1, By=0, InAnim=A['Ink Soak'], InTime=.8, Delay=.5, OffY=.062),
        layer('Bottom word', 'opinion', FAT, FATS, SUN, .13, low, fat(SUN, .24), KeepIn=1, By=0, InAnim=A['Ink Soak'], InTime=.8, Delay=.8, OffY=-.058),
        slant("here's my very", WHITE, .056, OffY=.0, WordSpace=.02, Center=(.5, .34))], 'video:home:.3:.35', 60, G),
    'White Heat': S('A slanted word that flashes in with a burst of light. For the key word of a fast edit.', [
        layer('Bright word', 'TIME', 'Archivo Expanded', 'Black', WHITE, .13, top, KeepIn=1, Slant=.22, LetterSpace=-.05, By=3, InAnim=A['Zoom Punch'], InTime=.45, Delay=.35, Glow=1.1, GlowR=.6, OffY=-.02),
        small('this will save you', WHITE, .036, OffY=.055)], 'video:subway:.3', 50, G),
    'Heat Camera': S('A fat word filled with moving heat camera colors and grain. For music, night and tech.', [
        layer('Colored word', 'louder', FAT, FATS, WHITE, .17, top, fall, fat('ff4d2e', .2), GradOn=1, **rgb('GradA', 'ff2e6e'), **rgb('GradB', 'e8ff3a'), GradAngle=65, GradSpeed=.35, Grain=.35, Glow=.5, GlowR=.5, OffY=0),
        hand('TURN IT UP A BIT', SUN, .038, Delay=.8, OffY=-.098)], 'video:night:.3', 55, G),
    'Loose Words': S('Fat little words scattered over the picture, each landing on its own. For what is inside a video or a pack.', [
        hand('WHAT I ACTUALLY PACK', WHITE, .036, OffY=.128),
        big('film', WHITE, .085, w=.14, Delay=.3, OffX=-.12, OffY=.066),
        big('wax', LIME, .085, w=.14, Delay=.55, OffX=.12, OffY=.05),
        big('snacks', WHITE, .085, w=.14, Delay=.8, OffX=-.08, OffY=-.025),
        big('luck', SUN, .085, w=.14, Delay=1.05, OffX=.13, OffY=-.075)], 'video:forest:.25:.78', 62, G),
    'Steps': S('Numbered steps in a tight stack, one color per step. For how-to videos.', [
        small('1. shoot it badly,', WHITE, .046, OffY=.05, label='Step one'),
        small('2. cut it fast,', COBALT, .046, OffY=.0, Delay=.7, label='Step two'),
        small('3. post it today', LIME, .046, OffY=-.05, Delay=1.4, label='Step three')], 'video:bay:.25:.62', 72, G),
    'Hebrew Sticker': S('The fat word and the slanted line in Hebrew, right to left. For talking videos in Hebrew.', [
        layer('Small sentence', 'אף אחד לא מספר לכם', 'Heebo', 'SemiBold', WHITE, .038, top, talk, OffY=.088, LetterSpace=-.02),
        ring('סודות', .165, 'Rubik', Delay=1.0, OffY=-.012),
        layer('Fat word', 'סודות', 'Rubik', 'Black', SUN, .165, top, fall, dict(rgb('Stroke', SUN), StrokeW=.22, LetterSpace=-.03), Delay=.4, OffY=-.012),
        layer('Slanted line', 'של עורכי וידאו', 'Rubik', 'Black', WHITE, .06, top, fall, LetterSpace=-.03, Slant=-.2, Delay=.7, OffY=-.078),
        layer('Sparks', 'סודות', 'Rubik', 'Black', WHITE, .165, top, KeepIn=1, FillOp=0, By=3, InAnim=A['None'], Delay=.5, OffY=-.012, follow='Fat word', **pen(WHITE, 12, StripPad=.1))], 'video:sea2:.08:.6', 50, G),
    'Quiet Captions': S('Small clean captions low in the picture, a few words at a time, with a soft blur between them. For any talking video.', [
        layer('Spoken text', 'the light was gone in ten *minutes* so we ran down the hill and *kept* filming', 'Inter Tight', 'SemiBold', WHITE, .042, Center=(.5, .3), KeepIn=1, LetterSpace=-.045, By=1, PageWords=4, CapMode=4, CapPop=.03, InAnim=A['Into Focus'], InTime=.3, ShOp=.4, ShSoft=.7, ShDist=.02, **rgb('Acc', SUN))], 'video:hike:0:.45', 50, G),
    'Number Hit': S('A huge slanted number with a thin colored line across its foot. For results, prices and counts.', [
        hand('I MADE THIS IN', WHITE, .036, OffY=.115),
        layer('Number', '100%', FAT, FATS, MIST, .2, top, fall, fat(MIST, .16), Slant=.2, Delay=.2, OffY=.01),
        spark('100%', .2, LIME, follow='Number', Delay=.6, OffY=.01),
        slant('on my phone.', LIME, .062, Delay=.7, OffY=-.078)], 'video:island:.25', 55, G),
    }
