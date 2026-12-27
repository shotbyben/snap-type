"""Money, markets, documentary, politics and investigation."""
from styles import S, layer, rgb
M, N = 'Money and crypto', 'News and politics'
BONE, INK, RED, ORANGE = 'f4ead6', '14120f', 'ff4a1f', 'ff7a1a'
def styles(A):
    out = dict(OutAnim=A['Soft Fade'], OutTime=.35)
    fade = dict(out, InAnim=A['Soft Fade'], InTime=.5, By=3)
    rise = dict(out, InAnim=A['Behind a Line'], From=1, InTime=.8, Ease=.5)
    def mono(label, text, *p, color=BONE, size=.019, **k): return layer(label, text, 'Geist Mono', 'Medium', color, size, fade, *p, **dict(dict(LetterSpace=.02, LineSpace=1.05), **k))
    def sheet(label, text, color, paper, *p, **k): return layer(label, text, 'Geist Mono', 'Medium', color, .019, fade, rgb('Paper', paper), *p, **dict(dict(Strip=3, StripShape=11, StripTear=0, StripTilt=0, StripShade=0, StripTex=.35, StripTime=.45, LetterSpace=.02, LineSpace=1.05), **k))
    return {
    'Giant Number': S('One huge number that counts up across the whole picture, with a slim slanted line over it and a tiny source. For finance explainers and documentaries.', [
        layer('Big number', '68%', 'Bodoni Moda', 'Black', RED, .3, out, FillW=1.04, Count=1, CountTime=1.3, InAnim=A['Behind a Line'], InTime=.8, By=3, Ease=.4, LetterSpace=-.05, SlowZoom=.15),
        layer('Line over the number', 'of every paycheck', 'Instrument Serif', 'Italic', BONE, .1, rise, KeepIn=1, Delay=.7, LetterSpace=-.02, By=1, ShOp=.55, ShSoft=.6, ShDist=.02, OffY=-.004),
        mono('Question', 'WHERE DOES\nTHE MONEY GO?', Pin=1, Align=0, Delay=1),
        mono('Source', 'SOURCE: HOUSEHOLD SURVEY\n4,180 HOMES, MARCH 2026', Pin=8, Align=2, Delay=1.1),
        ], 'photo:238:.58', 50, M),
    'Trading Terminal': S('A live price board: a huge rolling price, a colored name tag, a list of orders and a running price line. For crypto, trading and market updates.', [
        layer('Grid', '', None, None, 'a0602c', .1, out, Marks=5, InTime=1, Margin=.05, MarkW=.12),
        layer('Big price', '61,480', 'Sofia Sans Extra Condensed', 'Black', BONE, .3, out, FillW=.9, Count=2, CountTime=1.3, InAnim=A['Behind a Line'], InTime=.6, LetterSpace=-.02, OffY=.02, Tall=1.2),
        layer('Coin name', 'VLT / USD', 'Geist Mono', 'Medium', INK, .032, fade, rgb('Paper', ORANGE), Strip=1, StripTear=0, StripTilt=0, StripTex=0, StripShade=0, StripPad=.5, Pin=1, Align=0, Margin=.09, Delay=.5),
        layer('Change', '+2.41%', 'Geist Mono', 'Medium', BONE, .032, fade, rgb('Up', '6fe08a'), rgb('Down', 'ff5a3c'), Signs=1, Pin=3, Align=2, Margin=.09, Delay=.6),
        mono('Orders', 'BUY   61,472   0.840\nSELL  61,493   1.302', By=2, Cursor=0, InAnim=A['Typed Out'], InTime=.6, Delay=.7, Pin=6, Align=0, Margin=.09, OffY=.03),
        mono('Running prices', 'ORB 14.02 +0.8%    KITE 208.10 -1.3%    MOSS 0.914 +4.6%    TIDE 77.45 -0.2%', rgb('Up', '6fe08a'), rgb('Down', 'ff5a3c'), Signs=1, Ticker=.6, Pin=7, Margin=.09, Delay=.8),
        ], 'photo:1078:.62', 50, M),
    'Paper Receipt': S('A printed shop receipt with the total stamped huge across it in red. For prices, budgets, cost of living and "what I spent" videos.', [
        layer('Receipt', 'CORNER MARKET\nTUE 14 APR  18:06\n- - - - - - - - - - -\nMILK, 1 L        2.90\nBREAD            4.60\nEGGS, 12         7.20\nOLIVE OIL       18.40\nTOMATOES         6.10\n- - - - - - - - - - -\nTOTAL\n \n \n \n \n \nNO REFUNDS ON EGGS', 'JetBrains Mono', 'Bold', INK, .0275, out, rgb('Paper', 'f6f0e2'), InAnim=A['Typed Out'], By=2, InTime=.9, Align=3, LineSpace=1, Strip=3, StripPad=.9, StripTear=.3, StripTex=.25, StripTilt=0, StripShade=.6, StripTime=.5, Angle=-5, Look=2, Wear=.12, Cursor=0),
        layer('Total', '$39.20', 'League Gothic', 'Regular', 'e2331a', .222, out, InAnim=A['Stamp'], By=3, InTime=.35, Delay=.9, Angle=-5, OffY=-.1, OffX=.004, Wear=.22, KeepIn=1, Look=2, LetterSpace=-.01),
        ], 'photo:431:.3', 50, M),
    'Fault Line': S('A tall heavy word that cracks across the middle and slips, with a quiet line in the gap. For crashes, debt, scandals and turning points.', [
        layer('Big word', 'DEBT', 'League Gothic', 'Regular', 'f2b61c', .3, out, FillW=.79, InAnim=A['Push'], InTime=.45, MBlur=1, By=3, Split=.19, SplitShift=.12, SplitAt=.46, SplitDelay=.6, SplitTime=.6, LetterSpace=-.015),
        layer('Line in the gap', 'how it got this big', 'Instrument Serif', 'Italic', BONE, .054, out, InAnim=A['Glide'], From=2, By=3, InTime=.7, Delay=.85, KeepIn=1, OffY=-.01),
        mono('Left note', 'PART TWO', Pin=1, Align=0, Delay=1.1), mono('Right note', '1971 TO TODAY', Pin=8, Align=2, Delay=1.1),
        ], 'photo:1031:.55', 50, M),
    'Then And Now': S('An old price is crossed out and today\'s price lands huge below it. For inflation, housing, salaries and any before and after number.', [
        layer('New price', '$6.80', 'Abril Fatface', 'Regular', BONE, .3, out, FillW=.98, InAnim=A['Behind a Line'], By=0, InTime=.8, Delay=.55, Ease=.3, LetterSpace=-.04, OffY=-.075, SlowZoom=.12),
        layer('Old price', '$1.20', 'Abril Fatface', 'Regular', BONE, .092, fade, rgb('Paper', RED), Strip=3, StripShape=4, StripDelay=.45, StripTime=.3, StripPad=.2, StripTex=0, OffY=.165, OffX=-.105, InTime=.3),
        layer('Handwritten note', 'same cup,\nsame corner', 'Reenie Beanie', 'Regular', 'ffc62e', .06, out, InAnim=A['Written'], By=2, InTime=.8, Delay=1, OffY=.165, OffX=.11, Angle=4, LineSpace=.7, KeepIn=1),
        mono('Old year', '1994', OffY=.225, OffX=-.157, Delay=.1), mono('New year', '2026', Pin=3, Align=2, Delay=1.2),
        ], 'photo:1060:.45', 50, M),
    'Red Front Page': S('Worn black headline that fills a flat red page like a protest poster. Shown in Hebrew, works in English too. For politics and investigations.', [
        layer('Top line', 'תחקיר מיוחד\nפרק 2 מתוך 5', 'Frank Ruhl Libre', 'Bold', INK, .024, fade, rgb('Paper', 'dc3a22'), Strip=3, StripShape=11, StripTear=0, StripTilt=0, StripShade=0, StripTex=.25, StripTime=.4, Pin=1, Align=0, LineSpace=1),
        layer('Headline', 'מי\nשרטט\nאת המפה', 'Noto Sans Hebrew ExtraCondensed', 'Black', INK, .2, out, FillW=.88, Pin=5, Fit=1, LineSpace=.72, InAnim=A['Stamp'], By=2, InTime=.7, Delay=.25, Look=2, Wear=.3, LetterSpace=-.02),
        layer('Date', '14.04.2026', 'Geist Mono', 'Medium', INK, .019, fade, Pin=6, Align=0, Delay=1),
        ], 'photo:88', 50, N),
    'Chapter Window': S('A dark page with your video playing inside a giant chapter number, and a quiet title across it. For documentary chapters.', [
        layer('Chapter number', '3', 'Bodoni Moda', 'Black', BONE, .5, out, rgb('Paper', '12110f'), FillW=.9, Strip=3, StripShape=11, StripCut=1, StripTear=0, StripTilt=0, StripShade=0, StripTex=.3, StripTime=.05, InAnim=A['Behind a Line'], InTime=1, Ease=.5, SlowZoom=.2),
        layer('Title', 'The Quiet Harbour', 'Instrument Serif', 'Italic', BONE, .098, rise, ShOp=.6, ShSoft=.6, ShDist=.02, KeepIn=1, By=1, Delay=.7, LetterSpace=-.02),
        mono('Chapter', 'CHAPTER THREE', Pin=1, Align=0, Delay=1), mono('Place and time', 'NORTH COAST\nWINTER 1987', Pin=8, Align=2, Delay=1.1),
        ], 'photo:1005', 50, N),
    'Black Out': S('A typed page where thick black bars hide words, with a red stamp and a barcode. Fades out as one picture, so the hidden words stay hidden. For investigations, leaks and true crime.', [
        sheet('File number', 'FILE 0417-B\nPAGE 3 OF 19', INK, 'e9e0cb', Pin=1, Align=0, StripTex=.2),
        layer('Statement', 'On the\nnight of\n*March 9* the\n*Marigold*\nleft with\n*no lights*', 'Special Elite', 'Regular', INK, .06, out, rgb('Acc', INK), rgb('Paper', '0c0b0a'), rgb('PaperB', '0c0b0a'), InAnim=A['Typed Out'], InTime=.8, Strip=4, StripShape=5, StripDelay=.6, StripTime=.25, StripTilt=.2, StripTex=0, StripPad=.02, Align=3, LineSpace=1.08, KeepIn=1, Cursor=0, Wear=.15, Look=2),
        layer('Stamp', 'NOT RELEASED', 'League Gothic', 'Regular', 'd8321c', .078, out, InAnim=A['Stamp'], By=3, InTime=.3, Delay=1.2, Frame=1, FrameW=.35, Angle=-9, OffX=.075, OffY=-.2, Wear=.4, LetterSpace=.02),
        layer('Barcode', 'B0417', 'Libre Barcode 39 Text', 'Regular', INK, .045, fade, Pin=6, Align=0, Delay=.9),
        layer('Crosses', '', None, None, INK, .1, out, Marks=2, Margin=.03, InTime=.6),
        ], 'photo:998', 50, N),
    'On The Record': S('A quote in heavy slanted serif over a giant quotation mark, with a name plate. For interviews, politics and documentaries.', [
        layer('Quotation mark', '“', 'Bodoni Moda', 'Black Italic', RED, .55, out, Pin=4, Align=0, Margin=.05, InAnim=A['Behind a Line'], InTime=.7, Ease=.3, OffY=.115, SlowZoom=.15),
        layer('Quote', 'We counted\nevery boat.\nTwice.', 'Bodoni Moda', 'Black Italic', BONE, .108, rise, Pin=4, By=2, Align=0, LineSpace=.78, LetterSpace=-.035, KeepIn=1, Delay=.25, InTime=1, OffY=-.01),
        layer('Name', 'IDA MERROW', 'Geist Mono', 'Medium', INK, .021, fade, rgb('Paper', BONE), Strip=1, StripTear=0, StripTilt=0, StripTex=0, StripShade=0, StripPad=.5, Pin=6, Align=0, OffY=.04, OffX=.006, Delay=.9),
        mono('Role', 'Harbour clerk, 1979 to 2004', Pin=6, Align=0, Delay=1.1),
        ], 'photo:832:.35', 50, N),
    }
