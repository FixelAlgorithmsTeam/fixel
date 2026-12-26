# %% [markdown]
#
# [![Fixel Algorithms](https://fixelalgorithms.co/images/CCExt.png)](https://fixelalgorithms.gitlab.io)
#
# # Fixel Algorithms - Contrastica 4 User Interface Image
# Draws the panel of Fixel Contrastica 4 (With and without explanations) and its Options window as SVG's.
#
#  - The sizes and colors of the panel are the ones of its style sheet (Dark theme, red accent).
#  - The explanations follow the image of Contrastica 3.
#  - The drawing functions are the ones of `FixelDetailizerUi.py`.
#
# Usage:
#
# ```
# python tools/FixelContrasticaUi.py  #<! Writes the images of the product page and the user guide
# ```
#
# > Script by:
# > - Royi Avital RoyiAvital@fixelalgorithms.com
#
# ## Revision History
#
# | Version | Date       | User        |Content / Changes                                                   |
# |---------|------------|-------------|--------------------------------------------------------------------|
# | 1.0.000 | 2026_12_26 | Royi Avital | First version                                                      |

# %% Packages

# Miscellaneous
import os

# Typing
from typing import List

# Shared drawing functions (The Options window is the same in both products)
from FixelDetailizerUi import D_CLR, DIALOG_HEIGHT, DIALOG_TITLE_SIZE, DIALOG_WIDTH
from FixelDetailizerUi import CenteredText, Chevron, Footer, Header, Notes, Options, Presets, Rect, SliderRow, Switch, TabBar, Text, TextWidth, WriteSvg


# %% Constants

SCRIPT_FOLDER_PATH = os.path.dirname(os.path.abspath(__file__))
STATIC_FOLDER_PATH = os.path.join(SCRIPT_FOLDER_PATH, '..', 'static')
EXPLAIN_FILE_PATH  = os.path.join(STATIC_FOLDER_PATH, 'products', 'contrastica4', 'images', 'UserInterface.svg')
PANEL_FILE_PATH    = os.path.join(STATIC_FOLDER_PATH, 'news', 'images', 'FixelContrastica4UserInterface001.svg')
OPTIONS_FILE_PATH  = os.path.join(STATIC_FOLDER_PATH, 'news', 'images', 'FixelContrastica4UserInterface002.svg')

# The image [Pixel]
CANVAS_WIDTH  = 860
CANVAS_HEIGHT = 620
PANEL_X       = 230 #<! Left of the panel (As in `FixelDetailizerUi.py`)
PANEL_Y       = 36  #<! Top of the panel (Below the tab bar)
PANEL_WIDTH   = 390 #<! As in the manifest of the plug in
PANEL_HEIGHT  = 564
TAB_HEIGHT    = 28

MUTED_CLR = '#b0b0b0' #<! The muted text of this panel is lighter than the one of Detailizer

# The wordmark: (Text, font, color)
L_WORD = [('Contrast', 'textBold', D_CLR['logo']), ('ica', 'textBold', D_CLR['logoMuted']), ('4', 'textBold', D_CLR['logo'])]

# The values shown in the panel (The preset `Classic Pop`)
PRESET_NAME     = 'Classic Pop'
RESOLUTION_NAME = 'Standard Definition (480p)'

# The explanations: see `L_NOTE` of `FixelDetailizerUi.py`
L_NOTE = [
    {
        'clr'   : ('#0e8088', '#b0e3e6'), 'rect' : (12, 66, 366, 31), 'side' : 'right', 'lineY' : 81, 'textY' : 124,
        'title' : ['Presets'],
        'body'  : ['Pick a built in preset or', 'save your own settings'],
    },
    {
        'clr'   : ('#9673a6', '#e1d5e7'), 'rect' : (23, 141, 344, 29), 'side' : 'left', 'lineY' : 150, 'textY' : 120,
        'title' : ['Resolution'],
        'body'  : ['Sets the radius of the local', 'contrast to match the image', 'resolution'],
    },
    {
        'clr'   : ('#6c8ebf', '#dae8fc'), 'rect' : (23, 176, 344, 28), 'side' : 'right', 'lineY' : 190, 'textY' : 232,
        'title' : ['Local Contrast Level'],
        'body'  : ['Sets the strength of the', 'local contrast enhancement'],
    },
    {
        'clr'   : ('#b85450', '#f8cecc'), 'rect' : (23, 210, 344, 28), 'side' : 'left', 'lineY' : 230, 'textY' : 193,
        'title' : ['Local Contrast', 'Regularization'],
        'body'  : ['Controls the *Edge Preserving*', 'engine to prevent *Halos*'],
    },
    {
        'clr'   : ('#666666', '#f5f5f5'), 'rect' : (23, 295, 344, 28), 'side' : 'right', 'lineY' : 309, 'textY' : 290,
        'title' : ['Global Contrast Level'],
        'body'  : ['Sets the steepness of the', 'tonal *S Curve*'],
    },
    {
        'clr'   : ('#d6b656', '#fff2cc'), 'rect' : (23, 329, 344, 46), 'side' : 'left', 'lineY' : 366, 'textY' : 315,
        'title' : ['Global Contrast', 'Balance'],
        'body'  : ['Shifts the global contrast', 'towards the shadows or', 'the highlights'],
    },
    {
        'clr'   : ('#82b366', '#d5e8d4'), 'rect' : (12, 391, 366, 51), 'side' : 'right', 'lineY' : 412, 'textY' : 395,
        'title' : ['Intensity Level'],
        'body'  : ['Adjust the overall intensity of', 'the filter'],
    },
    {
        'clr'   : ('#9673a6', '#e1d5e7'), 'rect' : (12, 449, 168, 28), 'side' : 'left', 'lineY' : 463, 'textY' : 440,
        'title' : ['High Quality Mode'],
        'body'  : ['Smoother local contrast', 'using a *Gaussian* kernel'],
    },
    {
        'clr'   : ('#d79b00', '#ffe6cc'), 'rect' : (214, 449, 164, 28), 'side' : 'right', 'lineY' : 470, 'textY' : 453,
        'title' : ['Luminosity Mode'],
        'body'  : ['ON: apply on the luminosity', 'only, so colors do not shift'],
    },
    {
        'clr'   : ('#666666', '#f5f5f5'), 'rect' : (12, 481, 366, 32), 'side' : 'right', 'lineY' : 497, 'textY' : 538,
        'title' : ['Apply, Cancel & Preview'],
        'body'  : ['Apply the current settings,', 'Cancel to restore the document', '(`Alt` + Click resets sliders)', 'and Preview the effect'],
    },
    {
        'clr'   : ('#b85450', '#f8cecc'), 'rect' : (12, 521, 144, 36), 'side' : 'left', 'lineY' : 539, 'textY' : 505,
        'title' : ['Home Page, Options,', 'User Guide & About'],
        'body'  : ['Shortcuts to the website, the', 'options, this guide and About'],
    },
]


# %% Auxiliary Functions

def Card( valY: float, valHeight: float, titleStr: str = '' ) -> List[str]:

    lSvg = [Rect(15, valY, 360, valHeight, D_CLR['card'], '', 5), Rect(19, valY, 352, 1, D_CLR['cardBorder'])]
    if titleStr:
        lSvg.append(CenteredText(titleStr, 'uiSemi', 11, 195, valY + 19.5, D_CLR['text'], 5))

    return lSvg

def Row( labelStr: str, valValue: int, valMax: int, valY: float, valMin: int = 0, isCentered: bool = False ) -> List[str]:
    """
    A slider row with the track and box of this panel.
    """

    return SliderRow(labelStr, valValue, valMax, valY, valMin, 125, 188, 323, 40, isCentered, MUTED_CLR)

def Toggle( labelStr: str, valRight: float, valY: float, isOn: bool ) -> List[str]:
    """
    A label and its switch. `valRight` is the right of the switch.
    """

    valX = valRight - 56
    lSvg = [Text(labelStr, 'ui', 11.5, valX - 8 - TextWidth(labelStr, 'ui', 11.5), valY + 11, D_CLR['text'])]

    return lSvg + Switch(valX, valY, isOn, MUTED_CLR)

def Panel() -> List[str]:
    """
    The panel, in its own coordinates.
    """

    lSvg  = [Rect(0, 0, PANEL_WIDTH, PANEL_HEIGHT, D_CLR['panel'])] + Header(L_WORD)
    lSvg += Presets(PRESET_NAME)

    # Local contrast card
    lSvg += Card(105, 142, 'LOCAL CONTRAST')
    lSvg += [Text('Resolution', 'ui', 11.5, 27, 155.5, D_CLR['text']), Rect(125, 143, 238, 25, D_CLR['button'], D_CLR['buttonBorder'], 4)]
    lSvg += [Text(RESOLUTION_NAME, 'ui', 11.5, 133, 155.5, D_CLR['text']), Chevron(345, 152)]
    lSvg += Row('Level', 75, 500, 178)
    lSvg += Row('Regularization', 10, 255, 212)

    # Global contrast card
    lSvg += Card(257, 127, 'GLOBAL CONTRAST')
    lSvg += Row('Level', 20, 100, 297)
    lSvg += Row('Balance', 0, 50, 331, -50, True)
    lSvg.append(Text('SHADOWS', 'uiSemi', 9.5, 125, 365.5, MUTED_CLR, 0.4))
    lSvg.append(Text('MIDTONES', 'uiSemi', 9.5, 189, 365.5, MUTED_CLR, 0.4))
    lSvg.append(Text('HIGHLIGHTS', 'uiSemi', 9.5, 313 - TextWidth('HIGHLIGHTS', 'uiSemi', 9.5, 0.4), 365.5, MUTED_CLR, 0.4))

    # Intensity card
    lSvg += Card(394, 45)
    lSvg += Row('Intensity Level', 75, 100, 405)

    # Mode row
    lSvg.append(Text('High Quality Mode', 'ui', 11.5, 15, 463, D_CLR['text']))
    lSvg += Switch(119.5, 452, False, MUTED_CLR)
    lSvg += Toggle('Luminosity Mode', 375, 452, True)

    # Action row
    lSvg += [Rect(15, 484, 140, 26, D_CLR['cta'], D_CLR['ctaBorder'], 4), CenteredText('Apply', 'uiSemi', 12, 85, 497, D_CLR['white'])]
    lSvg += [Rect(178.5, 484, 70, 26, D_CLR['button'], D_CLR['buttonBorder'], 4), CenteredText('Cancel', 'uiSemi', 12, 213.5, 497, D_CLR['text'])]
    lSvg += Toggle('Preview', 375, 486, True)

    return lSvg + Footer(524.5, MUTED_CLR)


# %% Main

def Main() -> None:

    lPanel = TabBar('Fixel Contrastica 4 PS') + [f'<g transform="translate({PANEL_X} {PANEL_Y})">'] + Panel() + ['</g>']

    # The panel with its explanations
    WriteSvg(EXPLAIN_FILE_PATH, CANVAS_WIDTH, CANVAS_HEIGHT, lPanel + Notes(L_NOTE))

    # The panel alone: moved to the corner of the image
    lBody = [f'<g transform="translate({-PANEL_X} {TAB_HEIGHT - PANEL_Y})">'] + lPanel + ['</g>']
    WriteSvg(PANEL_FILE_PATH, PANEL_WIDTH, TAB_HEIGHT + PANEL_HEIGHT, lBody)

    WriteSvg(OPTIONS_FILE_PATH, DIALOG_WIDTH, DIALOG_TITLE_SIZE + DIALOG_HEIGHT, Options())


if __name__ == '__main__':
    Main()
