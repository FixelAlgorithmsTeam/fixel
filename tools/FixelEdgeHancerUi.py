# %% [markdown]
#
# [![Fixel Algorithms](https://fixelalgorithms.co/images/CCExt.png)](https://fixelalgorithms.gitlab.io)
#
# # Fixel Algorithms - EdgeHancer 4 User Interface Image
# Draws the panel of Fixel EdgeHancer 4 (With and without explanations) and its Options window as SVG's.
#
#  - The sizes and colors of the panel are the ones of its style sheet (Dark theme, red accent).
#  - The explanations follow the image of EdgeHancer 3.
#  - The drawing functions are the ones of `FixelDetailizerUi.py`.
#
# Usage:
#
# ```
# python tools/FixelEdgeHancerUi.py  #<! Writes the images of the product page and the user guide
# ```
#
# > Script by:
# > - Royi Avital RoyiAvital@fixelalgorithms.com
#
# ## Revision History
#
# | Version | Date       | User        |Content / Changes                                                   |
# |---------|------------|-------------|--------------------------------------------------------------------|
# | 1.0.000 | 2026_12_28 | Royi Avital | First version                                                      |

# %% Packages

# Miscellaneous
import os

# Typing
from typing import List

# Shared drawing functions (The Options window is the same in all products)
from FixelDetailizerUi import D_CLR, DIALOG_HEIGHT, DIALOG_TITLE_SIZE, DIALOG_WIDTH
from FixelDetailizerUi import CenteredText, Footer, Header, Notes, Options, Presets, Rect, SliderRow, Switch, TabBar, Text, WriteSvg


# %% Constants

SCRIPT_FOLDER_PATH = os.path.dirname(os.path.abspath(__file__))
STATIC_FOLDER_PATH = os.path.join(SCRIPT_FOLDER_PATH, '..', 'static')
EXPLAIN_FILE_PATH  = os.path.join(STATIC_FOLDER_PATH, 'products', 'edgehancer4', 'images', 'UserInterface.svg')
PANEL_FILE_PATH    = os.path.join(STATIC_FOLDER_PATH, 'news', 'images', 'FixelEdgeHancer4UserInterface001.svg')
OPTIONS_FILE_PATH  = os.path.join(STATIC_FOLDER_PATH, 'news', 'images', 'FixelEdgeHancer4UserInterface002.svg')

# The image [Pixel]
CANVAS_WIDTH  = 860
CANVAS_HEIGHT = 532
PANEL_X       = 230 #<! Left of the panel (As in `FixelDetailizerUi.py`)
PANEL_Y       = 36  #<! Top of the panel (Below the tab bar)
PANEL_WIDTH   = 390 #<! As in the manifest of the plug in
PANEL_HEIGHT  = 430
TAB_HEIGHT    = 28

MUTED_CLR = '#b0b0b0' #<! The muted text of this panel is lighter than the one of Detailizer

# The wordmark: (Text, font, color)
L_WORD = [('Edge', 'textBold', D_CLR['logo']), ('Hancer', 'textBold', D_CLR['logoMuted']), ('4', 'textBold', D_CLR['logo'])]

# The values shown in the panel
PRESET_NAME   = 'Custom'
EDGE_RADIUS   = 12
THRESHOLD     = 5
INTENSITY     = 75

# The explanations: see `L_NOTE` of `FixelDetailizerUi.py`
L_NOTE = [
    {
        'clr'   : ('#0e8088', '#b0e3e6'), 'rect' : (12, 66, 366, 31), 'side' : 'right', 'lineY' : 81, 'textY' : 62,
        'title' : ['Presets'],
        'body'  : ['Pick a built in preset or', 'save your own settings'],
    },
    {
        'clr'   : ('#9673a6', '#e1d5e7'), 'rect' : (23, 143, 344, 28), 'side' : 'left', 'lineY' : 157, 'textY' : 125,
        'title' : ['Edge Radius'],
        'body'  : ['Sets the size of the edges', 'to be enhanced. `0` keeps', 'the image as is'],
    },
    {
        'clr'   : ('#6c8ebf', '#dae8fc'), 'rect' : (23, 177, 344, 28), 'side' : 'right', 'lineY' : 191, 'textY' : 160,
        'title' : ['Threshold Level'],
        'body'  : ['Limits the amplification of', 'faint or dark edges, hence', 'controls the noise'],
    },
    {
        'clr'   : ('#82b366', '#d5e8d4'), 'rect' : (12, 221, 366, 51), 'side' : 'left', 'lineY' : 247, 'textY' : 243,
        'title' : ['Intensity Level'],
        'body'  : ['Overall intensity of the filter'],
    },
    {
        'clr'   : ('#d6b656', '#fff2cc'), 'rect' : (12, 278, 366, 28), 'side' : 'left', 'lineY' : 292, 'textY' : 335,
        'title' : ['Edge Preserving'],
        'body'  : ['ON: use the *Edge Preserving*', 'engine to reduce *Halos*.', 'OFF: the classic crisp mode'],
    },
    {
        'clr'   : ('#d79b00', '#ffe6cc'), 'rect' : (12, 309, 366, 28), 'side' : 'right', 'lineY' : 323, 'textY' : 285,
        'title' : ['Luminosity Mode'],
        'body'  : ['ON: apply on the luminosity', 'only, so colors do not shift.', 'OFF: apply on each channel'],
    },
    {
        'clr'   : ('#666666', '#f5f5f5'), 'rect' : (12, 343, 366, 32), 'side' : 'right', 'lineY' : 359, 'textY' : 402,
        'title' : ['Apply, Cancel & Preview'],
        'body'  : ['Apply the current settings,', 'Cancel to restore the document', '(`Alt` + Click resets sliders)', 'and Preview the effect'],
    },
    {
        'clr'   : ('#b85450', '#f8cecc'), 'rect' : (12, 383, 144, 36), 'side' : 'left', 'lineY' : 401, 'textY' : 444,
        'title' : ['Home Page, Options,', 'User Guide & About'],
        'body'  : ['Shortcuts to the website, the', 'options, this guide and About'],
    },
]


# %% Auxiliary Functions

def Card( valY: float, valHeight: float, titleStr: str = '' ) -> List[str]:

    lSvg = [Rect(15, valY, 360, valHeight, D_CLR['card'], '', 5), Rect(19, valY, 352, 1, D_CLR['cardBorder'])]
    if titleStr:
        lSvg.append(CenteredText(titleStr, 'uiSemi', 11, 195, valY + 20.5, D_CLR['text'], 5))

    return lSvg

def Row( labelStr: str, valValue: int, valMax: int, valY: float ) -> List[str]:
    """
    A slider row with the track and box of this panel.
    """

    return SliderRow(labelStr, valValue, valMax, valY, 0, 133, 180, 323, 40, False, MUTED_CLR)

def ModeRow( labelStr: str, valY: float, isOn: bool ) -> List[str]:
    """
    A row of the mode stack: the label on the left and its switch on the right. `valY` is its top.
    """

    return [Text(labelStr, 'ui', 11.5, 17, valY + 11, D_CLR['text'])] + Switch(317, valY, isOn, MUTED_CLR)

def Panel() -> List[str]:
    """
    The panel, in its own coordinates.
    """

    lSvg  = [Rect(0, 0, PANEL_WIDTH, PANEL_HEIGHT, D_CLR['panel'])] + Header(L_WORD)
    lSvg += Presets(PRESET_NAME)

    # Edge enhancement card
    lSvg += Card(105, 109, 'EDGE ENHANCEMENT')
    lSvg += Row('Edge Radius', EDGE_RADIUS, 50, 145)
    lSvg += Row('Threshold Level', THRESHOLD, 20, 179)

    # Intensity card
    lSvg += Card(224, 45)
    lSvg += Row('Intensity Level', INTENSITY, 100, 235)

    # Mode stack
    lSvg += ModeRow('Edge Preserving Mode', 281, False)
    lSvg += ModeRow('Luminosity Mode', 312, True)

    # Action row
    lSvg += [Rect(15, 346, 140, 26, D_CLR['cta'], D_CLR['ctaBorder'], 4), CenteredText('Apply', 'uiSemi', 12, 85, 359, D_CLR['white'])]
    lSvg += [Rect(178.5, 346, 70, 26, D_CLR['button'], D_CLR['buttonBorder'], 4), CenteredText('Cancel', 'uiSemi', 12, 213.5, 359, D_CLR['text'])]
    lSvg += [Text('Preview', 'ui', 11.5, 272, 359, D_CLR['text'])] + Switch(319, 348, True, MUTED_CLR)

    return lSvg + Footer(386.5, MUTED_CLR)


# %% Main

def Main() -> None:

    lPanel = TabBar('Fixel EdgeHancer 4 PS') + [f'<g transform="translate({PANEL_X} {PANEL_Y})">'] + Panel() + ['</g>']

    # The panel with its explanations
    WriteSvg(EXPLAIN_FILE_PATH, CANVAS_WIDTH, CANVAS_HEIGHT, lPanel + Notes(L_NOTE))

    # The panel alone: moved to the corner of the image
    lBody = [f'<g transform="translate({-PANEL_X} {TAB_HEIGHT - PANEL_Y})">'] + lPanel + ['</g>']
    WriteSvg(PANEL_FILE_PATH, PANEL_WIDTH, TAB_HEIGHT + PANEL_HEIGHT, lBody)

    WriteSvg(OPTIONS_FILE_PATH, DIALOG_WIDTH, DIALOG_TITLE_SIZE + DIALOG_HEIGHT, Options())


if __name__ == '__main__':
    Main()
