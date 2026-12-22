# %% [markdown]
#
# [![Fixel Algorithms](https://fixelalgorithms.co/images/CCExt.png)](https://fixelalgorithms.gitlab.io)
#
# # Fixel Algorithms - The Text Logos
# Recreates the text logos of Fixel Algorithms (`Fixel Algorithms Logo 0<N>.png`) as an SVG, and optionally a PNG.
#
#  - The text: `fixel` above `ALGORITHMS` in Mamma Gamma (its capitals are small letters), the font sizes of the PSD files.
#    The dot of the `i` is a circle above its stem: the dot of the font is dropped (as in the PSD files).
#  - The tagline of `03`: `fixel your pixels` in Mistral (a font of Microsoft Office): `assets/fonts/Mistral.ttf`.
#    Mistral is a commercial font (Monotype), licensed with Office as a cloud font: selecting it in Word downloads it into
#    `%LOCALAPPDATA%\Microsoft\FontCache\4\CloudFonts\Mistral\<Number>.ttf`, copy it as `assets\fonts\Mistral.ttf`.
#  - The colors: the text by a theme (`dark` or `light`) and the background (`dark`, `light`, `none` or a color), each by an argument.
#    The light theme is the one of `02`: its white elements are invisible on its white background, as in the original.
#  - An optional noise on the background (the texture of `03` is Gaussian noise, a standard deviation of 2.7 gray levels), seeded.
#    With noise, the SVG embeds the background as a PNG image.
#  - The geometry was fitted to the PNG files (rendered and compared, pixel by pixel). The PSD files differ from them, e.g. in `01` `fixel` is 21 px lower.
#  - The square (`--square`): the avatars, `Fixel Algorithms Avatar 180px.png` (`--logo 1`) and `Fixel Algorithms Avatar 530px.png` (`--logo 3`, no tagline).
#    Each avatar is an exact square crop of its logo (verified: all the pixels of the text are identical).
#  - The glyphs become paths: showing the SVG needs no font.
#
# | Logo | Layout    | Theme   | Background | Size [Pixel] |
# |------|-----------|---------|------------|--------------|
# | `01` | `stacked` | `dark`  | `#2A2A2A`  | 225 x 166    |
# | `02` | `stacked` | `light` | `light`    | 225 x 166    |
# | `03` | `tagline` | `dark`  | `dark`     | 1000 x 500   |
# | `04` | `compact` | `dark`  | `dark`     | 320 x 132    |
# | `05` | `email`   | `email` | `light`    | 184 x 70     |
#
# `05` is `Fixel Algorithms - Email Logo 001.png`: gray `fixel` and tagline, black `ALGORITHMS` and dot, on white.
#
# Usage:
#
# ```
# python FixelLogoText.py --logo 1 --png                      #<! Artifacts/FixelLogoText01.svg / .png, as `Fixel Algorithms Logo 01.png`
# python FixelLogoText.py --logo 3 --noise 2.7 --seed 5 --png #<! With the texture of the background
# python FixelLogoText.py --logo 4 --background none --png   #<! No background (transparent): Artifacts/FixelLogoText04NoBg.svg / .png
# python FixelLogoText.py --logo 1 --square --png             #<! The avatar, 180 x 180: Artifacts/FixelLogoText01Square.svg / .png
# python FixelLogoText.py --logo 3 --square --noise 2.7 --png #<! The avatar, 530 x 530
# python FixelLogoText.py --layout compact --theme light --background light --output Artifacts/FixelLogoTextLight.svg
# python FixelLogoText.py --help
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
import base64
import os

# Typing
from typing import Dict, Tuple, Union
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

# Fixel Logo
from FixelLogo import ARTIFACTS_FOLDER_PATH, MARK_FONT_FILE_NAME, FindFont, NumStr, PathToSvgD


# %% Constants

TEXT_FONT_FILE_NAME    = MARK_FONT_FILE_NAME #<! Mamma Gamma
TAGLINE_FONT_FILE_NAME = 'Mistral.ttf'       #<! Mistral (Microsoft Office)

TAGLINE_STR = 'fixel your pixels'
DOT_MIN_Y   = 0.6 #<! [Em] The dot of `i` is the only sub path of `fixel` above it (the x height: 0.482)

# The colors of the elements by the theme
D_THEME = {
    'dark' : {'algorithms': '#FFFFFF', 'fixel': '#7A7A7A', 'dot': '#FFFFFF', 'tagline': '#000000'},
    'light': {'algorithms': '#FFFFFF', 'fixel': '#000000', 'dot': '#FFFFFF', 'tagline': '#000000'},
    'email': {'algorithms': '#000000', 'fixel': '#7A7A7A', 'dot': '#000000', 'tagline': '#7A7A7A'},
}
D_BACKGROUND = {'dark': '#2F2F2F', 'light': '#FFFFFF'}

# The layouts, in pixels of the canvas (of the PSD file, the y axis down):
#  - `canvas`, `size`: the canvas and the default size of the output.
#  - `algorithms`, `fixel`: the font size and the origin (the left of the baseline).
#  - `dot`: the center and the radius.
#  - `tagline`: the font size (of the PSD file) and the center of its ink box (the text is centered).
#  - `square`, `squareSize`: the region of the avatar (x, y, side) and its size.
#  - `region`: the region shown (x, y, width, height), the canvas by default.
D_LAYOUT = {
    'stacked': {'canvas': (678, 500), 'size': (225, 166),
                'algorithms': (115.083, 114.019, 427.931), 'fixel': (400.868, 83.692, 357.898), 'dot': (224.808, 128.954, 14.436),
                'square': (69.307, -21.200, 542.400), 'squareSize': 180},
    'tagline': {'canvas': (1000, 500), 'size': (1000, 500),
                'algorithms': (115.099, 70.971, 426.149), 'fixel': (400.235, 43.051, 336.717), 'dot': (182.768, 107.856, 14.447),
                'tagline': (72.0, 788.440, 397.873),
                'square': (31.0, -36.0, 530.0), 'squareSize': 530},
    'compact': {'canvas': (320, 132), 'size': (320, 132),
                'algorithms': (35.008, 92.712, 117.271), 'fixel': (120.225, 82.327, 100.133), 'dot': (127.622, 7.823, 7.014)},
}
# The email logo: the `tagline` layout with the tagline at the size of `ALGORITHMS`, lower and to the right
D_LAYOUT['email'] = {**D_LAYOUT['tagline'], 'size': (184, 70), 'region': (26.343, 12.340, 1172.323, 445.992), 'tagline': (115.062, 885.964, 393.568)}

# The logos, `Fixel Algorithms Logo 0<N>.png`
D_LOGO = {
    1: {'layout': 'stacked', 'theme': 'dark',  'background': '#2A2A2A'},
    2: {'layout': 'stacked', 'theme': 'light', 'background': 'light'},
    3: {'layout': 'tagline', 'theme': 'dark',  'background': 'dark'},
    4: {'layout': 'compact', 'theme': 'dark',  'background': 'dark'},
    5: {'layout': 'email',   'theme': 'email', 'background': 'light'}, #<! `Fixel Algorithms - Email Logo 001.png`
}


# %% Auxiliary Functions

def DropSubPaths( oPath: Path, minY: float ) -> Path:
    """
    The path without its sub paths which are entirely above `minY` (the y axis up).
    """

    vStart = list(np.flatnonzero(oPath.codes == Path.MOVETO)) + [len(oPath.codes)]
    lSub   = [(oPath.vertices[i0:i1], oPath.codes[i0:i1]) for i0, i1 in zip(vStart[:-1], vStart[1:])]
    lKeep  = [(mV, vC) for mV, vC in lSub if mV[vC != Path.CLOSEPOLY, 1].min() < minY] #<! The vertex of `CLOSEPOLY` is a placeholder

    return Path(np.concatenate([mV for mV, _ in lKeep]), np.concatenate([vC for _, vC in lKeep]))

def TextAt( textStr: str, fontFilePath: str, fontSize: float, x: float, y: float, dropAboveY: float = np.inf ) -> Path:
    """
    The text as a path, its baseline from `(x, y)` (pixels, the y axis down), without the sub paths above `dropAboveY` [Em].
    """

    oPath = TextPath((0, 0), textStr, size = 1, prop = FontProperties(fname = fontFilePath))
    if dropAboveY < np.inf:
        oPath = DropSubPaths(oPath, dropAboveY)

    return oPath.transformed(Affine2D().scale(fontSize, -fontSize).translate(x, y))

def LogoPaths( layoutName: str, textFontPath: str, taglineFontPath: Union[str, None] ) -> Dict[str, Path]:
    """
    The elements of the logo, in the order of the layers of the PSD files (pixels of the canvas).
    """

    dL     = D_LAYOUT[layoutName]
    dPaths = {
        'algorithms': TextAt('ALGORITHMS', textFontPath, *dL['algorithms']),
        'fixel'     : TextAt('fixel', textFontPath, *dL['fixel'], dropAboveY = DOT_MIN_Y),
        'dot'       : Path.circle(dL['dot'][:2], dL['dot'][2]),
    }
    if 'tagline' in dL and taglineFontPath:
        fontSize, cX, cY   = dL['tagline']
        oPath              = TextAt(TAGLINE_STR, taglineFontPath, fontSize, 0, 0)
        (x0, y0), (x1, y1) = oPath.get_extents().get_points()
        dPaths['tagline']  = oPath.transformed(Affine2D().translate(cX - (x0 + x1) / 2, cY - (y0 + y1) / 2))

    return dPaths

def ViewBox( outWidth: int, outHeight: int, tuRegion: Tuple[float, float, float, float] ) -> Tuple[float, float, float, float]:
    """
    The region of the canvas shown in the output: the region `(x, y, width, height)` centered, scaled to fit.
    """

    regX, regY, regW, regH = tuRegion
    scaleVal = min(outWidth / regW, outHeight / regH)
    boxW     = outWidth / scaleVal
    boxH     = outHeight / scaleVal

    return regX + (regW - boxW) / 2, regY + (regH - boxH) / 2, boxW, boxH

def NoisyBackground( outWidth: int, outHeight: int, bgClr: str, noiseStd: float, seedNum: int ) -> NDArray:
    """
    The background with Gaussian noise (gray, the standard deviation in gray levels) as an RGB image (`uint8`).
    """

    oRng   = np.random.default_rng(seedNum)
    mNoise = oRng.normal(0.0, noiseStd, (outHeight, outWidth, 1))

    return np.clip(np.round(255 * np.array(to_rgb(bgClr)) + mNoise), 0, 255).astype(np.uint8)

def LogoSvg( outWidth: int, outHeight: int, tuRegion: Tuple[float, float, float, float], dPaths: Dict[str, Path], dClr: Dict[str, str], bgClr: Union[str, None], mBg: Union[NDArray, None] ) -> str:
    """
    The logo as an SVG: the background (a color or the noisy image `mBg`) and the elements as paths.
    """

    x0, y0, boxW, boxH = ViewBox(outWidth, outHeight, tuRegion)
    boxStr = f'x="{NumStr(x0)}" y="{NumStr(y0)}" width="{NumStr(boxW)}" height="{NumStr(boxH)}"'
    if mBg is not None:
        pngStr = base64.b64encode(iio.imwrite('<bytes>', mBg, extension = '.png')).decode('ascii')
        bgStr  = f'<image {boxStr} preserveAspectRatio="none" style="image-rendering: pixelated" href="data:image/png;base64,{pngStr}"/>'
    else:
        bgStr = f'<rect {boxStr} fill="{bgClr}"/>' if bgClr else ''

    lSvg = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{outWidth}" height="{outHeight}" viewBox="{NumStr(x0)} {NumStr(y0)} {NumStr(boxW)} {NumStr(boxH)}">',
        '<title>Fixel Algorithms</title>',
        bgStr,
        *[f'<path d="{PathToSvgD(oPath)}" fill="{dClr[roleName]}"/>' for roleName, oPath in dPaths.items()],
        '</svg>',
    ]

    return '\n'.join(lineStr for lineStr in lSvg if lineStr)

def Coverage( oPath: Path, outWidth: int, outHeight: int, tuBox: Tuple[float, float, float, float], strokeW: float = 0.0 ) -> NDArray:
    """
    The coverage of the path, in [0, 1], rendered by Matplotlib (shape: `(outHeight, outWidth, 1)`).
    An optional outline of width `strokeW` (units of the box, round joins) makes the shape heavier.
    """

    x0, y0, boxW, boxH = tuBox
    oFig = Figure(figsize = (outWidth / 100, outHeight / 100), dpi = 100, facecolor = 'k')
    FigureCanvasAgg(oFig)
    hA = oFig.add_axes((0, 0, 1, 1))
    hA.set_xlim(x0, x0 + boxW)
    hA.set_ylim(y0 + boxH, y0)
    hA.axis('off')
    hA.add_patch(PathPatch(oPath, facecolor = 'w', edgecolor = 'w' if strokeW > 0 else 'none', linewidth = strokeW * (outWidth / boxW) * 72 / 100, joinstyle = 'round'))
    oFig.canvas.draw()

    return np.asarray(oFig.canvas.buffer_rgba())[:, :, :1] / 255.0

def LogoPng( outWidth: int, outHeight: int, tuRegion: Tuple[float, float, float, float], dPaths: Dict[str, Path], dClr: Dict[str, str], bgClr: Union[str, None], mBg: Union[NDArray, None] ) -> NDArray:
    """
    The logo as an RGBA image (`uint8`): the elements composited over the background, in order.
    """

    tuBox = ViewBox(outWidth, outHeight, tuRegion)
    if mBg is not None:
        mRgb, mAlpha = mBg / 255.0, np.ones((outHeight, outWidth, 1))
    elif bgClr:
        mRgb, mAlpha = np.ones((outHeight, outWidth, 3)) * np.array(to_rgb(bgClr)), np.ones((outHeight, outWidth, 1))
    else:
        mRgb, mAlpha = np.zeros((outHeight, outWidth, 3)), np.zeros((outHeight, outWidth, 1))

    for roleName, oPath in dPaths.items():
        mCov      = Coverage(oPath, outWidth, outHeight, tuBox)
        mAlphaNew = mCov + mAlpha * (1.0 - mCov)
        mRgb      = (mCov * np.array(to_rgb(dClr[roleName])) + mAlpha * (1.0 - mCov) * mRgb) / np.maximum(mAlphaNew, 1e-12)
        mAlpha    = mAlphaNew

    return np.round(255 * np.concatenate([mRgb, mAlpha], axis = 2)).astype(np.uint8)


# %% Main

def Main() -> None:

    oParser = argparse.ArgumentParser(description = 'Recreates the text logos of Fixel Algorithms (`Fixel Algorithms Logo 0<N>.png`) as an SVG, and optionally a PNG.')
    oParser.add_argument('--logo', type = int, choices = sorted(D_LOGO), default = 1, help = 'The logo to recreate: its layout, theme and background (default: 1, 5: the email logo).')
    oParser.add_argument('--layout', choices = sorted(D_LAYOUT), default = None, help = 'The layout (default: of the logo).')
    oParser.add_argument('--theme', choices = sorted(D_THEME), default = None, help = 'The colors of the text (default: of the logo).')
    oParser.add_argument('--background', default = None, help = '`dark`, `light`, `none` (transparent) or a color, e.g. "#222222" (default: of the logo).')
    oParser.add_argument('--noise', type = float, default = 0.0, help = 'The noise of the background: its standard deviation [Gray Levels] (default: 0, `03`: 2.7).')
    oParser.add_argument('--seed', type = int, default = 0, help = 'The seed of the noise (default: 0).')
    oParser.add_argument('--output', default = None, help = 'The SVG file, the PNG: the same name, `.png` (default: `Artifacts/FixelLogoText0<N>[Square][NoBg].svg`).')
    oParser.add_argument('--square', action = 'store_true', help = 'The square of the avatar (`stacked`: 180 x 180, `tagline`: 530 x 530, without the tagline).')
    oParser.add_argument('--width', type = int, default = None, help = 'The width [Pixel] (default: of the layout, or by the height).')
    oParser.add_argument('--height', type = int, default = None, help = 'The height [Pixel] (default: of the layout, or by the width).')
    oParser.add_argument('--png', action = 'store_true', help = 'Also writes a PNG.')
    oParser.add_argument('--font', default = FindFont(TEXT_FONT_FILE_NAME), help = f'The font of the text (default: `{TEXT_FONT_FILE_NAME}`).')
    oParser.add_argument('--tagline-font', default = FindFont(TAGLINE_FONT_FILE_NAME), help = f'The font of the tagline (default: `{TAGLINE_FONT_FILE_NAME}`).')
    oArgs = oParser.parse_args()

    dLogo      = D_LOGO[oArgs.logo]
    layoutName = oArgs.layout or dLogo['layout']
    dLayout    = D_LAYOUT[layoutName]
    bgName     = oArgs.background or dLogo['background']
    bgClr      = None if bgName == 'none' else D_BACKGROUND.get(bgName, bgName)

    if oArgs.font is None:
        oParser.error(f'The font of the text, `{TEXT_FONT_FILE_NAME}` (Mamma Gamma), was not found: set `--font`.')
    if oArgs.square and 'square' not in dLayout:
        oParser.error(f'The layout `{layoutName}` has no square: use `stacked` or `tagline`.')
    if 'tagline' in dLayout and not oArgs.square and oArgs.tagline_font is None:
        oParser.error(f'The font of the tagline, `{TAGLINE_FONT_FILE_NAME}` (Mistral), was not found: copy it into `assets/fonts` or set `--tagline-font`.')

    outName = f'FixelLogoText{oArgs.logo:02d}{"Square" if oArgs.square else ""}{"" if bgClr else "NoBg"}.svg'
    outPath = oArgs.output or os.path.join(ARTIFACTS_FOLDER_PATH, outName)

    # The size: the aspect ratio of the layout when a single dimension is set
    if oArgs.square:
        regX, regY, sideLen = dLayout['square']
        tuRegion            = (regX, regY, sideLen, sideLen)
        refWidth = refHeight = dLayout['squareSize']
    else:
        tuRegion            = dLayout.get('region', (0, 0, *dLayout['canvas']))
        refWidth, refHeight = dLayout['size']
    outWidth  = oArgs.width or (round(oArgs.height * refWidth / refHeight) if oArgs.height else refWidth)
    outHeight = oArgs.height or round(outWidth * refHeight / refWidth)

    dPaths = LogoPaths(layoutName, oArgs.font, None if oArgs.square else oArgs.tagline_font) #<! The tagline is out of the square
    mBg    = NoisyBackground(outWidth, outHeight, bgClr, oArgs.noise, oArgs.seed) if (bgClr and oArgs.noise > 0) else None
    lArgs  = [outWidth, outHeight, tuRegion, dPaths, D_THEME[oArgs.theme or dLogo['theme']], bgClr, mBg]

    os.makedirs(os.path.dirname(os.path.abspath(outPath)), exist_ok = True)
    with open(outPath, 'w', encoding = 'utf-8') as hFile:
        hFile.write(LogoSvg(*lArgs))
    print(f'Saved: {outPath} ({outWidth} x {outHeight})')

    if oArgs.png:
        pngPath = os.path.splitext(outPath)[0] + '.png'
        iio.imwrite(pngPath, LogoPng(*lArgs))
        print(f'Saved: {pngPath}')


if __name__ == '__main__':
    Main()
