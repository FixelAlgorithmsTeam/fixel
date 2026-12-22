# %% [markdown]
#
# [![Fixel Algorithms](https://fixelalgorithms.co/images/CCExt.png)](https://fixelalgorithms.gitlab.io)
#
# # Fixel Algorithms - The Logo
# Recreates the logo of Fixel Algorithms (`https://i.imgur.com/04DUiXq.png`, 632 x 230) as an SVG, and optionally a PNG.
#
#  - The mark: a disc with the letters `fa` cut out, in the Mamma Gamma font (Jakob Fischer, `https://www.dafont.com/mamma-gamma.font`).
#    The font is free for non-commercial use and may not be distributed: it is not committed to the repository.
#    Without it, the letters are drawn by strokes of a single width (lines and arcs), fitted to the logo.
#  - The fonts of all the logo scripts are in `assets/fonts`. The output is written into `Artifacts`.
#  - The name: `Fixel Algorithms` in Segoe UI Light (a font of Windows).
#  - The glyphs become paths: showing the SVG needs no font.
#  - The geometry was fitted to the PNG (rendered and compared, pixel by pixel).
#    The original raster is hinted and anti aliased by an unknown renderer: the result matches it closely, not bit exactly.
#  - The square logo (`--square`, as `FA Logo.png`, 250 x 250): the same mark, without the name, framed by a square.
#    The frame was fitted to `FA Logo.png` (its disc is not centered: as in the original).
#
# Usage:
#
# ```
# python FixelLogo.py                              #<! Artifacts/FixelLogo.svg (the logo of the slides), 632 x 230, a transparent background
# python FixelLogo.py --width 1264 --png           #<! Twice the size, an SVG and a PNG
# python FixelLogo.py --png --background "#222222" #<! On the background of the slides
# python FixelLogo.py --square --png               #<! Artifacts/FixelLogoSquare.svg / .png, 250 x 250
# python FixelLogo.py --help
# ```
#
# > Script by:
# > - Royi Avital RoyiAvital@fixelalgorithms.com
#
# ## Revision History
#
# | Version | Date       | User        |Content / Changes                                                   |
# |---------|------------|-------------|--------------------------------------------------------------------|
# | 1.0.003 | 22/12/2026 | Royi Avital | The fonts are loaded from `assets/fonts`                           |
# | 1.0.002 | 07/11/2026 | Royi Avital | The square logo (`--square`), the PNG written by `imageio`         |
# | 1.0.001 | 05/11/2026 | Royi Avital | Command line interface, PNG output, the letters of Mamma Gamma     |
# | 1.0.000 | 05/11/2026 | Royi Avital | First version                                                      |

# %% Packages

# General Tools
import numpy as np

# Image Processing
import imageio.v3 as iio

# Miscellaneous
import argparse
import os

# Typing
from typing import List, Tuple, Union
from numpy.typing import NDArray

# Visualization
from matplotlib.backends.backend_agg import FigureCanvasAgg
from matplotlib.colors import to_rgb
from matplotlib.figure import Figure
from matplotlib.font_manager import FontProperties
from matplotlib.patches import PathPatch
from matplotlib.path import Path
from matplotlib.textpath import TextPath
from matplotlib.transforms import Affine2D


# %% Constants

SCRIPT_FOLDER_PATH    = os.path.dirname(os.path.abspath(__file__))
FONTS_FOLDER_PATH     = os.path.join(SCRIPT_FOLDER_PATH, '..', 'assets', 'fonts')
ARTIFACTS_FOLDER_PATH = os.path.join(SCRIPT_FOLDER_PATH, 'Artifacts') #<! The default folder of the output

NAME_FONT_FILE_NAME = 'segoeuil.ttf'   #<! Segoe UI Light
MARK_FONT_FILE_NAME = 'MAMMAGAMMA.ttf' #<! Mamma Gamma

LOGO_CLR    = '#EF4A4A' #<! The red of the logo
LOGO_WIDTH  = 632       #<! [Pixel]
LOGO_HEIGHT = 230       #<! [Pixel]
SQUARE_SIZE = 250       #<! [Pixel], `FA Logo.png`

# The square logo: the region of the logo it shows (x, y, width, height, pixels of the logo)
T_SQUARE_REGION = (5.036, 41.070, 149.857, 149.857)

# The disc of the mark (pixels)
D_DISC = {'x': 79.507, 'y': 117.505, 'r': 60.513}

# The letters of the mark in Mamma Gamma: the font size and the origin of each glyph (the `a` was moved down, to the bottom of the `f`)
MARK_FONT_SIZE = 109.153
D_MARK_GLYPH   = {'f': (52.448, 129.291), 'a': (70.013, 163.504)}

# The letters of the mark as strokes (no font)
D_MARK_STROKES = {
    'strokeW' : 4.496,
    'fStemX'  : 54.842,  'fStemY' : 150.828, #<! The bottom of the stem of `f`
    'fHookY'  : 96.143,  'fHookR' : 17.226,  'fHookAng' : 45.266, #<! The hook: an arc from the top of the stem to the angle [Deg]
    'fBarY'   : 113.720, 'fBarX0' : 55.066,  'fBarX1'   : 71.800,
    'aRingX'  : 89.679,  'aRingY' : 130.530, 'aRingR'   : 17.407,
    'aStemX'  : 107.018, 'aStemY0': 110.864, 'aStemY1'  : 149.661,
}

# The name (pixels): the font size, the baseline and the left of each glyph (fitted, the spaces skipped)
NAME_STR      = 'Fixel Algorithms'
NAME_SIZE     = 68.748
NAME_BASELINE = 150.488
L_NAME_X      = [155.696, 187.206, 202.549, 231.700, 266.807, 296.612, 339.198, 354.036,
                 392.533, 431.132, 452.824, 467.653, 489.940, 528.614, 586.391]


# %% Auxiliary Functions

def NumStr( valNum: float, numDigits: int = 3 ) -> str:

    return f'{valNum:.{numDigits}f}'.rstrip('0').rstrip('.')

def FindFont( fontFileName: str ) -> Union[str, None]:
    """
    The path of a font file in the fonts folder of the project (`None` if missing).
    """

    filePath = os.path.join(FONTS_FOLDER_PATH, fontFileName)

    return filePath if os.path.isfile(filePath) else None

def PathToSvgD( oPath: Path ) -> str:
    """
    Converts a Matplotlib path into the `d` attribute of an SVG path.
    """

    dCmd = {Path.MOVETO: 'M', Path.LINETO: 'L', Path.CURVE3: 'Q', Path.CURVE4: 'C'}
    lD   = []
    for vVert, segCode in oPath.iter_segments(simplify = False, curves = True):
        lD.append('Z' if segCode == Path.CLOSEPOLY else dCmd[segCode] + ' '.join(NumStr(valCoord) for valCoord in vVert))

    return ''.join(lD)

def GlyphsPath( fontFilePath: str, lChars: List[str], fontSize: float, lOrigins: List[Tuple[float, float]] ) -> Path:
    """
    The glyphs as a single path, each from its origin (pixels, the y axis down).
    """

    oProp  = FontProperties(fname = fontFilePath)
    lPaths = [TextPath((0, 0), ch, size = 1, prop = oProp).transformed(Affine2D().scale(fontSize, -fontSize).translate(*tuOrigin))
              for ch, tuOrigin in zip(lChars, lOrigins)]

    return Path.make_compound_path(*lPaths)

def NamePath( fontFilePath: str ) -> Path:

    lChars = [ch for ch in NAME_STR if ch != ' ']

    return GlyphsPath(fontFilePath, lChars, NAME_SIZE, [(valX, NAME_BASELINE) for valX in L_NAME_X])

def MarkGlyphsPath( fontFilePath: str ) -> Path:

    return GlyphsPath(fontFilePath, list(D_MARK_GLYPH.keys()), MARK_FONT_SIZE, list(D_MARK_GLYPH.values()))

def MarkStrokePaths( dS: dict = D_MARK_STROKES ) -> List[Path]:
    """
    The letters of the mark as strokes: the stem and the hook of `f`, its bar, the ring and the stem of `a`.
    """

    hookX = dS['fStemX'] + dS['fHookR'] #<! The center of the hook

    return [
        Path([(dS['fStemX'], dS['fStemY']), (dS['fStemX'], dS['fHookY'])]),
        Path.arc(dS['fHookAng'], 180.0).transformed(Affine2D().scale(dS['fHookR'], -dS['fHookR']).translate(hookX, dS['fHookY'])),
        Path([(dS['fBarX0'], dS['fBarY']), (dS['fBarX1'], dS['fBarY'])]),
        Path.circle((dS['aRingX'], dS['aRingY']), dS['aRingR']),
        Path([(dS['aStemX'], dS['aStemY0']), (dS['aStemX'], dS['aStemY1'])]),
    ]

def ViewBox( outWidth: int, outHeight: int, isSquare: bool = False ) -> Tuple[float, float, float, float]:
    """
    The region of the logo (pixels of the logo) shown in the output: the logo (or the square of the mark) centered, scaled to fit.
    """

    regX, regY, regW, regH = T_SQUARE_REGION if isSquare else (0, 0, LOGO_WIDTH, LOGO_HEIGHT)
    scaleVal = min(outWidth / regW, outHeight / regH)
    boxW     = outWidth / scaleVal
    boxH     = outHeight / scaleVal

    return regX + (regW - boxW) / 2, regY + (regH - boxH) / 2, boxW, boxH

def LogoSvg( outWidth: int, outHeight: int, logoClr: str, bgClr: Union[str, None], nameFontPath: Union[str, None], markFontPath: Union[str, None], isSquare: bool = False ) -> str:
    """
    The logo as an SVG: the mark (a disc, the letters cut out by a mask) and the name (not in the square logo).
    """

    x0, y0, boxW, boxH = ViewBox(outWidth, outHeight, isSquare)
    if markFontPath is None:
        dS     = D_MARK_STROKES
        lStrks = ''.join(f'<path d="{PathToSvgD(oP)}"/>' for oP in MarkStrokePaths())
        cutStr = f'<g fill="none" stroke="#000000" stroke-width="{dS["strokeW"]}" stroke-linecap="butt">{lStrks}</g>'
    else:
        cutStr = f'<path d="{PathToSvgD(MarkGlyphsPath(markFontPath))}" fill="#000000"/>'
    discStr = f'cx="{D_DISC["x"]}" cy="{D_DISC["y"]}" r="{D_DISC["r"]}"'

    lSvg = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{outWidth}" height="{outHeight}" viewBox="{NumStr(x0)} {NumStr(y0)} {NumStr(boxW)} {NumStr(boxH)}">',
        '<title>Fixel Algorithms</title>',
        f'<rect x="{NumStr(x0)}" y="{NumStr(y0)}" width="{NumStr(boxW)}" height="{NumStr(boxH)}" fill="{bgClr}"/>' if bgClr else '',
        f'<defs><mask id="fixel-logo-fa" maskUnits="userSpaceOnUse" x="0" y="0" width="{LOGO_WIDTH}" height="{LOGO_HEIGHT}">'
        f'<circle {discStr} fill="#FFFFFF"/>{cutStr}</mask></defs>',
        f'<circle {discStr} fill="{logoClr}" mask="url(#fixel-logo-fa)"/>',
        '' if isSquare else f'<path d="{PathToSvgD(NamePath(nameFontPath))}" fill="{logoClr}"/>',
        '</svg>',
    ]

    return '\n'.join(lineStr for lineStr in lSvg if lineStr)

def LogoPng( outWidth: int, outHeight: int, logoClr: str, bgClr: Union[str, None], nameFontPath: Union[str, None], markFontPath: Union[str, None], isSquare: bool = False ) -> NDArray:
    """
    The logo as an RGBA image (`uint8`): the coverage of the shapes is rendered by Matplotlib, then colored.
    """

    x0, y0, boxW, boxH = ViewBox(outWidth, outHeight, isSquare)
    pxPerUnit = outWidth / boxW

    # The coverage: white shapes, the letters of the mark cut out in black
    oFig = Figure(figsize = (outWidth / 100, outHeight / 100), dpi = 100, facecolor = 'k')
    FigureCanvasAgg(oFig)
    hA = oFig.add_axes((0, 0, 1, 1))
    hA.set_xlim(x0, x0 + boxW)
    hA.set_ylim(y0 + boxH, y0)
    hA.axis('off')

    hA.add_patch(PathPatch(Path.circle((D_DISC['x'], D_DISC['y']), D_DISC['r']), facecolor = 'w', edgecolor = 'none'))
    if markFontPath is None:
        lineW = D_MARK_STROKES['strokeW'] * pxPerUnit * 72 / 100 #<! [Points]
        for oP in MarkStrokePaths():
            hA.add_patch(PathPatch(oP, facecolor = 'none', edgecolor = 'k', linewidth = lineW, capstyle = 'butt'))
    else:
        hA.add_patch(PathPatch(MarkGlyphsPath(markFontPath), facecolor = 'k', edgecolor = 'none'))
    if not isSquare:
        hA.add_patch(PathPatch(NamePath(nameFontPath), facecolor = 'w', edgecolor = 'none'))

    oFig.canvas.draw()
    mAlpha = np.asarray(oFig.canvas.buffer_rgba())[:, :, :1] / 255.0

    vClr = np.array(to_rgb(logoClr))
    if bgClr:
        mRgb   = (1.0 - mAlpha) * np.array(to_rgb(bgClr)) + mAlpha * vClr
        mAlpha = np.ones_like(mAlpha)
    else:
        mRgb = np.broadcast_to(vClr, mAlpha.shape[:2] + (3, ))

    return np.round(255 * np.concatenate([mRgb, mAlpha], axis = 2)).astype(np.uint8)


# %% Main

def Main() -> None:

    oParser = argparse.ArgumentParser(description = 'Recreates the logo of Fixel Algorithms as an SVG, and optionally a PNG.')
    oParser.add_argument('--output', default = None,
                         help = 'The SVG file, the PNG: the same name, `.png` (default: `Artifacts/FixelLogo.svg`, `Artifacts/FixelLogoSquare.svg` for `--square`).')
    oParser.add_argument('--square', action = 'store_true', help = f'The square logo: the mark only, as `FA Logo.png` ({SQUARE_SIZE} x {SQUARE_SIZE}).')
    oParser.add_argument('--width', type = int, default = None, help = f'The width [Pixel] (default: {LOGO_WIDTH}, {SQUARE_SIZE} for `--square`, or by the height).')
    oParser.add_argument('--height', type = int, default = None, help = f'The height [Pixel] (default: {LOGO_HEIGHT}, {SQUARE_SIZE} for `--square`, or by the width).')
    oParser.add_argument('--png', action = 'store_true', help = 'Also writes a PNG.')
    oParser.add_argument('--background', default = None, help = 'A background color, e.g. "#222222" (default: transparent).')
    oParser.add_argument('--color', default = LOGO_CLR, help = f'The color of the logo (default: {LOGO_CLR}).')
    oParser.add_argument('--name-font', default = FindFont(NAME_FONT_FILE_NAME), help = f'The font of the name (default: `{NAME_FONT_FILE_NAME}`).')
    oParser.add_argument('--mark-font', default = FindFont(MARK_FONT_FILE_NAME),
                         help = f'The font of `fa` (default: `{MARK_FONT_FILE_NAME}` in `assets/fonts`, else strokes).')
    oArgs = oParser.parse_args()

    if oArgs.name_font is None and not oArgs.square:
        oParser.error(f'The font of the name, `{NAME_FONT_FILE_NAME}` (Segoe UI Light), was not found: set `--name-font`.')

    outPath = oArgs.output or os.path.join(ARTIFACTS_FOLDER_PATH, 'FixelLogoSquare.svg' if oArgs.square else 'FixelLogo.svg')

    # The size: the aspect ratio of the logo when a single dimension is set
    refWidth, refHeight = (SQUARE_SIZE, SQUARE_SIZE) if oArgs.square else (LOGO_WIDTH, LOGO_HEIGHT)
    outWidth  = oArgs.width or (round(oArgs.height * refWidth / refHeight) if oArgs.height else refWidth)
    outHeight = oArgs.height or round(outWidth * refHeight / refWidth)

    lArgs = [outWidth, outHeight, oArgs.color, oArgs.background, oArgs.name_font, oArgs.mark_font, oArgs.square]
    os.makedirs(os.path.dirname(os.path.abspath(outPath)), exist_ok = True)
    with open(outPath, 'w', encoding = 'utf-8') as hFile:
        hFile.write(LogoSvg(*lArgs))
    print(f'Saved: {outPath} ({outWidth} x {outHeight})')

    if oArgs.png:
        pngPath = os.path.splitext(outPath)[0] + '.png'
        iio.imwrite(pngPath, LogoPng(*lArgs))
        print(f'Saved: {pngPath}')

    print(f'The letters of the mark: {"Mamma Gamma (" + oArgs.mark_font + ")" if oArgs.mark_font else "strokes (Mamma Gamma was not found)"}')


if __name__ == '__main__':
    Main()
