# %% [markdown]
#
# [![Fixel Algorithms](https://fixelalgorithms.co/images/CCExt.png)](https://fixelalgorithms.gitlab.io)
#
# # Fixel Algorithms - The Sketch Logo
# Recreates `Fixel Algorithms - Email Logo 002.png` (300 x 300, a transparent background) as an SVG, and optionally a PNG.
#
#  - The mark: a disc with a thin white rim and the letters `fa` in white.
#    The font: Futura Medium (Monotype, commercial: `assets/fonts/Futura-Medium.ttf`), with a thin outline (the original is slightly heavier).
#  - The banner: a brush stroke, drawn as horizontal bristles inside the outline of the original stroke.
#    The ragged ends, the dry gaps and the soft edges are random (`--seed`): similar to the original, not identical.
#  - The tagline: `fixel your pixels` in white.
#    The font: Dancing Script (Google Fonts, SIL Open Font License: `assets/fonts/DancingScript.ttf`).
#  - Alternatives, the fonts of the text logos (`--fa mammagamma`, `--tagline mistral`): Mamma Gamma (with a thick outline) and Mistral.
#    Fitted by size and position only: their shapes differ from the original.
#  - The geometry was fitted to the PNG (rendered and compared, pixel by pixel).
#  - The glyphs become paths: showing the SVG needs no font.
#
# Usage:
#
# ```
# python FixelLogoSketch.py                         #<! Artifacts/FixelLogoSketch.svg, 300 x 300, a transparent background
# python FixelLogoSketch.py --png --seed 7          #<! Another brush stroke, an SVG and a PNG
# python FixelLogoSketch.py --png --fa mammagamma --tagline mistral #<! Artifacts/FixelLogoSketchMammaGammaMistral.svg / .png
# python FixelLogoSketch.py --png --background "#222222" --width 600
# python FixelLogoSketch.py --help
# ```
#
# > Script by:
# > - Royi Avital RoyiAvital@fixelalgorithms.com
#
# ## Revision History
#
# | Version | Date       | User        |Content / Changes                                                   |
# |---------|------------|-------------|--------------------------------------------------------------------|
# | 1.0.001 | 22/12/2026 | Royi Avital | The fonts are loaded from `assets/fonts`                           |
# | 1.0.000 | 07/11/2026 | Royi Avital | First version                                                      |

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
from matplotlib.colors import to_rgb
from matplotlib.font_manager import FontProperties
from matplotlib.path import Path
from matplotlib.textpath import TextPath
from matplotlib.transforms import Affine2D

# Fixel Logo
from FixelLogo import ARTIFACTS_FOLDER_PATH, MARK_FONT_FILE_NAME, FindFont, NumStr, PathToSvgD
from FixelLogoText import Coverage, ViewBox


# %% Constants

CANVAS_SIZE = 300 #<! [Pixel]

TAGLINE_STR = 'fixel your pixels'

# The fonts of `fa` (pixels, fitted to the PNG): the font size and the origin (the left of the baseline) per letter, the width of the outline
D_FA_FONT = {
    'futura'    : {'name': 'Futura',     'file': 'Futura-Medium.ttf', 'f': (133.403, 88.235, 155.830),  'a': (133.403, 138.250, 153.678), 'strokeW': 1.234},
    'mammagamma': {'name': 'MammaGamma', 'file': MARK_FONT_FILE_NAME, 'f': (169.350, 100.587, 122.197), 'a': (169.350, 142.772, 173.648), 'strokeW': 5.555},
}

# The fonts of the tagline (pixels, fitted to the PNG): the font size and the center of the ink box
D_TAGLINE_FONT = {
    'dancing': {'name': 'DancingScript', 'file': 'DancingScript.ttf', 'tagline': (26.659, 149.402, 223.911)},
    'mistral': {'name': 'Mistral',       'file': 'Mistral.ttf',       'tagline': (27.761, 147.840, 226.006)},
}

# The colors
DISC_CLR  = '#E06666'
BRUSH_CLR = '#FF6060'
TEXT_CLR  = '#FFFFFF' #<! The letters, the rim and the tagline

# The disc (pixels): the center, the radius and the width of the white rim (inside the radius)
D_DISC = {'x': 150.407, 'y': 100.822, 'r': 96.575, 'rimW': 1.2}

# The outline of the brush (pixels, measured at 50% coverage): its left and right ends by row, the bristles slope down to the right
L_BRUSH_LEFT  = [(205, 52), (209, 46), (212, 34), (216, 25), (219, 29), (221, 39), (226, 38), (229, 39), (231, 29), (233, 25),
                 (236, 29), (238, 42), (241, 44), (243, 59)]
L_BRUSH_RIGHT = [(205, 236), (207, 249), (209, 256), (212, 263), (216, 274), (219, 271), (221, 263), (224, 260), (226, 263),
                 (229, 274), (231, 273), (234, 265), (236, 260), (238, 262), (240, 246), (243, 245)]
D_BRUSH = {
    'yTop'       : 205.0, 'yBot': 243.5,  #<! The top and the bottom edges (at `x = xMid`)
    'xMid'       : 150.0, 'slope': 0.016, #<! The stroke goes down by `slope` per pixel to the right
    'edgeJitter' : 1.0,                   #<! The roughness of the outline of the body [Pixel]
    'numHairs'   : 90,                    #<! The frayed top and bottom edges: thin hairs along them
    'hairLen'    : (5.0, 40.0),
    'hairW'      : (0.5, 1.2),
    'hairAlpha'  : (0.25, 0.75),
    'hairOffset' : (-0.5, 2.5),           #<! Outward from the edge [Pixel]
    'numStreaks' : 16,                    #<! The dry ends: streaks per end
    'streakIn'   : (4.0, 14.0),           #<! Into the body [Pixel]
    'streakOut'  : (1.0, 7.0),            #<! Out of the outline [Pixel]
    'streakW'    : (1.0, 2.0),
    'streakAlpha': (0.5, 1.0),
    'taperLen'   : (3.0, 8.0),            #<! The pointed ends of the hairs and the streaks [Pixel]
    'wobble'     : 0.3,                   #<! The waviness of a hair [Pixel]
}


# %% Auxiliary Functions

def TextPathAt( textStr: str, fontFilePath: str, fontSize: float, x: float, y: float ) -> Path:
    """
    The text as a path, its baseline from `(x, y)` (pixels, the y axis down).
    """

    oPath = TextPath((0, 0), textStr, size = 1, prop = FontProperties(fname = fontFilePath))

    return oPath.transformed(Affine2D().scale(fontSize, -fontSize).translate(x, y))

def TaglinePath( fontFilePath: str, tuTagline: Tuple[float, float, float] ) -> Path:
    """
    The tagline as a path, centered on the center of its ink box.
    """

    fontSize, cX, cY   = tuTagline
    oPath              = TextPathAt(TAGLINE_STR, fontFilePath, fontSize, 0, 0)
    (x0, y0), (x1, y1) = oPath.get_extents().get_points()

    return oPath.transformed(Affine2D().translate(cX - (x0 + x1) / 2, cY - (y0 + y1) / 2))

def RimPath() -> Path:
    """
    The white rim of the disc: a ring, the inner circle mirrored (the opposite direction makes it a hole).
    """

    oOut = Path.circle((D_DISC['x'], D_DISC['y']), D_DISC['r'])
    oIn  = Path.circle((0, 0), D_DISC['r'] - D_DISC['rimW']).transformed(Affine2D().scale(1, -1).translate(D_DISC['x'], D_DISC['y']))

    return Path.make_compound_path(oOut, oIn)

def EdgeY( vX: NDArray, yEdge: float, dB: dict ) -> NDArray:

    return yEdge + dB['slope'] * (vX - dB['xMid'])

def BristlePath( xStart: float, xEnd: float, yMid: float, widthVal: float, oRng: np.random.Generator, dB: dict ) -> Path:
    """
    A bristle (a hair or a streak): a thin horizontal stroke with pointed ends and a slight waviness.
    """

    vX     = np.linspace(xStart, xEnd, max(4, int((xEnd - xStart) / 4) + 2))
    tLen   = oRng.uniform(*dB['taperLen'], size = 2)
    vTaper = np.clip(np.minimum((vX - xStart) / tLen[0], (xEnd - vX) / tLen[1]), 0, 1) ** 0.6
    vPhase = oRng.uniform(0, 2 * np.pi, size = 2)
    vY     = EdgeY(vX, yMid, dB) + dB['wobble'] * (np.sin(vX / 23 + vPhase[0]) + 0.5 * np.sin(vX / 9 + vPhase[1]))
    vH     = 0.5 * widthVal * vTaper
    mV     = np.r_[np.c_[vX, vY - vH], np.c_[vX[::-1], (vY + vH)[::-1]], [[xStart, vY[0]]]]

    return Path(mV, [Path.MOVETO] + [Path.LINETO] * (len(mV) - 2) + [Path.CLOSEPOLY])

def BodyPath( oRng: np.random.Generator, dB: dict ) -> Path:
    """
    The body of the brush: the outline of the original (the ends by row, the top and the bottom edges), slightly rough.
    """

    mLeft, mRight = np.array(L_BRUSH_LEFT, dtype = float), np.array(L_BRUSH_RIGHT, dtype = float)
    vY     = np.linspace(dB['yTop'], dB['yBot'], 40)
    vXL    = np.interp(vY, mLeft[:, 0], mLeft[:, 1])
    vXR    = np.interp(vY, mRight[:, 0], mRight[:, 1])
    vXTop  = np.linspace(vXR[0], vXL[0], int((vXR[0] - vXL[0]) / 3))
    vXBot  = np.linspace(vXL[-1], vXR[-1], int((vXR[-1] - vXL[-1]) / 3))
    mV     = np.r_[np.c_[vXL, vY + EdgeY(vXL, 0, dB)], np.c_[vXBot, EdgeY(vXBot, dB['yBot'], dB)],
                   np.c_[vXR[::-1], vY[::-1] + EdgeY(vXR[::-1], 0, dB)], np.c_[vXTop, EdgeY(vXTop, dB['yTop'], dB)]]
    mV    += oRng.uniform(-1, 1, size = mV.shape) * dB['edgeJitter']
    mV     = np.r_[mV, mV[:1]]

    return Path(mV, [Path.MOVETO] + [Path.LINETO] * (len(mV) - 2) + [Path.CLOSEPOLY])

def BrushPaths( seedNum: int, dB: dict = D_BRUSH ) -> List[Tuple[Path, float]]:
    """
    The brush stroke: the body, the hairs of the frayed edges and the streaks of the dry ends, each with its opacity.
    """

    oRng   = np.random.default_rng(seedNum)
    mLeft  = np.array(L_BRUSH_LEFT, dtype = float)
    mRight = np.array(L_BRUSH_RIGHT, dtype = float)
    lPaths = [(BodyPath(oRng, dB), 1.0)]
    for _ in range(dB['numHairs']):
        isTop   = oRng.uniform() < 0.5
        yEdge   = dB['yTop'] - oRng.uniform(*dB['hairOffset']) if isTop else dB['yBot'] + oRng.uniform(*dB['hairOffset'])
        xL, xR  = np.interp(yEdge, mLeft[:, 0], mLeft[:, 1]), np.interp(yEdge, mRight[:, 0], mRight[:, 1])
        lenVal  = oRng.uniform(*dB['hairLen'])
        xStart  = oRng.uniform(xL, max(xL, xR - lenVal))
        lPaths.append((BristlePath(xStart, min(xR, xStart + lenVal), yEdge, oRng.uniform(*dB['hairW']), oRng, dB), oRng.uniform(*dB['hairAlpha'])))
    for mEnd, signVal in ((mLeft, -1), (mRight, 1)):
        for _ in range(dB['numStreaks']):
            yMid   = oRng.uniform(dB['yTop'] + 1, dB['yBot'] - 1)
            xEnd   = np.interp(yMid, mEnd[:, 0], mEnd[:, 1])
            xA, xB = xEnd - signVal * oRng.uniform(*dB['streakIn']), xEnd + signVal * oRng.uniform(*dB['streakOut'])
            lPaths.append((BristlePath(min(xA, xB), max(xA, xB), yMid, oRng.uniform(*dB['streakW']), oRng, dB), oRng.uniform(*dB['streakAlpha'])))

    return lPaths

def LogoLayers( faFontPath: str, dFa: dict, taglineFontPath: str, dTagline: dict, seedNum: int ) -> List[Tuple[Path, str, float, float]]:
    """
    The layers of the logo, bottom to top: (path, color, opacity, outline width), pixels of the canvas.
    """

    lLayers  = [(Path.circle((D_DISC['x'], D_DISC['y']), D_DISC['r']), DISC_CLR, 1.0, 0.0), (RimPath(), TEXT_CLR, 1.0, 0.0)]
    lLayers += [(TextPathAt(ch, faFontPath, *dFa[ch]), TEXT_CLR, 1.0, dFa['strokeW']) for ch in 'fa']
    lLayers += [(oPath, BRUSH_CLR, alphaVal, 0.0) for oPath, alphaVal in BrushPaths(seedNum)]
    lLayers += [(TaglinePath(taglineFontPath, dTagline['tagline']), TEXT_CLR, 1.0, 0.0)]

    return lLayers

def SvgPathElement( oPath: Path, clrStr: str, alphaVal: float, strokeW: float ) -> str:

    opacityStr = '' if alphaVal == 1 else f' fill-opacity="{NumStr(alphaVal)}"'
    strokeStr  = f' stroke="{clrStr}" stroke-width="{NumStr(strokeW)}" stroke-linejoin="round"' if strokeW > 0 else ''

    return f'<path d="{PathToSvgD(oPath)}" fill="{clrStr}"{opacityStr}{strokeStr}/>'

def LogoSvg( outWidth: int, outHeight: int, lLayers: List[Tuple[Path, str, float, float]], bgClr: Union[str, None] ) -> str:
    """
    The logo as an SVG: a path per layer.
    """

    x0, y0, boxW, boxH = ViewBox(outWidth, outHeight, (0, 0, CANVAS_SIZE, CANVAS_SIZE))
    lSvg = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{outWidth}" height="{outHeight}" viewBox="{NumStr(x0)} {NumStr(y0)} {NumStr(boxW)} {NumStr(boxH)}">',
        '<title>Fixel Algorithms</title>',
        f'<rect x="{NumStr(x0)}" y="{NumStr(y0)}" width="{NumStr(boxW)}" height="{NumStr(boxH)}" fill="{bgClr}"/>' if bgClr else '',
        *[SvgPathElement(*tuLayer) for tuLayer in lLayers],
        '</svg>',
    ]

    return '\n'.join(lineStr for lineStr in lSvg if lineStr)

def LogoPng( outWidth: int, outHeight: int, lLayers: List[Tuple[Path, str, float, float]], bgClr: Union[str, None] ) -> NDArray:
    """
    The logo as an RGBA image (`uint8`): the layers composited over the background, in order.
    """

    tuBox  = ViewBox(outWidth, outHeight, (0, 0, CANVAS_SIZE, CANVAS_SIZE))
    mAlpha = np.full((outHeight, outWidth, 1), 1.0 if bgClr else 0.0)
    mRgb   = np.ones((outHeight, outWidth, 3)) * (np.array(to_rgb(bgClr)) if bgClr else 0.0)
    for oPath, clrStr, alphaVal, strokeW in lLayers:
        mCov      = alphaVal * Coverage(oPath, outWidth, outHeight, tuBox, strokeW)
        mAlphaNew = mCov + mAlpha * (1.0 - mCov)
        mRgb      = (mCov * np.array(to_rgb(clrStr)) + mAlpha * (1.0 - mCov) * mRgb) / np.maximum(mAlphaNew, 1e-12)
        mAlpha    = mAlphaNew

    return np.round(255 * np.concatenate([mRgb, mAlpha], axis = 2)).astype(np.uint8)


# %% Main

def Main() -> None:

    oParser = argparse.ArgumentParser(description = 'Recreates the sketch logo of Fixel Algorithms (`Fixel Algorithms - Email Logo 002.png`) as an SVG, and optionally a PNG.')
    oParser.add_argument('--output', default = None, help = 'The SVG file, the PNG: the same name, `.png` (default: `Artifacts/FixelLogoSketch[<Fa>][<Tagline>].svg`, the names of the non default fonts).')
    oParser.add_argument('--width', type = int, default = None, help = f'The width [Pixel] (default: {CANVAS_SIZE}, or by the height).')
    oParser.add_argument('--height', type = int, default = None, help = f'The height [Pixel] (default: {CANVAS_SIZE}, or by the width).')
    oParser.add_argument('--png', action = 'store_true', help = 'Also writes a PNG.')
    oParser.add_argument('--background', default = None, help = 'A background color, e.g. "#222222" (default: transparent).')
    oParser.add_argument('--seed', type = int, default = 0, help = 'The seed of the brush stroke (default: 0).')
    oParser.add_argument('--fa', choices = list(D_FA_FONT), default = 'futura', help = 'The font of `fa` (default: futura, the closest to the original).')
    oParser.add_argument('--tagline', choices = list(D_TAGLINE_FONT), default = 'dancing', help = 'The font of the tagline (default: dancing, the closest to the original).')
    oParser.add_argument('--fa-font', default = None, help = 'The font file of `fa` (default: the file of `--fa`, in `assets/fonts`).')
    oParser.add_argument('--tagline-font', default = None, help = 'The font file of the tagline (default: the file of `--tagline`, in `assets/fonts`).')
    oArgs = oParser.parse_args()

    dFa, dTagline   = D_FA_FONT[oArgs.fa], D_TAGLINE_FONT[oArgs.tagline]
    faFontPath      = oArgs.fa_font or FindFont(dFa['file'])
    taglineFontPath = oArgs.tagline_font or FindFont(dTagline['file'])
    for fontPath, fileName in ((faFontPath, dFa['file']), (taglineFontPath, dTagline['file'])):
        if fontPath is None:
            oParser.error(f'The font `{fileName}` was not found: copy it into `assets/fonts` (see the header) or set its argument.')

    if oArgs.output is None:
        suffixStr    = ('' if oArgs.fa == oParser.get_default('fa') else dFa['name']) + ('' if oArgs.tagline == oParser.get_default('tagline') else dTagline['name'])
        oArgs.output = os.path.join(ARTIFACTS_FOLDER_PATH, f'FixelLogoSketch{suffixStr}.svg')

    outWidth  = oArgs.width or oArgs.height or CANVAS_SIZE
    outHeight = oArgs.height or outWidth
    lLayers   = LogoLayers(faFontPath, dFa, taglineFontPath, dTagline, oArgs.seed)

    os.makedirs(os.path.dirname(os.path.abspath(oArgs.output)), exist_ok = True)
    with open(oArgs.output, 'w', encoding = 'utf-8') as hFile:
        hFile.write(LogoSvg(outWidth, outHeight, lLayers, oArgs.background))
    print(f'Saved: {oArgs.output} ({outWidth} x {outHeight})')

    if oArgs.png:
        pngPath = os.path.splitext(oArgs.output)[0] + '.png'
        iio.imwrite(pngPath, LogoPng(outWidth, outHeight, lLayers, oArgs.background))
        print(f'Saved: {pngPath}')


if __name__ == '__main__':
    Main()
