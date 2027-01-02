# %% [markdown]
#
# [![Fixel Algorithms](https://fixelalgorithms.co/images/CCExt.png)](https://fixelalgorithms.gitlab.io)
#
# # Fixel Algorithms - Detailizer 4 User Interface Image
# Draws the panel of Fixel Detailizer 4 (With and without explanations) and its Options window as SVG's.
#
#  - The sizes and colors of the panel are the ones of its style sheet (Dark theme, red accent).
#  - The explanations follow the image of Detailizer 3.
#  - The glyphs become paths: showing the SVG needs no font.
#  - The fonts are fonts of Windows (Segoe UI and Arial).
#
# Usage:
#
# ```
# python tools/FixelDetailizerUi.py  #<! Writes the images of the product page and the user guide
# ```
#
# > Script by:
# > - Royi Avital RoyiAvital@fixelalgorithms.com
#
# ## Revision History
#
# | Version | Date       | User        |Content / Changes                                                   |
# |---------|------------|-------------|--------------------------------------------------------------------|
# | 1.0.003 | 2027_01_01 | Royi Avital | Parameters for `FixelZoneSelectorUi.py`                            |
# | 1.0.002 | 2026_12_26 | Royi Avital | Parts shared with `FixelContrasticaUi.py`                          |
# | 1.0.001 | 2026_12_25 | Royi Avital | Images of the user guide                                           |
# | 1.0.000 | 2026_12_22 | Royi Avital | First version                                                      |

# %% Packages

# Miscellaneous
import os
import re

# Typing
from typing import List, Tuple

# Fonts
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.ttLib import TTFont


# %% Constants

SCRIPT_FOLDER_PATH = os.path.dirname(os.path.abspath(__file__))
STATIC_FOLDER_PATH = os.path.join(SCRIPT_FOLDER_PATH, '..', 'static')
EXPLAIN_FILE_PATH  = os.path.join(STATIC_FOLDER_PATH, 'products', 'detailizer4', 'images', 'UserInterface.svg')
PANEL_FILE_PATH    = os.path.join(STATIC_FOLDER_PATH, 'news', 'images', 'FixelDetailizer4UserInterface001.svg')
OPTIONS_FILE_PATH  = os.path.join(STATIC_FOLDER_PATH, 'news', 'images', 'FixelDetailizer4UserInterface002.svg')
FONTS_FOLDER_PATH = os.path.join(os.environ.get('WINDIR', 'C:/Windows'), 'Fonts')

D_FONT_FILE = {
    'ui'         : 'segoeui.ttf',  #<! Segoe UI: the panel
    'uiSemi'     : 'seguisb.ttf',
    'uiBold'     : 'segoeuib.ttf',
    'text'       : 'arial.ttf',    #<! Arial: the wordmark and the explanations
    'textBold'   : 'arialbd.ttf',
    'textItalic' : 'ariali.ttf',
}

# The image [Pixel]
CANVAS_WIDTH  = 860
CANVAS_HEIGHT = 592
PANEL_X       = 230 #<! Left of the panel
PANEL_Y       = 36  #<! Top of the panel (Below the tab bar)
PANEL_WIDTH   = 390 #<! As in the manifest of the plug in
PANEL_HEIGHT  = 524
TAB_HEIGHT    = 28

# The Options window [Pixel]
DIALOG_WIDTH      = 285
DIALOG_HEIGHT     = 241 #<! Without the title bar
DIALOG_TITLE_SIZE = 32

# The options and their default values
L_OPTION = [('Live Preview:', ''), ('Layer Mode:', 'Active Layer'), ('Luminosity Space:', 'YCgCo'),
            ('Theme:', 'Auto (Photoshop)'), ('Accent:', 'Red')]

# The colors of the panel (Theme `dark`, accent `red`)
D_CLR = {
    'panel'       : '#535353', 'card'        : '#686868', 'cardBorder'   : '#737373',
    'track'       : '#4c4c4c', 'trackBorder' : '#3c3c3c', 'thumb'        : '#787878', 'thumbBorder' : '#3a3a3a',
    'input'       : '#525252', 'inputBorder' : '#3d3d3d', 'button'       : '#6f6f6f', 'buttonBorder': '#3f3f3f',
    'switch'      : '#494949', 'switchBorder': '#3a3a3a', 'switchThumb'  : '#767676',
    'text'        : '#ececec', 'muted'       : '#9c9c9c', 'logo'         : '#d4d4d4', 'logoMuted'   : '#929292',
    'cta'         : '#ef4a4a', 'ctaBorder'   : '#a22d2d', 'accentOn'     : '#ff6b6b', 'monogram'    : '#ef4a4a',
    'tabBar'      : '#424242', 'white'       : '#ffffff', 'black'        : '#1b1b1b',
}

# The wordmark: (Text, font, color)
L_WORD = [('Detail', 'textBold', D_CLR['logo']), ('izer', 'textBold', D_CLR['logoMuted']), ('4', 'textBold', D_CLR['logo'])]

# The values shown in the panel
L_BAND      = [('Small', 25), ('Medium Small', 40), ('Medium', 15), ('Medium Large', 65), ('Large', 125)]
BAND_MAX     = 250
INTENSITY    = 75
PRESET_NAME  = 'Custom'

# The icons of the panel (View box of 16 x 16)
D_ICON = {
    'plus'    : 'M7.2 2.5h1.6v4.7h4.7v1.6H8.8v4.7H7.2V8.8H2.5V7.2h4.7V2.5z',
    'trash'   : 'M6 2h4l.7 1.2H13v1.4H3V3.2h2.3L6 2zm-1.8 3.8h7.6l-.6 8.2H4.8l-.6-8.2z',
    'home'    : 'M8 1.8 1.6 7.3h1.9v6.2h3.5V9.8h2v3.7h3.5V7.3h1.9L8 1.8z',
    'options' : 'M9.4 1.6H6.6l-.4 1.8a5 5 0 0 0-1.3.7l-1.7-.6-1.4 2.4 1.4 1.2a5.2 5.2 0 0 0 0 1.6l-1.4 1.2 1.4 2.4 1.7-.6c.4.3.8.6 1.3.7l.4 1.8h2.8l.4-1.8c.5-.1.9-.4 1.3-.7l1.7.6 1.4-2.4-1.4-1.2a5.2 5.2 0 0 0 0-1.6l1.4-1.2-1.4-2.4-1.7.6a5 5 0 0 0-1.3-.7l-.4-1.8zM8 10.4A2.4 2.4 0 1 1 8 5.6a2.4 2.4 0 0 1 0 4.8z',
    'guide'   : 'M3.2 1.6h6.4L12.8 4.8v9.6H3.2V1.6zm1.4 1.4v10h6.8V5.6H8.8V3H4.6z',
    'about'   : 'M7.1 12.1h1.8v1.7H7.1v-1.7zm1.7-1.7H7.2c0-1.4.3-2.1 1.2-2.7.6-.4.9-.8.9-1.4 0-.7-.5-1.2-1.3-1.2-.8 0-1.3.5-1.4 1.3H4.9c.1-1.7 1.3-2.8 3.2-2.8 1.9 0 3.1 1 3.1 2.6 0 1.1-.5 1.8-1.4 2.4-.7.5-1 .9-1 1.8z',
}
CHEVRON_D = 'M0 1.4 1.4 0 5 3.6 8.6 0 10 1.4 5 6.4z' #<! View box of 10 x 7

# The monogram of the panel (View box of 1024 x 1024, in the coordinates of its transform)
L_MONOGRAM_D = [
    'M4858 10235 c-2 -1 -50 -5 -108 -9 -58 -3 -116 -8 -130 -11 -14 -2 -50 -6 -80 -9 -60 -5 -74 -7 -264 -37 -72 -11 -133 -22 -136 -24 -3 -2 -26 -6 -50 -10 -94 -14 -412 -99 -582 -156 -546 -182 -1005 -424 -1473 -775 -82 -62 -161 -123 -175 -136 -14 -13 -55 -48 -90 -78 -243 -205 -529 -511 -739 -790 -39 -52 -75 -100 -79 -105 -5 -6 -40 -57 -79 -115 -252 -376 -484 -847 -611 -1240 -54 -169 -105 -346 -116 -400 -2 -14 -11 -54 -20 -90 -8 -36 -17 -76 -20 -90 -2 -14 -9 -47 -15 -75 -6 -27 -13 -66 -16 -85 -12 -77 -34 -238 -40 -285 -3 -27 -8 -63 -10 -80 -26 -192 -26 -857 0 -1016 2 -13 6 -49 9 -79 9 -87 41 -302 61 -405 18 -92 28 -137 55 -246 17 -68 35 -137 40 -154 32 -108 103 -333 110 -350 5 -11 35 -85 66 -165 118 -301 295 -638 489 -930 86 -130 286 -401 328 -445 7 -7 37 -41 67 -76 600 -696 1401 -1229 2280 -1516 162 -53 447 -129 550 -147 14 -3 50 -9 80 -15 157 -30 239 -42 370 -56 30 -4 71 -8 90 -10 226 -26 861 -26 997 -1 10 2 50 7 88 10 39 4 80 8 90 10 11 2 43 7 70 10 390 52 927 205 1295 369 170 76 197 89 220 101 14 8 72 38 130 68 267 140 589 351 806 528 17 14 53 43 80 65 208 171 546 511 675 680 13 17 26 32 29 35 13 11 142 182 212 280 67 95 228 345 228 355 0 2 19 36 43 77 48 81 177 337 221 438 208 476 343 971 401 1475 23 199 30 335 30 600 0 226 -8 428 -19 495 -3 14 -7 50 -10 80 -5 58 -28 218 -41 295 -66 391 -175 751 -356 1185 -39 94 -212 430 -284 550 -125 211 -304 465 -470 667 -173 209 -509 543 -681 675 -16 12 -31 25 -34 28 -16 20 -236 181 -355 262 -496 334 -1002 563 -1580 714 -121 31 -280 67 -350 78 -16 3 -70 12 -120 20 -104 18 -164 26 -220 31 -22 2 -65 6 -95 10 -30 3 -77 8 -105 11 -55 5 -651 14 -657 9z m-138 -1670 c130 -17 212 -36 318 -71 74 -25 151 -60 227 -104 40 -22 155 -100 165 -110 3 -3 21 -17 40 -30 19 -13 37 -27 40 -30 3 -3 25 -21 50 -40 25 -19 51 -40 58 -47 7 -7 18 -13 23 -13 27 0 7 -23 -163 -198 -90 -92 -91 -92 -112 -74 -26 23 -123 82 -135 82 -5 0 -11 4 -13 8 -5 12 -182 121 -259 159 -69 34 -206 74 -304 88 -86 13 -276 12 -367 -1 -165 -25 -352 -101 -507 -207 -42 -28 -121 -97 -176 -152 -158 -158 -267 -333 -343 -553 l-37 -107 -3 -767 -3 -767 618 0 c340 0 627 0 638 -1 20 0 20 -6 20 -192 l0 -193 -637 0 -638 0 0 -1475 0 -1475 -192 0 -193 0 0 2225 c0 1224 4 2275 8 2335 10 133 21 232 32 295 3 14 7 41 10 60 42 269 143 517 294 715 210 277 591 516 956 600 80 19 192 37 255 42 41 3 76 6 78 8 4 4 205 -4 252 -10z m1480 -2889 c123 -18 313 -66 385 -96 299 -126 490 -259 620 -432 28 -37 46 -54 51 -47 6 11 6 90 0 489 l-1 85 198 1 197 1 0 -1661 0 -1661 -172 2 c-95 1 -184 2 -198 2 l-26 1 1 283 c1 155 -1 286 -3 290 -2 4 -34 -19 -70 -51 -378 -330 -586 -446 -922 -512 -156 -31 -364 -32 -540 -4 -128 20 -330 90 -468 161 -188 98 -310 188 -467 347 -272 274 -380 507 -455 982 -6 38 -13 83 -16 99 -8 43 -7 232 0 285 33 228 105 421 228 610 288 445 782 773 1243 825 33 4 61 8 63 10 6 5 308 -3 352 -9z',
    'M5830 5280 c-19 -5 -48 -12 -65 -15 -16 -3 -37 -8 -45 -10 -8 -2 -26 -6 -40 -9 -41 -8 -71 -15 -88 -20 -9 -3 -32 -8 -50 -11 -70 -12 -260 -118 -362 -203 -119 -99 -242 -242 -317 -367 -53 -90 -122 -266 -138 -355 -3 -14 -9 -47 -14 -75 -10 -52 -8 -332 3 -375 3 -14 11 -49 17 -78 66 -321 287 -647 562 -831 271 -181 543 -235 862 -171 573 114 936 441 1078 970 42 154 53 329 31 478 -77 521 -502 935 -1078 1053 -113 23 -302 33 -356 19z',
]

# The explanations: the colors (Line, fill), the marked rectangle (x, y, width, height in the panel),
# the side and the height of the leader line (In the panel), the top of the text (In the image) and the text.
# `*...*` is italic and `**...**` is bold.
L_NOTE = [
    {
        'clr'   : ('#0e8088', '#b0e3e6'), 'rect' : (12, 66, 366, 31), 'side' : 'right', 'lineY' : 81, 'textY' : 126,
        'title' : ['Presets'],
        'body'  : ['Pick a built in preset or', 'save your own settings'],
    },
    {
        'clr'   : ('#9673a6', '#e1d5e7'), 'rect' : (12, 102, 366, 226), 'side' : 'left', 'lineY' : 156, 'textY' : 200,
        'title' : ['Scale Boost'],
        'body'  : ['Boost each scale detail using', 'state of the art *Edge*', '*Preserving* and *Halos Free*', '**Multi Scale Decomposition**', '**Engine**'],
    },
    {
        'clr'   : ('#6c8ebf', '#dae8fc'), 'rect' : (12, 335, 366, 53), 'side' : 'left', 'lineY' : 362, 'textY' : 344,
        'title' : ['Intensity Control'],
        'body'  : ['Adjust the overall intensity of', 'the filter'],
    },
    {
        'clr'   : ('#82b366', '#d5e8d4'), 'rect' : (206, 396, 172, 30), 'side' : 'right', 'lineY' : 411, 'textY' : 372,
        'title' : ['Luminosity Mode'],
        'body'  : ['ON: apply the filter on the', 'luminosity only, so colors do', 'not shift. OFF: apply it on', 'each color channel'],
    },
    {
        'clr'   : ('#d79b00', '#ffe6cc'), 'rect' : (12, 429, 366, 32), 'side' : 'right', 'lineY' : 445, 'textY' : 494,
        'title' : ['Apply, Cancel & Preview'],
        'body'  : ['Apply the current settings,', 'Cancel to restore the document', '(`Alt` + Click resets sliders)', 'and Preview the effect or the', 'input image'],
    },
    {
        'clr'   : ('#b85450', '#f8cecc'), 'rect' : (12, 477, 144, 36), 'side' : 'left', 'lineY' : 495, 'textY' : 430,
        'title' : ['Home Page, Options,', 'User Guide & About'],
        'body'  : ['Shortcuts to Home Page (Fixel', 'Algorithms), Options Menu,', 'User Guide & About Window', '(Version)'],
    },
]

NOTE_LINE_WIDTH = 5
NOTE_LEFT_X     = (110, 188) #<! The start of the leader line, the right of the text
NOTE_RIGHT_X    = (742, 672) #<! The end of the leader line, the left of the text


# %% Auxiliary Functions

# Text

D_FONT = {} #<! The loaded fonts

def GetFont( fontName: str ) -> TTFont:

    if fontName not in D_FONT:
        D_FONT[fontName] = TTFont(os.path.join(FONTS_FOLDER_PATH, D_FONT_FILE[fontName]))

    return D_FONT[fontName]

def GlyphNames( textStr: str, oFont: TTFont ) -> List[str]:

    dCmap = oFont.getBestCmap()

    return [dCmap[ord(charStr)] for charStr in textStr]

def TextWidth( textStr: str, fontName: str, fontSize: float, letterSpacing: float = 0.0 ) -> float:

    oFont    = GetFont(fontName)
    valScale = fontSize / oFont['head'].unitsPerEm

    return sum(oFont['hmtx'][nameStr][0] * valScale + letterSpacing for nameStr in GlyphNames(textStr, oFont))

def Text( textStr: str, fontName: str, fontSize: float, valX: float, valCenter: float, fillClr: str, letterSpacing: float = 0.0 ) -> str:
    """
    A text as a path: `valX` is its left and `valCenter` the middle of its line.
    """

    oFont     = GetFont(fontName)
    oGlyphSet = oFont.getGlyphSet()
    valScale  = fontSize / oFont['head'].unitsPerEm
    valBase   = valCenter + (oFont['hhea'].ascent + oFont['hhea'].descent) * valScale / 2
    oPen      = SVGPathPen(oGlyphSet, ntos = lambda valNum: f'{valNum:.2f}'.rstrip('0').rstrip('.'))
    for nameStr in GlyphNames(textStr, oFont):
        oGlyphSet[nameStr].draw(TransformPen(oPen, (valScale, 0, 0, -valScale, valX, valBase)))
        valX += oFont['hmtx'][nameStr][0] * valScale + letterSpacing

    return f'<path fill="{fillClr}" d="{oPen.getCommands()}"/>'

def CenteredText( textStr: str, fontName: str, fontSize: float, valCenterX: float, valCenter: float, fillClr: str, letterSpacing: float = 0.0 ) -> str:

    valX = valCenterX - TextWidth(textStr, fontName, fontSize, letterSpacing) / 2

    return Text(textStr, fontName, fontSize, valX, valCenter, fillClr, letterSpacing)

# Shapes

def Rect( valX: float, valY: float, valWidth: float, valHeight: float, fillClr: str, strokeClr: str = '', valRadius: float = 0 ) -> str:
    """
    A box as drawn by the style sheet: the border (1 pixel) is inside of the box.
    """

    if strokeClr:
        valX, valY, valWidth, valHeight = valX + 0.5, valY + 0.5, valWidth - 1, valHeight - 1
        valRadius                       = max(valRadius - 0.5, 0)

    strokeStr = f' stroke="{strokeClr}"' if strokeClr else ''

    return f'<rect x="{valX:g}" y="{valY:g}" width="{valWidth:g}" height="{valHeight:g}" rx="{valRadius:g}" fill="{fillClr}"{strokeStr}/>'

def Icon( pathStr: str, valX: float, valY: float, valSize: float, fillClr: str ) -> str:

    return f'<path fill="{fillClr}" transform="translate({valX:g} {valY:g}) scale({valSize / 16:g})" d="{pathStr}"/>'

# Controls

def Chevron( valX: float, valY: float ) -> str:

    return f'<path fill="{D_CLR["text"]}" transform="translate({valX:g} {valY:g})" d="{CHEVRON_D}"/>'

def Switch( valX: float, valY: float, isOn: bool = True, offClr: str = D_CLR['muted'] ) -> List[str]:
    """
    A toggle, 56 x 22.
    """

    if isOn:
        labelStr, labelX, labelClr, thumbX = 'ON', 17, D_CLR['accentOn'], 36
    else:
        labelStr, labelX, labelClr, thumbX = 'OFF', 39, offClr, 1

    return [
        Rect(valX, valY, 56, 22, D_CLR['switch'], D_CLR['switchBorder'], 4),
        CenteredText(labelStr, 'uiSemi', 11, valX + labelX, valY + 11, labelClr, 0.3),
        Rect(valX + thumbX, valY + 1, 17, 18, D_CLR['switchThumb'], D_CLR['buttonBorder'], 3),
    ]

def SliderRow( labelStr: str, valValue: int, valMax: int, valY: float, valMin: int = 0, trackX: int = 121, trackWidth: int = 194,
               boxX: int = 325, boxWidth: int = 38, isCentered: bool = False, tickClr: str = D_CLR['muted'] ) -> List[str]:
    """
    A row of a card: the label, the fader and the numeric box. `valY` is its top.
    A centered fader has a tick at its middle.
    """

    valCenter = valY + 12
    valThumbX = trackX + ((valValue - valMin) / (valMax - valMin)) * (trackWidth - 11)
    numStr    = str(valValue)

    lSvg = [
        Text(labelStr, 'ui', 11.5, 27, valCenter, D_CLR['text']),
        Rect(trackX, valY + 8, trackWidth, 7, D_CLR['track'], D_CLR['trackBorder'], 4),
    ]
    if isCentered:
        lSvg.append(f'<rect x="{trackX + trackWidth / 2:g}" y="{valY + 19:g}" width="1" height="4" fill="{tickClr}" opacity="0.65"/>')

    return lSvg + [
        Rect(valThumbX, valY + 1, 11, 21, D_CLR['thumb'], D_CLR['thumbBorder'], 3),
        Rect(boxX, valY, boxWidth, 24, D_CLR['input'], D_CLR['inputBorder'], 3),
        Text(numStr, 'ui', 12, boxX + boxWidth - 6 - TextWidth(numStr, 'ui', 12), valCenter, D_CLR['text']),
    ]

def ButtonBar( valX: float, valY: float, valWidth: int, valHeight: int, lButton: List[Tuple[str, float]], iconSize: float ) -> List[str]:
    """
    Joined buttons with icons. A button is (Icon, opacity).
    """

    numButtons = len(lButton)
    barWidth   = numButtons * valWidth + 2
    clipName   = f'bar{valX:g}x{valY:g}'.replace('.', '_')
    lSvg       = [Rect(valX, valY, barWidth, valHeight + 2, D_CLR['buttonBorder'], '', 4)]
    lSvg.append(f'<clipPath id="{clipName}">{Rect(valX + 1, valY + 1, barWidth - 2, valHeight, D_CLR["panel"], "", 3)}</clipPath>')
    lSvg.append(Rect(valX + 1, valY + 1, barWidth - 2, valHeight, D_CLR['panel'], '', 3))
    lSvg.append(f'<g clip-path="url(#{clipName})">')
    for ii, (iconName, valOpacity) in enumerate(lButton):
        valLeft   = valX + 1 + ii * valWidth
        isLast    = ii == numButtons - 1
        valInner  = valWidth if isLast else valWidth - 1
        lSvg     += [f'<g opacity="{valOpacity:g}">', Rect(valLeft, valY + 1, valInner, valHeight, D_CLR['button'])]
        lSvg     += [Icon(D_ICON[iconName], valLeft + (valInner - iconSize) / 2, valY + 1 + (valHeight - iconSize) / 2, iconSize, D_CLR['text']), '</g>']
        if not isLast:
            lSvg.append(Rect(valLeft + valInner, valY + 1, 1, valHeight, D_CLR['buttonBorder']))

    return lSvg + ['</g>']

# Parts of the image

def Header( lWord: List[Tuple[str, str, str]], wordSize: int = 30 ) -> List[str]:
    """
    The monogram and the wordmark, centered together.
    """

    valWord  = sum(TextWidth(wordStr, fontName, wordSize, -0.6) for wordStr, fontName, _ in lWord)
    valLeft   = 15 + (360 - (32 + 10 + valWord)) / 2
    valX      = valLeft + 42
    lSvg      = [f'<g fill="{D_CLR["monogram"]}" transform="translate({valLeft + 1:.2f} 23.5) scale({30 / 1024:g}) translate(0 1024) scale(0.1 -0.1)">']
    lSvg     += [f'<path d="{pathStr}"/>' for pathStr in L_MONOGRAM_D] + ['</g>']
    lSvg.append(Text('Fixel', 'text', 12.5, valX + 1, 21, D_CLR['logoMuted'], 0.5))
    for wordStr, fontName, fillClr in lWord:
        lSvg.append(Text(wordStr, fontName, wordSize, valX, 42.5, fillClr, -0.6))
        valX += TextWidth(wordStr, fontName, wordSize, -0.6)

    return lSvg

def Presets( presetName: str, valY: float = 69, selectX: int = 77 ) -> List[str]:
    """
    The presets bar.
    """

    lSvg  = [Text('Presets', 'ui', 11.5, 17, valY + 12.5, D_CLR['text']), Rect(selectX, valY, 313 - selectX, 25, D_CLR['button'], D_CLR['buttonBorder'], 4)]
    lSvg += [Text(presetName, 'ui', 11.5, selectX + 8, valY + 12.5, D_CLR['text']), Chevron(295, valY + 9)]

    return lSvg + ButtonBar(321, valY, 26, 23, [('plus', 1.0), ('trash', 0.36)], 12)

def Footer( valY: float, mutedClr: str = D_CLR['muted'] ) -> List[str]:
    """
    The utility buttons and the copyright. `valY` is the top of the buttons.
    """

    lSvg  = ButtonBar(15, valY, 34, 27, [('home', 1.0), ('options', 1.0), ('guide', 1.0), ('about', 1.0)], 13)
    lSvg.append(Text('© Fixel Algorithms', 'uiSemi', 10, 167, valY + 6.5, mutedClr, 3.1))
    lSvg.append(Text('www.fixelalgorithms.co', 'uiSemi', 10, 167, valY + 21.5, mutedClr, 3.1))
    lSvg.append(Rect(167, valY + 27, TextWidth('www.fixelalgorithms.co', 'uiSemi', 10, 3.1), 1, mutedClr))

    return lSvg

def Panel() -> List[str]:
    """
    The panel, in its own coordinates.
    """

    lSvg  = [Rect(0, 0, PANEL_WIDTH, PANEL_HEIGHT, D_CLR['panel'])] + Header(L_WORD)
    lSvg += Presets(PRESET_NAME)

    # Contrast card
    lSvg += [Rect(15, 105, 360, 220, D_CLR['card'], '', 5), Rect(19, 105, 352, 1, D_CLR['cardBorder'])]
    lSvg.append(CenteredText('CONTRAST', 'uiSemi', 11, 195, 125.5, D_CLR['text'], 5))
    for ii, (labelStr, valValue) in enumerate(L_BAND):
        lSvg += SliderRow(labelStr, valValue, BAND_MAX, 149 + ii * 35)

    # Intensity card
    lSvg += [Rect(15, 338, 360, 47, D_CLR['card'], '', 5), Rect(19, 338, 352, 1, D_CLR['cardBorder'])]
    lSvg += SliderRow('Intensity Level', INTENSITY, 100, 350)

    # Mode row
    lSvg.append(Text('Luminosity Mode', 'ui', 11.5, 310 - TextWidth('Luminosity Mode', 'ui', 11.5), 411, D_CLR['text']))
    lSvg += Switch(319, 400)

    # Action row
    valPreviewX = 310 - TextWidth('Preview', 'ui', 11.5)
    valResetX   = 155 + 10 + (valPreviewX - 10 - 165 - 70) / 2 #<! Centered between `Apply` and `Preview`
    lSvg += [Rect(15, 432, 140, 26, D_CLR['cta'], D_CLR['ctaBorder'], 4), CenteredText('Apply', 'uiSemi', 12, 85, 445, D_CLR['white'])]
    lSvg += [Rect(valResetX, 432, 70, 26, D_CLR['button'], D_CLR['buttonBorder'], 4), CenteredText('Cancel', 'uiSemi', 12, valResetX + 35, 445, D_CLR['text'])]
    lSvg += [Text('Preview', 'ui', 11.5, valPreviewX, 445, D_CLR['text'])] + Switch(319, 434)

    return lSvg + Footer(481)

def TabBar( titleStr: str ) -> List[str]:
    """
    The tab of the panel in Photoshop.
    """

    valTabWidth = TextWidth(titleStr, 'uiBold', 11) + 18
    valRight    = PANEL_X + PANEL_WIDTH
    lSvg        = [Rect(PANEL_X, 8, PANEL_WIDTH, 28, D_CLR['tabBar']), Rect(PANEL_X, 8, valTabWidth, 28, D_CLR['panel'])]
    lSvg.append(Text(titleStr, 'uiBold', 11, PANEL_X + 9, 22, D_CLR['text']))
    lSvg.append(f'<path fill="none" stroke="{D_CLR["text"]}" stroke-width="1.2" d="M{valRight - 39} 18.5l3.5 3.5-3.5 3.5M{valRight - 34} 18.5l3.5 3.5-3.5 3.5"/>')
    lSvg.append(Rect(valRight - 23, 16, 1, 12, D_CLR['muted']))
    lSvg += [Rect(valRight - 16, 18 + 3 * ii, 10, 1, D_CLR['text']) for ii in range(4)]

    return lSvg

def NoteLine( lineStr: str, valX: float, valCenter: float, isRightAligned: bool ) -> List[str]:
    """
    A line of an explanation with its italic and bold parts. `valX` is its left, or its right.
    """

    dFontName = {'**': 'textBold', '*': 'textItalic', '': 'text'}
    lPart     = []
    for partStr in re.split(r'(\*\*[^*]+\*\*|\*[^*]+\*)', lineStr.replace('`', '')):
        markStr = '**' if partStr.startswith('**') else ('*' if partStr.startswith('*') else '')
        if partStr:
            lPart.append((partStr.strip('*'), dFontName[markStr]))

    if isRightAligned:
        valX -= sum(TextWidth(partStr, fontName, 12) for partStr, fontName in lPart)

    lSvg = []
    for partStr, fontName in lPart:
        lSvg.append(Text(partStr, fontName, 12, valX, valCenter, '#808080'))
        valX += TextWidth(partStr, fontName, 12)

    return lSvg

def Notes( lNote: List[dict] ) -> List[str]:
    """
    The marked areas, the leader lines and the explanations.
    """

    lSvg = []
    for dNote in lNote:
        lineClr, fillClr                = dNote['clr']
        valX, valY, valWidth, valHeight = dNote['rect']
        valX, valY                      = valX + PANEL_X, valY + PANEL_Y
        isLeft                          = dNote['side'] == 'left'
        valLineY                        = dNote['lineY'] + PANEL_Y
        valFrom, valTo                  = (NOTE_LEFT_X[0], valX) if isLeft else (valX + valWidth, NOTE_RIGHT_X[0])
        textX                           = NOTE_LEFT_X[1] if isLeft else NOTE_RIGHT_X[1]

        lSvg.append(f'<rect x="{valX}" y="{valY}" width="{valWidth}" height="{valHeight}" fill="{fillClr}" fill-opacity="0.5" stroke="{lineClr}" stroke-opacity="0.5" stroke-width="{NOTE_LINE_WIDTH}"/>')
        lSvg.append(f'<path stroke="{lineClr}" stroke-width="{NOTE_LINE_WIDTH}" d="M{valFrom} {valLineY}H{valTo}"/>')

        valCenter = dNote['textY'] + 8
        for titleStr in dNote['title']:
            valLeft = textX - TextWidth(titleStr, 'textBold', 16) if isLeft else textX
            lSvg.append(Text(titleStr, 'textBold', 16, valLeft, valCenter, '#e6e6e6'))
            valCenter += 19
        valCenter -= 2
        for lineStr in dNote['body']:
            lSvg      += NoteLine(lineStr, textX, valCenter, isLeft)
            valCenter += 14

    return lSvg


def Options( lOption: List[Tuple[str, str]] = L_OPTION, dialogWidth: int = DIALOG_WIDTH, labelRight: int = 116 ) -> List[str]:
    """
    The Options window, with the title bar of Photoshop.
    """

    valRight = dialogWidth - 16
    ctrlX    = labelRight + 10
    lSvg     = [Rect(0, 0, dialogWidth, DIALOG_TITLE_SIZE, D_CLR['white']), Rect(0, DIALOG_TITLE_SIZE, dialogWidth, DIALOG_HEIGHT, D_CLR['panel'])]
    lSvg.append(Text('Options', 'ui', 12, 12, DIALOG_TITLE_SIZE / 2, D_CLR['black']))
    lSvg.append(f'<path stroke="{D_CLR["black"]}" d="M{dialogWidth - 22} 11l10 10M{dialogWidth - 12} 11l-10 10"/>')
    lSvg.append(f'<g transform="translate(0 {DIALOG_TITLE_SIZE})">')

    # The rows: (Top, height), a divider is between the 3rd and the 4th
    for (labelStr, valueStr), (valY, valHeight) in zip(lOption, [(16, 22), (48, 25), (83, 25), (123, 25), (158, 25)]):
        valCenter = valY + valHeight / 2
        lSvg.append(Text(labelStr, 'ui', 11.5, labelRight - TextWidth(labelStr, 'ui', 11.5), valCenter, D_CLR['text']))
        if valueStr:
            lSvg += [Rect(ctrlX, valY, valRight - ctrlX, valHeight, D_CLR['button'], D_CLR['buttonBorder'], 4)]
            lSvg += [Text(valueStr, 'ui', 11.5, ctrlX + 8, valCenter, D_CLR['text']), Chevron(valRight - 18, valCenter - 3.5)]
        else:
            lSvg += Switch(ctrlX, valY)

    lSvg.append(Rect(16, 120, valRight - 16, 1, D_CLR['trackBorder']))
    lSvg += [Rect(16, 198, valRight - 16, 27, D_CLR['button'], D_CLR['buttonBorder'], 4), CenteredText('Close', 'uiSemi', 12, dialogWidth / 2, 211.5, D_CLR['text'])]

    return lSvg + ['</g>']


def WriteSvg( filePath: str, valWidth: int, valHeight: int, lBody: List[str] ) -> None:

    lSvg = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{valWidth}" height="{valHeight}" viewBox="0 0 {valWidth} {valHeight}">']
    lSvg += lBody + ['</svg>']

    os.makedirs(os.path.dirname(filePath), exist_ok = True)
    with open(filePath, 'w', encoding = 'utf-8', newline = '\r\n') as hFile:
        hFile.write('\n'.join(lSvg) + '\n')

    print(f'Written: {os.path.normpath(filePath)}')


# %% Main

def Main() -> None:

    lPanel = TabBar('Fixel Detailizer 4 PS') + [f'<g transform="translate({PANEL_X} {PANEL_Y})">'] + Panel() + ['</g>']

    # The panel with its explanations
    WriteSvg(EXPLAIN_FILE_PATH, CANVAS_WIDTH, CANVAS_HEIGHT, lPanel + Notes(L_NOTE))

    # The panel alone: moved to the corner of the image
    lBody = [f'<g transform="translate({-PANEL_X} {TAB_HEIGHT - PANEL_Y})">'] + lPanel + ['</g>']
    WriteSvg(PANEL_FILE_PATH, PANEL_WIDTH, TAB_HEIGHT + PANEL_HEIGHT, lBody)

    WriteSvg(OPTIONS_FILE_PATH, DIALOG_WIDTH, DIALOG_TITLE_SIZE + DIALOG_HEIGHT, Options())


if __name__ == '__main__':
    Main()
