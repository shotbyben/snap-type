"""Everyday tools of an editor: captions, pen marks, tickers and names."""
from styles import S, layer, rgb
CREAM, INK, RED, SUN = 'f4ead6', '17140f', 'ee3a1c', 'f6b21b'
def styles(A):
    talk, news, hand = 'Talking videos', 'News and politics', 'Hand made'
    pen = dict(Strip=4, StripTear=0, StripTilt=0, StripTex=0, StripShade=0)
    shade = dict(ShOp=.5, ShSoft=.6, ShDist=.02)
    return {
    'One Big Word': S('One huge word at a time, as wide as the picture. For fast talking videos.', [
        layer('Your sentence', 'NOBODY TOLD ME THIS BEFORE', 'Six Caps', 'Regular', CREAM, .3, shade, Center=(.5, .3), PageWords=1, FillW=.84, FillH=.5, By=3, InAnim=A['Zoom Punch'], InTime=.16, LetterSpace=-.01, Tall=.8)],
        'photo:1005:.15', 50, talk, fade=.15),
    'Color As You Speak': S('Two or three words at a time in tall letters. The word being said turns yellow.', [
        layer('Your sentence', 'STOP FILMING EVERYTHING AND START CHOOSING', 'Sofia Sans Extra Condensed', 'Black', 'ffffff', .125, shade, rgb('Acc', SUN), Center=(.5, .27), PageWords=2, CapMode=1, CapPop=.1, By=3, InAnim=A['Grow'], InTime=.14, LetterSpace=-.015, WordSpace=.24, KeepIn=1)],
        'photo:823:.2', 50, talk, fade=.15),
    'Jumping Marker': S('A red marker block jumps to the word being said. Calm sentence, clear rhythm.', [
        layer('Your sentence', 'the camera\nis not\nyour problem', 'Gloock', 'Regular', CREAM, .098, rgb('Acc', CREAM), rgb('Paper', RED), shade, Center=(.5, .3), Align=3, CapMode=2, CapPop=0, By=3, InAnim=A['Soft Fade'], InTime=.2, LetterSpace=-.03, LineSpace=.86, WordSpace=.06, StripShape=0, StripPad=.13, StripTear=.12, StripTex=.25, StripShade=0, StripTilt=0, KeepIn=1)],
        'photo:602:.35', 50, talk),
    'Words Light Up': S('The whole thought is on screen in Hebrew or English, and each word lights up as it is said.', [
        layer('Your sentence', 'לא צריך\nיותר זמן\nצריך פחות\nרעש', 'Noto Serif Hebrew ExtraCondensed', 'Black', CREAM, .15, shade, Center=(.5, .42), Align=2, Pin=5, CapMode=3, CapPop=0, By=3, InAnim=A['Soft Fade'], InTime=.25, LineSpace=.72, LetterSpace=-.01)],
        'photo:338:.35', 50, talk),
    'Loop Around It': S('A pen swirls around the word. For trips, vlogs and anything personal.', [
        layer('Word in the loop', '*Rome*', 'Gloock', 'Regular', CREAM, .235, pen, rgb('Acc', CREAM), rgb('Paper', RED), shade, By=0, InAnim=A['Behind a Line'], From=1, InTime=.6, LetterSpace=-.04, StripShape=6, StripPad=.1, StripDelay=.45, StripTime=1, KeepIn=1, OffY=.02),
        layer('Handwritten note', 'by train, with one bag', 'Covered By Your Grace', 'Regular', CREAM, .085, shade, OffY=-.215, OffX=.03, Angle=-4, InAnim=A['Written'], By=0, InTime=.7, Delay=1, KeepIn=1)],
        'photo:322:.2', 55, hand),
    'Look Here': S('Handwriting and a pen arrow that point at what you are showing. For demos, tests and details.', [
        layer('What to look at', '*this part*', 'Covered By Your Grace', 'Regular', SUN, .16, pen, rgb('Acc', SUN), rgb('Paper', SUN), shade, Center=(.46, .72), Angle=5, By=0, InAnim=A['Written'], InTime=.7, StripShape=8, StripPad=.02, StripDelay=.6, StripTime=.6, Look=2, KeepIn=1)],
        'photo:1013:.15', 55, hand),
    'Little Stars': S('An italic word with small stars that blink around it. For reveals, beauty and new things.', [
        layer('Word', '*brand new*', 'Instrument Serif', 'Italic', CREAM, .17, pen, rgb('Acc', CREAM), rgb('Paper', SUN), shade, Center=(.5, .3), By=0, InAnim=A['Into Focus'], InTime=.9, Ease=.4, LetterSpace=-.045, WordSpace=.12, StripShape=9, StripPad=.08, StripDelay=.6, StripTime=.9, KeepIn=1),
        layer('Small line', 'FIRST LOOK, NO FILTER', 'Hanken Grotesk', 'ExtraBold', CREAM, .019, shade, Center=(.5, .3), OffY=-.1, LetterSpace=.12, InAnim=A['Soft Fade'], Delay=1)],
        'photo:360:.35', 55, hand),
    'Marked Article': S('A printed article with a yellow marker over the words that matter. For news and research.', [
        layer('Article', 'The study followed\n900 families for ten\nyears. *Most of them*\n*stopped saving* after\nthe second child.', 'Tinos', 'Bold', INK, .062, rgb('Acc', INK), rgb('Paper', 'ffe23d'), rgb('PaperB', 'ffe23d'), Align=3, LineSpace=1.05, LetterSpace=-.02, By=3, InAnim=A['None'], Strip=4, StripTear=.12, StripPad=.1, StripTex=.12, StripShade=0, StripTilt=.12, StripDelay=.7, StripTime=.6, SlowZoom=.4, KeepIn=1),
        layer('Page and date', 'PAGE 14      APRIL 2026', 'Geist Mono', 'Medium', INK, .017, Pin=1, InAnim=A['None']),
        layer('Lines', '', None, None, INK, .1, Marks=4, Margin=.035, MarkW=.2, InTime=.6)],
        'efe8d8', 55, news),
    'Red Circle': S('A red pen circles the number that matters. For facts, prices and mistakes.', [
        layer('Fact', '*41%*', 'Bodoni Moda', 'Black', CREAM, .26, rgb('Acc', CREAM), pen, rgb('Paper', RED), rgb('PaperB', RED), shade, OffY=.03, By=3, InAnim=A['Stamp'], InTime=.3, LetterSpace=-.04, StripShape=3, StripPad=.22, StripTilt=.2, StripDelay=.5, StripTime=.6, KeepIn=1),
        layer('What it means', 'never read\nthe contract', 'Instrument Serif', 'Italic', CREAM, .08, shade, OffY=-.21, LineSpace=.8, LetterSpace=-.02, InAnim=A['Glide'], By=2, InTime=.5, Delay=.9, KeepIn=1),
        layer('Source', 'SURVEY, 2,000 TENANTS', 'Geist Mono', 'Medium', CREAM, .015, Pin=6, InAnim=A['Soft Fade'], Delay=1.2)],
        'photo:304:.6', 55, news),
    'Not That, This': S('A claim is struck out and the truth is written over it by hand. For myths and before and after.', [
        layer('The claim', '*LUCK*', 'League Gothic', 'Regular', CREAM, .3, rgb('Acc', CREAM), pen, rgb('Paper', RED), rgb('PaperB', RED), shade, FillW=.8, By=3, InAnim=A['Zoom Punch'], InTime=.25, StripShape=4, StripPad=.12, StripTear=.4, StripTilt=.5, StripDelay=.6, StripTime=.2, LetterSpace=-.01),
        layer('The truth', 'four years', 'Knewave', 'Regular', SUN, .13, shade, Angle=-6, OffY=-.13, By=0, InAnim=A['Written'], InTime=.7, Delay=.95, KeepIn=1)],
        'photo:91:.2', 55, news, fade=.2),
    'Price Tape': S('A thick tape of prices runs across the picture. Gains are green, losses red.', [
        layer('Prices', 'BTC +4.2%   OIL -1.8%   GOLD +0.6%   SOL +9.6%', 'Sofia Sans Extra Condensed', 'Black', CREAM, .1, rgb('Paper', '0c0d10'), rgb('Up', '37d98a'), rgb('Down', 'ff5140'), Center=(.5, .3), Angle=-7, Ticker=1.5, Signs=1, By=3, InAnim=A['None'], Strip=3, StripPad=.35, StripTear=0, StripTilt=0, StripTex=.15, StripShade=.5, StripTime=.4),
        layer('Second tape', 'MARKETS OPEN   /   09:30   /   MARKETS OPEN   /   09:30   /', 'Geist Mono', 'Medium', INK, .026, rgb('Paper', SUN), Center=(.5, .3), OffY=.092, Angle=5, Ticker=-1.2, By=3, InAnim=A['None'], Strip=3, StripPad=.7, StripTear=0, StripTilt=0, StripTex=.1, StripShade=.4, StripDelay=.2, StripTime=.4)],
        'photo:1031:.25', 50, 'Money and crypto', fade=.2),
    'Name and Job': S('Introduces a person: a small job line and a name with a serif twist. For interviews and client films.', [
        layer('Name', 'Noa\n*Lindgren*', 'Hanken Grotesk', 'ExtraBold', CREAM, .13, dict(AccFont='Instrument Serif', AccStyle='Italic', AccSize=1.18), rgb('Acc', CREAM), shade, Pin=6, Align=0, OffY=.075, LineSpace=.72, LetterSpace=-.05, By=2, InAnim=A['Behind a Line'], From=1, InTime=.7, Ease=.4, KeepIn=1),
        layer('Job', 'Head baker, night shift', 'Hanken Grotesk', 'ExtraBold', INK, .034, rgb('Paper', SUN), Pin=6, Align=0, Strip=3, StripPad=.5, StripTear=0, StripTilt=0, StripTex=0, StripShade=0, Delay=.7, By=3, InAnim=A['Soft Fade'], InTime=.3, OffX=.008)],
        'photo:1027:.25', 50, 'Clients and brands'),
    }
