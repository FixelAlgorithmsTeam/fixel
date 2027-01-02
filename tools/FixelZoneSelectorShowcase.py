# %% [markdown]
#
# [![Fixel Algorithms](https://fixelalgorithms.co/images/CCExt.png)](https://fixelalgorithms.gitlab.io)
#
# # Fixel Algorithms - Zone Selector 3 Showcase Images
# Composes the images of the product page from photos, their masks and the panel of version 3.
#
#  - `Image001.png`: a portrait next to its mask.
#  - `Image002.png`: an animated PNG of the masks of the 6 quick shapes and of a user preset.
#  - The photos and the masks are the `Image001*.png` and `Image002*.png` files of `assets/products/zoneselector3`.
#    The folder `assets` is not part of the repository.
#  - A mask has the size of its photo.
#  - The masks are screen captures of version 2. The panel shows the settings which made them.
#  - The panel is drawn by `FixelZoneSelectorUi.py` and turned into pixels by Microsoft Edge.
#
# Usage:
#
# ```
# python tools/FixelZoneSelectorShowcase.py                  #<! Writes the 2 images of the product page
# python tools/FixelZoneSelectorShowcase.py --browser <Path> #<! Uses another Chromium based browser
# ```
#
# > Script by:
# > - Royi Avital RoyiAvital@fixelalgorithms.com
#
# ## Revision History
#
# | Version | Date       | User        |Content / Changes                                                   |
# |---------|------------|-------------|--------------------------------------------------------------------|
# | 1.0.000 | 2027_01_02 | Royi Avital | First version                                                      |

# %% Packages

# General Tools
import numpy as np
import imageio.v3 as iio
from PIL import Image

# Miscellaneous
import argparse
import os
import shutil
import subprocess
import tempfile
from urllib.request import pathname2url

# Typing
from typing import Dict, List, Sequence, Tuple
from numpy.typing import NDArray

# The panel
from FixelZoneSelectorUi import L_SHAPE, L_SOURCE, L_VIEW, PANEL_HEIGHT, PANEL_WIDTH, PRESET_X, PRESET_Y
from FixelZoneSelectorUi import SHAPE_HEIGHT, SHAPE_PITCH, SHAPE_WIDTH, SHAPE_X, SHAPE_Y, TAB_HEIGHT, PanelAlone


# %% Constants

SCRIPT_FOLDER_PATH = os.path.dirname(os.path.abspath(__file__))
ASSET_FOLDER_PATH  = os.path.join(SCRIPT_FOLDER_PATH, '..', 'assets', 'products', 'zoneselector3')
IMAGE_FOLDER_PATH  = os.path.join(SCRIPT_FOLDER_PATH, '..', 'static', 'products', 'zoneselector3', 'images')

# `Image001.png` [Pixel]
PANEL_SCALE  = 0.7
PANEL_MARGIN = 5

# `Image002.png` [Pixel]
CANVAS_SIZE    = (1700, 900)           #<! (Width, height) as the image of Zone Selector 2
PHOTO_BOX      = (15, 94, 1275, 806)   #<! (Left, top, right, bottom)
PANEL_CORNER   = (1295, 146)           #<! (Left, top)
BACKGROUND_CLR = (40, 40, 40)          #<! Around the document in Photoshop

# The highlight of a control (As in the animation of Zone Selector 2)
HIGHLIGHT_CLR    = '#893121'
HIGHLIGHT_MARGIN = 4
PRESET_BOX       = (PRESET_X, PRESET_Y, 313 - PRESET_X, 25) #<! (X, y, width, height) of the selection of the presets

CONTRAST    = -50                #<! `Contrast` 0 of Zone Selector 2 (Which made the masks)
V_LUMA      = [0.25, 0.50, 0.25] #<! Luminosity of `YCgCo`

# The states of the animation: (Picture, zones, duration [ms])
L_SHAPE_NAME = ['Shadows', 'Midtones', 'Highlights', 'ShadowsHighlights', 'ShadowsMidtones', 'MidtonesHighlights']
L_STATE      = [('Photo', (), 2500)]
L_STATE     += [(nameStr, tuZone, 5000) for nameStr, (_, tuZone) in zip(L_SHAPE_NAME, L_SHAPE)]
L_STATE     += [('UserPreset', (0, 1, 5, 9, 10), 2500)]


# %% Auxiliary Functions

def LoadPictures() -> Dict[str, NDArray]:
    """
    The photos and the masks by their file name (Without the extension).
    """

    lName = ['Image001Photo', 'Image001Mask'] + [f'Image002{nameStr}' for nameStr, _, _ in L_STATE]

    return {nameStr: iio.imread(os.path.join(ASSET_FOLDER_PATH, f'{nameStr}.png')) for nameStr in lName}

def PanelState( tuZone: Sequence[int], mPhoto: NDArray, sourceName: str, viewName: str, presetName: str = 'Custom' ) -> Dict:
    """
    The values of the panel for the zones `tuZone` on the image `mPhoto`.
    """

    mSource = mPhoto / 255
    mSource = mSource[..., 1] if sourceName == 'G' else mSource @ V_LUMA
    vCount  = np.histogram(mSource, bins = 256, range = (0, 1))[0]
    # As in the panel: the scale of the histogram ignores the spikes at its ends
    vInner   = np.sort(vCount[2:254][vCount[2:254] > 0])
    valScale = vInner[int(0.98 * (vInner.size - 1))]

    return {
        'preset'   : presetName,
        'zoneGain' : [int(kk in tuZone) for kk in range(11)],
        'source'   : L_SOURCE.index(sourceName),
        'contrast' : CONTRAST,
        'feather'  : 0,
        'view'     : L_VIEW.index(viewName),
        'autoMin'  : float(mSource.min()),
        'autoMax'  : float(mSource.max()),
        'vHist'    : np.minimum(vCount / valScale, 1).tolist(),
    }

def ShapeBox( shapeIdx: int ) -> Tuple[float, float, float, float]:

    return (round(SHAPE_X + shapeIdx * SHAPE_PITCH, 1), SHAPE_Y, SHAPE_WIDTH, SHAPE_HEIGHT)

def Highlight( valX: float, valY: float, valWidth: float, valHeight: float ) -> str:
    """
    A frame around a control. The box is given in the coordinates of the panel (Below its tab).
    """

    return (f'<rect x="{valX - HIGHLIGHT_MARGIN:g}" y="{valY + TAB_HEIGHT - HIGHLIGHT_MARGIN:g}" '
            f'width="{valWidth + 2 * HIGHLIGHT_MARGIN:g}" height="{valHeight + 2 * HIGHLIGHT_MARGIN:g}" '
            f'rx="8" fill="none" stroke="{HIGHLIGHT_CLR}" stroke-width="4"/>')

def RenderPanel( dState: Dict, lBox: List[Tuple], browserPath: str ) -> Image.Image:
    """
    The panel with its tab as pixels, with a frame around each box of `lBox`.
    """

    valWidth, valHeight = PANEL_WIDTH, TAB_HEIGHT + PANEL_HEIGHT
    lSvg  = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{valWidth}" height="{valHeight}">']
    lSvg += PanelAlone(dState) + [Highlight(*tuBox) for tuBox in lBox] + ['</svg>']

    with tempfile.TemporaryDirectory(ignore_cleanup_errors = True) as tempFolderPath:
        svgFilePath = os.path.join(tempFolderPath, 'Panel.svg')
        pngFilePath = os.path.join(tempFolderPath, 'Panel.png')
        with open(svgFilePath, 'w', encoding = 'utf-8') as hFile:
            hFile.write('\n'.join(lSvg))
        # The window is larger than the panel, as the browser may keep some of it for itself
        subprocess.run([browserPath, '--headless', '--disable-gpu', '--hide-scrollbars', '--force-device-scale-factor=1',
                        f'--user-data-dir={os.path.join(tempFolderPath, "Profile")}',
                        f'--window-size={valWidth + 200},{valHeight + 200}',
                        f'--screenshot={pngFilePath}', 'file:' + pathname2url(svgFilePath)],
                       check = True, capture_output = True, timeout = 60)
        oImage = Image.open(pngFilePath).convert('RGB').crop((0, 0, valWidth, valHeight))

    return oImage

def ComposePortrait( dPicture: Dict[str, NDArray], browserPath: str ) -> Image.Image:
    """
    The portrait and its mask with a smaller panel at the bottom left.
    """

    mPhoto = dPicture['Image001Photo']
    dState = PanelState((4, 5, 6, 7, 8, 9, 10), mPhoto, 'G', 'Mask')
    oPanel = RenderPanel(dState, [], browserPath)
    oPanel = oPanel.resize((round(oPanel.width * PANEL_SCALE), round(oPanel.height * PANEL_SCALE)), Image.LANCZOS)
    oImage = Image.fromarray(np.hstack((mPhoto, dPicture['Image001Mask'])))
    oImage.paste(oPanel, (PANEL_MARGIN, oImage.height - oPanel.height - PANEL_MARGIN))

    return oImage

def ComposeFrames( dPicture: Dict[str, NDArray], browserPath: str ) -> List[Image.Image]:
    """
    A frame for each state of `L_STATE`: the picture and the panel. The frames of the quick shapes add up.
    """

    photoSize = (PHOTO_BOX[2] - PHOTO_BOX[0], PHOTO_BOX[3] - PHOTO_BOX[1])
    lFrame    = []
    for ii, (nameStr, tuZone, _) in enumerate(L_STATE):
        isUser = nameStr == 'UserPreset'
        lBox   = [ShapeBox(jj) for jj in range(min(ii, len(L_SHAPE)))]
        lBox  += [PRESET_BOX] if isUser else []
        dState = PanelState(tuZone, dPicture['Image002Photo'], 'Lum', 'Mask' if tuZone else 'Composite', 'User Preset' if isUser else 'Custom')

        oFrame = Image.new('RGB', CANVAS_SIZE, BACKGROUND_CLR)
        oFrame.paste(Image.fromarray(dPicture[f'Image002{nameStr}']).resize(photoSize, Image.LANCZOS), PHOTO_BOX[:2])
        oFrame.paste(RenderPanel(dState, lBox, browserPath), PANEL_CORNER)
        lFrame.append(oFrame)

    return lFrame

def FindBrowser() -> str:
    """
    The path of Microsoft Edge (Empty if not found).
    """

    lPath  = [shutil.which('msedge')]
    lPath += [os.path.join(os.environ.get(varName, ''), 'Microsoft', 'Edge', 'Application', 'msedge.exe')
              for varName in ('ProgramFiles(x86)', 'ProgramFiles')]

    return next((filePath for filePath in lPath if filePath and os.path.isfile(filePath)), '')


# %% Main

def Main() -> None:

    oParser = argparse.ArgumentParser(description = 'Writes the showcase images of the product page of Fixel Zone Selector 3.')
    oParser.add_argument('--browser', default = FindBrowser(), help = 'The path of a Chromium based browser (default: Microsoft Edge).')
    oArgs = oParser.parse_args()

    if not os.path.isfile(oArgs.browser):
        oParser.error('Microsoft Edge was not found: use `--browser`.')

    dPicture = LoadPictures()
    os.makedirs(IMAGE_FOLDER_PATH, exist_ok = True)

    portraitFilePath = os.path.join(IMAGE_FOLDER_PATH, 'Image001.png')
    ComposePortrait(dPicture, oArgs.browser).save(portraitFilePath, optimize = True)
    print(f'Written: {os.path.normpath(portraitFilePath)}')

    animationFilePath = os.path.join(IMAGE_FOLDER_PATH, 'Image002.png')
    lFrame            = ComposeFrames(dPicture, oArgs.browser)
    lDuration         = [durationMs for _, _, durationMs in L_STATE]
    lFrame[0].save(animationFilePath, save_all = True, append_images = lFrame[1:], duration = lDuration, loop = 0, optimize = True)
    print(f'Written: {os.path.normpath(animationFilePath)}')


if __name__ == '__main__':
    Main()
