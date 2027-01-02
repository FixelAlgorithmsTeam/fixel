# %% [markdown]
#
# [![Fixel Algorithms](https://fixelalgorithms.co/images/CCExt.png)](https://fixelalgorithms.gitlab.io)
#
# # Fixel Algorithms - Zone Selector 3 User Interface Image
# Draws the panel of Fixel Zone Selector 3 (With and without explanations) and its Options window as SVG's.
#
#  - The sizes and colors of the panel are the ones of its style sheet (Dark theme, red accent).
#  - The histogram is an illustration: the panel shows the one of the image during a preview.
#  - The explanations follow the image of Zone Selector 2.
#  - The drawing functions are the ones of `FixelDetailizerUi.py`.
#  - `FixelZoneSelectorShowcase.py` draws the panel with other values.
#
# Usage:
#
# ```
# python tools/FixelZoneSelectorUi.py  #<! Writes the images of the product page and the user guide
# ```
#
# > Script by:
# > - Royi Avital RoyiAvital@fixelalgorithms.com
#
# ## Revision History
#
# | Version | Date       | User        |Content / Changes                                                   |
# |---------|------------|-------------|--------------------------------------------------------------------|
# | 1.0.001 | 2027_01_02 | Royi Avital | The values of the panel are a parameter                            |
# | 1.0.000 | 2027_01_01 | Royi Avital | First version                                                      |

# %% Packages

# Miscellaneous
import math
import os

# Typing
from typing import Dict, List, Sequence

# Shared drawing functions
from FixelDetailizerUi import D_CLR, DIALOG_HEIGHT, DIALOG_TITLE_SIZE
from FixelDetailizerUi import CenteredText, Footer, Header, Notes, Options, Presets, Rect, SliderRow, Switch, TabBar, Text, WriteSvg


# %% Constants

SCRIPT_FOLDER_PATH = os.path.dirname(os.path.abspath(__file__))
STATIC_FOLDER_PATH = os.path.join(SCRIPT_FOLDER_PATH, '..', 'static')
EXPLAIN_FILE_PATH  = os.path.join(STATIC_FOLDER_PATH, 'products', 'zoneselector3', 'images', 'UserInterface.svg')
PANEL_FILE_PATH    = os.path.join(STATIC_FOLDER_PATH, 'news', 'images', 'FixelZoneSelector3UserInterface001.svg')
OPTIONS_FILE_PATH  = os.path.join(STATIC_FOLDER_PATH, 'news', 'images', 'FixelZoneSelector3UserInterface002.svg')

# The image [Pixel]
CANVAS_WIDTH  = 860
CANVAS_HEIGHT = 624
PANEL_X       = 230 #<! Left of the panel (As in `FixelDetailizerUi.py`)
PANEL_Y       = 36  #<! Top of the panel (Below the tab bar)
PANEL_WIDTH   = 390 #<! As in the manifest of the plug in
PANEL_HEIGHT  = 580
TAB_HEIGHT    = 28

# The Options window: wider than the one of the other products
DIALOG_WIDTH       = 295
DIALOG_LABEL_RIGHT = 120
L_OPTION           = [('Live Preview:', ''), ('Kernel Type:', 'Smooth (Gaussian)'), ('Luminosity Space:', 'YCgCo'),
                      ('Theme:', 'Auto (Photoshop)'), ('Accent:', 'Red')]

MUTED_CLR     = '#b0b0b0' #<! The muted text of this panel is lighter than the one of Detailizer
PLOT_CLR      = '#434343'
HISTOGRAM_CLR = '#ececec'

# The wordmark: (Text, font, color)
L_WORD = [('Zone', 'textBold', D_CLR['logo']), ('Selector', 'textBold', D_CLR['logoMuted']), ('3', 'textBold', D_CLR['logo'])]

L_ZONE   = ['0', 'I', 'II', 'III', 'IV', 'V', 'VI', 'VII', 'VIII', 'IX', 'X']
L_SOURCE = ['Lum', 'R', 'G', 'B', 'Sat']
L_VIEW   = ['Composite', 'Mask']

# The values shown in the panel
D_STATE = {
    'preset'   : 'Custom',
    'zoneGain' : [0, 0, 0, 0, 1, 1, 1, 0, 0, 0, 0], #<! Midtones
    'source'   : 0,    #<! Index in `L_SOURCE`
    'contrast' : 10,
    'feather'  : 3,
    'view'     : 0,    #<! Index in `L_VIEW`
    'autoMin'  : 0.04, #<! Range of the source as used by `Auto Tone`
    'autoMax'  : 0.95,
    'vHist'    : None, #<! 256 heights in [0, 1] (`None` for an illustration)
}

# The plot: the curve over the histogram [Pixel]
PLOT_X      = 28
PLOT_Y      = 134
PLOT_WIDTH  = 336
PLOT_HEIGHT = 62

# The quick shapes: (Path in a view box of 24 x 15, zones of the shape)
L_SHAPE = [
    ('M2 13.5V2.5h4.5L11.5 13.5Z', (0, 1, 2)),
    ('M5.5 13.5L10.2 2.5h3.6l4.7 11Z', (4, 5, 6)),
    ('M22 13.5V2.5h-4.5L12.5 13.5Z', (8, 9, 10)),
    ('M2 13.5V2.5h3.6L9.5 13.5ZM22 13.5V2.5h-3.6L14.5 13.5Z', (0, 1, 2, 8, 9, 10)),
    ('M2 13.5V2.5h9.5L16.5 13.5Z', (0, 1, 2, 3, 4)),
    ('M22 13.5V2.5h-9.5L7.5 13.5Z', (6, 7, 8, 9, 10)),
]

# The boxes of the quick shapes and of the selection of the presets [Pixel]
SHAPE_X      = 27
SHAPE_Y      = 236
SHAPE_PITCH  = 47.33
SHAPE_WIDTH  = 43.3
SHAPE_HEIGHT = 24
PRESET_Y     = 66
PRESET_X     = 73

# The explanations: see `L_NOTE` of `FixelDetailizerUi.py`
L_NOTE = [
    {
        'clr'   : ('#0e8088', '#b0e3e6'), 'rect' : (12, 63, 366, 31), 'side' : 'right', 'lineY' : 78, 'textY' : 63,
        'title' : ['Presets'],
        'body'  : ['Pick a built in preset or', 'save your own settings'],
    },
    {
        'clr'   : ('#23445d', '#bac8d3'), 'rect' : (24, 130, 342, 68), 'side' : 'left', 'lineY' : 164, 'textY' : 149,
        'title' : ['Curve & Histogram'],
        'body'  : ['The mask response over the', 'histogram of the source'],
    },
    {
        'clr'   : ('#9673a6', '#e1d5e7'), 'rect' : (24, 202, 342, 28), 'side' : 'right', 'lineY' : 216, 'textY' : 201,
        'title' : ['Zones'],
        'body'  : ['11 zones, `0` to `X`, of Ansel', "Adams' *Zone System*"],
    },
    {
        'clr'   : ('#6c8ebf', '#dae8fc'), 'rect' : (24, 234, 342, 28), 'side' : 'left', 'lineY' : 248, 'textY' : 233,
        'title' : ['Quick Shapes'],
        'body'  : ['One click tonal ranges and', '`Invert` of the zones'],
    },
    {
        'clr'   : ('#d6b656', '#fff2cc'), 'rect' : (24, 308, 342, 30), 'side' : 'right', 'lineY' : 323, 'textY' : 308,
        'title' : ['Source Channel'],
        'body'  : ['Luminosity, R, G, B or', 'Saturation (L, a, b on LAB)'],
    },
    {
        'clr'   : ('#82b366', '#d5e8d4'), 'rect' : (24, 340, 342, 62), 'side' : 'left', 'lineY' : 371, 'textY' : 342,
        'title' : ['Contrast & Feather'],
        'body'  : ['Contrast sets the focus of', 'the mask and Feather', 'softens its edges'],
    },
    {
        'clr'   : ('#666666', '#f5f5f5'), 'rect' : (12, 416, 366, 28), 'side' : 'right', 'lineY' : 430, 'textY' : 415,
        'title' : ['Auto Tone'],
        'body'  : ['Stretch the range of the', 'source over the 11 zones'],
    },
    {
        'clr'   : ('#ae4132', '#fad9d5'), 'rect' : (12, 447, 366, 28), 'side' : 'left', 'lineY' : 461, 'textY' : 446,
        'title' : ['View Mode'],
        'body'  : ['Display the composite or', 'the mask'],
    },
    {
        'clr'   : ('#d79b00', '#ffe6cc'), 'rect' : (12, 480, 366, 32), 'side' : 'right', 'lineY' : 496, 'textY' : 540,
        'title' : ['Apply, Cancel & Preview'],
        'body'  : ['Apply the current settings,', 'Cancel to restore the document', '(`Alt` + Click resets controls)', 'and Preview the mask effect'],
    },
    {
        'clr'   : ('#b85450', '#f8cecc'), 'rect' : (12, 534, 144, 36), 'side' : 'left', 'lineY' : 552, 'textY' : 518,
        'title' : ['Home Page, Options,', 'User Guide & About'],
        'body'  : ['Shortcuts to the website, the', 'options, this guide and About'],
    },
]


# %% Auxiliary Functions

def Card( valY: float, valHeight: float, titleStr: str ) -> List[str]:

    return [
        Rect(15, valY, 360, valHeight, D_CLR['card'], '', 5),
        Rect(19, valY, 352, 1, D_CLR['cardBorder']),
        CenteredText(titleStr, 'uiSemi', 11, 195, valY + 18.5, D_CLR['text'], 5),
    ]

def ZoneCurve( valX: float, vZoneGain: Sequence[float], valContrast: float ) -> float:
    """
    The value of the mask for the tone `valX`: Gaussian zones followed by the contrast curve.
    A positive contrast is a sigmoid, a negative one is its inverse.
    """

    valMask = sum(valGain * math.exp(-((valX - 0.1 * kk) ** 2) / (2 * 0.0425 ** 2)) for kk, valGain in enumerate(vZoneGain))
    valMask = min(max(valMask, 0.0), 1.0)

    valSlope = 0.1 * abs(valContrast)
    if valSlope > 0:
        valLow  = 1 / (1 + math.exp(0.5 * valSlope)) #<! The sigmoid at the ends of [0, 1]
        valHigh = 1 - valLow
        if valContrast > 0:
            valMask = (1 / (1 + math.exp(-valSlope * (valMask - 0.5))) - valLow) / (valHigh - valLow)
        elif 0 < valMask < 1:
            valSig  = valMask * (valHigh - valLow) + valLow
            valMask = math.log(valSig / (1 - valSig)) / valSlope + 0.5

    return min(max(valMask, 0.0), 1.0)

def Histogram( valX: float ) -> float:
    """
    An illustrative histogram of an image. The values are in [0, 1].
    """

    lPeak    = [(0.75, 0.17, 0.07), (1.00, 0.46, 0.13), (0.55, 0.79, 0.07)] #<! (Height, center, width)
    valCount = sum(valHeight * math.exp(-((valX - valCenter) ** 2) / (2 * valWidth ** 2)) for valHeight, valCenter, valWidth in lPeak)
    valCount = valCount * (1 + 0.08 * math.sin(97 * valX) + 0.05 * math.sin(223 * valX)) #<! Texture

    return min(valCount, 1.0) if D_STATE['autoMin'] <= valX <= D_STATE['autoMax'] else 0.0

def Plot( dState: Dict ) -> List[str]:
    """
    The curve of the mask over the histogram. With `Auto Tone` the curve spans the range of the source.
    """

    valMin, valMax = dState['autoMin'], dState['autoMax']
    vHist          = dState['vHist']
    if vHist is None:
        vHist = [Histogram(bb / 255) for bb in range(256)]

    valBase = PLOT_HEIGHT - 2 #<! Bottom of the curve
    lHist   = [f'L{bb * PLOT_WIDTH / 255:.1f} {PLOT_HEIGHT - (vHist[bb] ** 0.8) * (PLOT_HEIGHT - 8):.1f}' for bb in range(256)]
    lCurve  = []
    for ii in range(169):
        valT    = min(max((ii / 168 - valMin) / (valMax - valMin), 0.0), 1.0)
        valMask = ZoneCurve(valT, dState['zoneGain'], dState['contrast'])
        lCurve.append(f'{"M" if ii == 0 else "L"}{ii * PLOT_WIDTH / 168:.1f} {valBase - valMask * (PLOT_HEIGHT - 7):.1f}')
    curveStr = ' '.join(lCurve)

    lSvg  = [Rect(PLOT_X - 1, PLOT_Y - 1, PLOT_WIDTH, PLOT_HEIGHT, PLOT_CLR, D_CLR['inputBorder'], 3)]
    lSvg += [f'<clipPath id="plot"><rect x="0" y="0" width="{PLOT_WIDTH - 2}" height="{PLOT_HEIGHT - 2}"/></clipPath>']
    lSvg += [f'<g transform="translate({PLOT_X} {PLOT_Y})" clip-path="url(#plot)">']
    for kk in range(1, 10):
        lSvg.append(f'<path stroke="{D_CLR["white"]}" stroke-opacity="0.18" stroke-dasharray="2,2" d="M{kk * PLOT_WIDTH / 10:g} 0V{PLOT_HEIGHT}"/>')
    lSvg.append(f'<path fill="{HISTOGRAM_CLR}" fill-opacity="0.36" d="M0 {PLOT_HEIGHT} {" ".join(lHist)} L{PLOT_WIDTH} {PLOT_HEIGHT} Z"/>')
    for valMarker in (valMin, valMax):
        valX = min(max(valMarker * PLOT_WIDTH, 1.5), PLOT_WIDTH - 1.5) #<! Visible at the ends as well
        lSvg.append(f'<path stroke="{D_CLR["accentOn"]}" stroke-opacity="0.75" stroke-width="1.2" stroke-dasharray="2,2" d="M{valX:.1f} 0V{PLOT_HEIGHT}"/>')
    lSvg.append(f'<path fill="{D_CLR["cta"]}" fill-opacity="0.26" d="{curveStr} L{PLOT_WIDTH} {PLOT_HEIGHT} L0 {PLOT_HEIGHT} Z"/>')
    lSvg.append(f'<path fill="none" stroke="{D_CLR["accentOn"]}" stroke-width="1.8" d="{curveStr}"/>')

    return lSvg + ['</g>']

def ZoneButtons( valY: float, vZoneGain: Sequence[float] ) -> List[str]:

    lSvg = []
    for ii, labelStr in enumerate(L_ZONE):
        valX                       = 27 + ii * 30.8
        fillClr, lineClr, labelClr = (D_CLR['cta'], D_CLR['ctaBorder'], D_CLR['white']) if vZoneGain[ii] else (D_CLR['button'], D_CLR['buttonBorder'], D_CLR['text'])
        lSvg                      += [Rect(valX, valY, 27.8, 24, fillClr, lineClr, 3), CenteredText(labelStr, 'uiSemi', 10, valX + 13.9, valY + 12, labelClr)]

    return lSvg

def ShapeButtons( valY: float, vZoneGain: Sequence[float] ) -> List[str]:
    """
    The quick shapes and the `Invert` button. A shape is selected when the zones are exactly its own.
    """

    tuZone = tuple(kk for kk, valGain in enumerate(vZoneGain) if valGain)
    lSvg   = []
    for ii, (pathStr, tuShapeZone) in enumerate(L_SHAPE):
        valX                       = round(SHAPE_X + ii * SHAPE_PITCH, 1)
        isOn                       = tuZone == tuShapeZone
        fillClr, lineClr, iconClr = (D_CLR['switch'], D_CLR['accentOn'], D_CLR['accentOn']) if isOn else (D_CLR['button'], D_CLR['buttonBorder'], D_CLR['text'])
        lSvg                      += [Rect(valX, valY, SHAPE_WIDTH, SHAPE_HEIGHT, fillClr, lineClr, 3), f'<g transform="translate({valX + 9.65:g} {valY + 4.5:g})">']
        lSvg                      += [f'<rect x="1" y="1" width="22" height="13" fill="none" stroke="{iconClr}" stroke-opacity="0.45"/>']
        lSvg                      += [f'<path fill="{iconClr}" d="{pathStr}"/>', '</g>']

    return lSvg + [Rect(311, valY, 52, 24, D_CLR['button'], D_CLR['buttonBorder'], 3), CenteredText('Invert', 'ui', 11, 337, valY + 12, D_CLR['text'])]

def SegmentBar( valX: float, valY: float, valWidth: float, lLabel: List[str], activeIdx: int ) -> List[str]:
    """
    Joined buttons of which one is selected. The height is 24.
    """

    valButton = (valWidth - 2) / len(lLabel)
    clipName  = f'segment{valX:g}x{valY:g}'
    lSvg      = [Rect(valX, valY, valWidth, 24, D_CLR['buttonBorder'], '', 4)]
    lSvg     += [f'<clipPath id="{clipName}">{Rect(valX + 1, valY + 1, valWidth - 2, 22, D_CLR["panel"], "", 3)}</clipPath>']
    lSvg     += [f'<g clip-path="url(#{clipName})">']
    for ii, labelStr in enumerate(lLabel):
        valLeft                     = valX + 1 + ii * valButton
        isActive                    = ii == activeIdx
        fillClr, fontName, labelClr = (D_CLR['switch'], 'uiSemi', D_CLR['accentOn']) if isActive else (D_CLR['button'], 'ui', D_CLR['text'])
        lSvg                       += [Rect(valLeft, valY + 1, valButton, 22, fillClr), CenteredText(labelStr, fontName, 11, valLeft + valButton / 2, valY + 12, labelClr)]
        if ii < len(lLabel) - 1:
            lSvg.append(Rect(valLeft + valButton - 1, valY + 1, 1, 22, D_CLR['buttonBorder']))

    return lSvg + ['</g>']

def Panel( dState: Dict = D_STATE ) -> List[str]:
    """
    The panel, in its own coordinates.
    """

    lSvg  = [Rect(0, 0, PANEL_WIDTH, PANEL_HEIGHT, D_CLR['panel'])] + Header(L_WORD, 29)
    lSvg += Presets(dState['preset'], PRESET_Y, PRESET_X)

    # Zones card
    lSvg += Card(101, 169, 'ZONES') + Plot(dState) + ZoneButtons(204, dState['zoneGain']) + ShapeButtons(SHAPE_Y, dState['zoneGain'])

    # Mask card
    lSvg += Card(279, 130, 'MASK')
    lSvg += [Text('Source', 'ui', 11.5, 27, 323, D_CLR['text'])] + SegmentBar(99, 311, 264, L_SOURCE, dState['source'])
    lSvg += SliderRow('Contrast', dState['contrast'], 50, 343, -50, 99, 214, 323, 40)
    lSvg += SliderRow('Feather', dState['feather'], 30, 375, 0, 99, 214, 323, 40)

    # Mode stack
    lSvg += [Text('Auto Tone', 'ui', 11.5, 17, 430, D_CLR['text'])] + Switch(317, 419, True, MUTED_CLR)
    lSvg += [Text('View Mode', 'ui', 11.5, 17, 461, D_CLR['text'])] + SegmentBar(227, 449, 146, L_VIEW, dState['view'])

    # Action row
    lSvg += [Rect(15, 483, 140, 26, D_CLR['cta'], D_CLR['ctaBorder'], 4), CenteredText('Apply', 'uiSemi', 12, 85, 496, D_CLR['white'])]
    lSvg += [Rect(178.5, 483, 70, 26, D_CLR['button'], D_CLR['buttonBorder'], 4), CenteredText('Cancel', 'ui', 12, 213.5, 496, D_CLR['text'])]
    lSvg += [Text('Preview', 'ui', 11.5, 272, 496, D_CLR['text'])] + Switch(319, 485, True, MUTED_CLR)

    return lSvg + Footer(537.5, MUTED_CLR)

def TabbedPanel( dState: Dict = D_STATE ) -> List[str]:
    """
    The panel below its tab, as placed in the explained image.
    """

    return TabBar('Fixel Zone Selector 3 PS') + [f'<g transform="translate({PANEL_X} {PANEL_Y})">'] + Panel(dState) + ['</g>']

def PanelAlone( dState: Dict = D_STATE ) -> List[str]:
    """
    The panel and its tab at the corner of an image of `PANEL_WIDTH` x (`TAB_HEIGHT` + `PANEL_HEIGHT`).
    """

    return [f'<g transform="translate({-PANEL_X} {TAB_HEIGHT - PANEL_Y})">'] + TabbedPanel(dState) + ['</g>']


# %% Main

def Main() -> None:

    # The panel with its explanations
    WriteSvg(EXPLAIN_FILE_PATH, CANVAS_WIDTH, CANVAS_HEIGHT, TabbedPanel() + Notes(L_NOTE))

    # The panel alone
    WriteSvg(PANEL_FILE_PATH, PANEL_WIDTH, TAB_HEIGHT + PANEL_HEIGHT, PanelAlone())

    lOptions = Options(L_OPTION, DIALOG_WIDTH, DIALOG_LABEL_RIGHT)
    WriteSvg(OPTIONS_FILE_PATH, DIALOG_WIDTH, DIALOG_TITLE_SIZE + DIALOG_HEIGHT, lOptions)


if __name__ == '__main__':
    Main()
