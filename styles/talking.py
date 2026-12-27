"""Talking videos: hooks and spoken captions for a person who talks to the camera."""
from styles import S, layer, rgb
G = 'Talking videos'
def styles(A):
    out = dict(OutAnim=A['Soft Fade'], OutTime=.35, Stagger=.3)
    near = dict(ShOp=.45, ShSoft=.8, ShDist=.02)
    cream, ink = 'f4ead6', '17130f'
    slap = dict(KeepIn=1, By=3, InAnim=A['Soft Fade'], InTime=.08, Look=2, Strip=3, StripTilt=0, StripTear=.15, StripTex=.4, StripTime=.2)
    return {
    'Tucked Lines': S('One huge lowercase word low in the picture, with a small line tucked in above it and another below. A strong first second for any talking video.', [
        layer('Big word', 'money', 'Hanken Grotesk', 'ExtraBold', 'ffb52e', .235, out, near, KeepIn=1, Align=0, LetterSpace=-.06, Center=(.05, .3), InAnim=A['Behind a Line'], InTime=.75, Ease=.5, SlowSpread=.1),
        layer('Line above', 'nobody warns you about', 'Instrument Sans', 'SemiBold', cream, .036, out, near, KeepIn=1, Align=0, LetterSpace=-.02, Center=(.06, .3), OffY=.094, By=1, InAnim=A['Glide'], InTime=.6, Delay=.4),
        layer('Line below', 'until you finally have some', 'Instrument Serif', 'Italic', cream, .046, out, near, KeepIn=1, Align=0, Center=(.06, .3), OffY=-.105, By=1, InAnim=A['Glide'], InTime=.6, Delay=.7)], 'photo:1005:.15', 50, G),
    'Glowing Word': S('Plain words appear as they are said, and one word glows in a large soft italic. Calm and honest: stories, coaching, advice.', [
        layer('Sentence', 'you were never behind,\nyou were\n*becoming*', 'Instrument Sans', 'SemiBold', cream, .05, out, near, Stagger=0, AccFont='Instrument Serif', AccStyle='Italic', AccSize=2.9, **rgb('Acc', 'ffdca8'), Glow=1.1, GlowR=.7, LetterSpace=-.025, KeepIn=1, Align=0, LineSpace=.95, Center=(.06, .095), OffY=.076, By=1, CapMode=4, CapPop=0, InAnim=A['Into Focus'], InTime=.4)], 'photo:1027:.1', 72, G),
    'Stacked Shout': S('A block of huge lines. Each one lands as you say it and the older ones go dark. For bold claims.', [
        layer('Sentence', 'the first\nsecond is\nall you *get*', 'Archivo Black', 'Regular', cream, .125, out, near, Stagger=0, KeepIn=1, Fit=1, Align=0, LineSpace=.95, LetterSpace=-.06, **rgb('Acc', 'ff4a1c'), Center=(.05, .3), By=1, CapMode=5, CapPop=.04, InAnim=A['Push'], InTime=.35)], 'photo:669:.15', 72, G),
    'Jumping Italic': S('Short captions, three words at a time. Put stars around a word and it jumps in as a fat seventies italic. For fast talking.', [
        layer('Sentence', 'I WASTED *years* BUYING THE *perfect* CAMERA FOR *nothing*', 'League Gothic', 'Regular', cream, .17, near, OutAnim=A['None'], AccFont='Shrikhand', AccStyle='Regular', AccSize=1.05, **rgb('Acc', 'ff7a1f'), KeepIn=1, LetterSpace=-.02, WordSpace=.13, OffY=-.13, By=1, PageWords=3, CapMode=4, CapPop=.08, InAnim=A['Pop'], InTime=.2)], 'photo:823:.15', 50, G),
    'Pick One': S('A tall list of words rolls in and an arrow picks out the one you mean. For tips, mistakes and choices.', [
        layer('List', 'talent\nluck\n~→~ *boredom*\nmoney\ntime', 'Gloock', 'Regular', '9c917f', .118, out, Align=0, Center=(.06, .39), KeepIn=1, LineSpace=.84, LetterSpace=-.045, **rgb('Acc', 'ff5a2c'), **rgb('Small', 'ff5a2c'), SmallTint=1, SmallFont='Geist Mono', SmallStyle='Medium', SmallSize=.8, WordSpace=.02, By=2, InAnim=A['Glide'], InTime=.9, Distance=1.6),
        layer('Question', 'What actually\nmakes you creative?', 'Instrument Sans', 'SemiBold', cream, .034, out, Pin=1, Align=0, LetterSpace=-.02, InAnim=A['Soft Fade'], InTime=.4)], 'photo:832:.35', 50, G),
    'Label Plates': S('Three tilted labels in three kinds of type and a handwritten note. Playful hook for reviews, tests and stories.', [
        layer('Top label', 'I BOUGHT', 'Sofia Sans Extra Condensed', 'Black', ink, .16, out, slap, StripPad=.12, **rgb('Paper', 'ffb52e'), Angle=-5, OffX=-.045, OffY=-.055),
        layer('Bottom label', 'one on purpose', 'Special Elite', 'Regular', cream, .042, out, slap, StripPad=.35, **rgb('Paper', ink), Angle=-2, OffX=.04, OffY=-.225, Delay=.6),
        layer('Middle label', 'the worst', 'Instrument Serif', 'Italic', 'c9281c', .135, out, slap, StripPad=.12, **rgb('Paper', cream), Angle=3, OffX=.02, OffY=-.145, Delay=.3),
        layer('Pen note', 'oops', 'Covered By Your Grace', 'Regular', 'c9281c', .1, out, By=0, InAnim=A['Written'], InTime=.4, Delay=1, Angle=12, OffX=.17, OffY=.03, Strip=3, StripShape=7, StripDelay=.3, StripTime=.4, StripPad=.1, StripShade=0, **rgb('Paper', 'c9281c'))], 'photo:1062', 50, G),
    'Rule Card': S('A paper card with a big red number on its corner. The rule lights up word by word. For lists, lessons and series.', [
        layer('Number', '3', 'Bodoni Moda', 'Black Italic', 'd42a1a', .38, out, OffX=.085, OffY=.045, By=3, InAnim=A['Behind a Line'], InTime=.6, Delay=.25, Ease=.5),
        layer('Rule', 'Leave before\nthe party\ngets good.', 'Gloock', 'Regular', ink, .085, out, Stagger=0, KeepIn=1, Align=3, LineSpace=.92, LetterSpace=-.03, OffY=-.14, Strip=3, StripPad=.55, StripTilt=0, StripTear=0, StripTex=.35, StripTime=.45, **rgb('Paper', cream), By=1, CapMode=3, CapPop=0, InAnim=A['Soft Fade'], InTime=.25)], 'photo:836:.1', 60, G),
    'Selected Word': S('The word that matters gets a selection box and a pointer, like in a design program. For makers, editors and teachers.', [
        layer('Big word', 'boring', 'Instrument Serif', 'Italic', 'e2f060', .22, out, near, KeepIn=1, LetterSpace=-.05, OffY=-.115, By=3, InAnim=A['Into Focus'], InTime=.6, Delay=.4, Marks=12, MarkW=.3, Strip=4, StripShape=9),  # the strip draws nothing, it only makes KeepIn leave room for the box
        layer('Line above', 'your videos are not bad, they are', 'Instrument Sans', 'SemiBold', cream, .036, out, near, KeepIn=1, LetterSpace=-.02, OffY=.02, By=1, InAnim=A['Glide'], InTime=.6),
        layer('Line below', 'here is the two-minute fix', 'Geist Mono', 'Medium', cream, .026, out, near, KeepIn=1, OffY=-.228, InAnim=A['Soft Fade'], Delay=1.1)], 'photo:777:.35', 50, G),
    'Up The Side': S('One word as tall as the picture runs up the side and the sentence beside it appears as you say it. Best with a word of five letters or more. Here in Hebrew, works in any language.', [
        layer('Tall word', 'תקשיבו', 'Noto Sans Hebrew ExtraCondensed', 'Black', cream, .3, out, near, FillW=.96, Angle=90, Pin=5, Margin=.03, InAnim=A['Behind a Line'], InTime=.8, Ease=.5),
        layer('Sentence', 'אף אחד\nלא יבוא\n*להציל אותך*', 'Frank Ruhl Libre', 'Bold', cream, .1, out, near, Stagger=0, KeepIn=1, Align=2, LineSpace=.85, LetterSpace=-.02, OffX=.045, OffY=-.16, **rgb('Acc', 'ffc046'), By=1, CapMode=4, CapPop=.04, InAnim=A['Glide'], InTime=.35)], 'photo:399:.3', 70, G),
    }
