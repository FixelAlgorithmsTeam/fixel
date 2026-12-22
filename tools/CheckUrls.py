# %% [markdown]
#
# [![Fixel Algorithms](https://fixelalgorithms.co/images/CCExt.png)](https://fixelalgorithms.gitlab.io)
#
# # Fixel Algorithms - Check the Built Site
# Checks the site built by Hugo (`public`) before publishing it.
#
#  - Every listed address (`URL_INVENTORY.txt`, `ASSET_INVENTORY.txt`) still answers, with exactly the same spelling.
#  - No PSD file is published.
#  - No new broken internal links (the known ones are listed in `BASELINE_BROKEN.txt`).
#  - No missing file named in `css/Theme.css` and no unrendered template tag in the style sheets.
#  - Requires `beautifulsoup4`.
#
# Usage:
#
# ```
# hugo --cleanDestinationDir                #<! Builds the site into `public`
# python tools/CheckUrls.py                 #<! Checks `public`, the exit code is 1 on problems
# python tools/CheckUrls.py --public <Path> #<! Checks another build
# python tools/CheckUrls.py --help
# ```
#
# > Script by:
# > - Royi Avital RoyiAvital@fixelalgorithms.com
#
# ## Revision History
#
# | Version | Date       | User        |Content / Changes                                                   |
# |---------|------------|-------------|--------------------------------------------------------------------|
# | 1.0.000 | 22/12/2026 | Royi Avital | First version                                                      |

# %% Packages

# General Tools
from bs4 import BeautifulSoup

# Miscellaneous
import argparse
import os
import re
import sys
from urllib.parse import unquote, urljoin, urlsplit

# Typing
from typing import List, Union


# %% Constants

SCRIPT_FOLDER_PATH = os.path.dirname(os.path.abspath(__file__))
PUBLIC_FOLDER_PATH = os.path.join(os.path.dirname(SCRIPT_FOLDER_PATH), 'public')

SITE_URL     = 'https://fixelalgorithms.co/'
L_SITE_HOSTS = ['fixelalgorithms.co', 'www.fixelalgorithms.co']

L_INVENTORY_FILE_NAME = ['URL_INVENTORY.txt', 'ASSET_INVENTORY.txt']
BASELINE_FILE_NAME    = 'BASELINE_BROKEN.txt'

# A saved copy of a page from another site: its menu links never worked here
L_SNAPSHOT_PAGE = ['products/NBPFreqsepControl2T.html']


# %% Auxiliary Functions

def ReadLines( fileName: str ) -> List[str]:
    """
    The lines of a text file in the folder of the script.
    """

    with open(os.path.join(SCRIPT_FOLDER_PATH, fileName), 'r', encoding = 'utf-8') as hFile:
        return hFile.read().splitlines()

def ReadText( filePath: str ) -> str:

    with open(filePath, 'r', encoding = 'utf-8', errors = 'replace') as hFile:
        return hFile.read()

def ListFiles( folderPath: str, fileExt: str ) -> List[str]:
    """
    The paths of the files with the extension `fileExt` under the folder (recursively).
    """

    return [os.path.join(rootPath, fileName)
            for rootPath, _, lFileName in os.walk(folderPath)
            for fileName in lFileName if fileName.lower().endswith(fileExt)]

def RelativePath( filePath: str, folderPath: str ) -> str:
    """
    The path relative to the folder, with `/` as the separator (as in an address).
    """

    return os.path.relpath(filePath, folderPath).replace(os.sep, '/')

def IsExactFile( publicPath: str, relPath: str ) -> bool:
    """
    True if the file exists with exactly this spelling (GitHub's servers are case sensitive).
    """

    currPath = publicPath
    for partStr in relPath.split('/'):
        if partStr in ('', '.'):
            continue
        if not os.path.isdir(currPath) or partStr not in os.listdir(currPath):
            return False
        currPath = os.path.join(currPath, partStr)

    return os.path.isfile(currPath)

def IsServed( publicPath: str, urlPath: str ) -> bool:
    """
    True if the address (the path part of a URL) is answered by a file of the site.
    """

    relPath = urlPath.strip('/')
    lPath   = [f'{relPath}/index.html']
    if relPath and not urlPath.endswith('/'):
        lPath += [relPath, f'{relPath}.html']

    return any(IsExactFile(publicPath, filePath) for filePath in lPath)

def LocalPath( baseUrl: str, linkStr: str ) -> Union[str, None]:
    """
    The path on the site of a link found at `baseUrl` (`None` for a link leading elsewhere).
    """

    oUrl = urlsplit(urljoin(baseUrl, linkStr.strip()))
    if oUrl.scheme not in ('http', 'https') or oUrl.netloc.lower() not in L_SITE_HOSTS:
        return None

    return unquote(oUrl.path) or '/'

def CheckInventory( publicPath: str, lUrl: List[str] ) -> List[str]:
    """
    The listed addresses which are no longer served.
    """

    return [f'address is gone: {urlStr}' for urlStr in lUrl if not IsServed(publicPath, urlStr)]

def CheckPublished( publicPath: str ) -> List[str]:
    """
    The files which must not be published.
    """

    return [f'must not be published: {os.path.relpath(filePath, publicPath)}' for filePath in ListFiles(publicPath, '.psd')]

def CheckLinks( publicPath: str ) -> List[str]:
    """
    The broken internal links of the pages, which are not in the baseline.
    """

    lKnown  = [lineStr.split(' ', 1)[1] for lineStr in ReadLines(BASELINE_FILE_NAME)]
    dBroken = {} #<! The broken address -> the first page linking to it
    for filePath in ListFiles(publicPath, '.html'):
        pageName = RelativePath(filePath, publicPath)
        if pageName in L_SNAPSHOT_PAGE:
            continue
        baseUrl = urljoin(SITE_URL, pageName.removesuffix('index.html'))
        oSoup   = BeautifulSoup(ReadText(filePath), 'html.parser')
        for oTag in oSoup.find_all(True):
            for attrName in ('href', 'src'):
                linkStr = oTag.get(attrName)
                if not linkStr:
                    continue
                urlPath = LocalPath(baseUrl, linkStr)
                if urlPath is None or IsServed(publicPath, urlPath):
                    continue
                if re.sub(r'index\.html$', '', urlPath) not in lKnown:
                    dBroken.setdefault(urlPath, pageName)

    return [f'new broken link: {urlPath}  (in {pageName})' for urlPath, pageName in sorted(dBroken.items())]

def CheckStyleSheets( publicPath: str ) -> List[str]:
    """
    Template tags which were never rendered and, in `css/Theme.css`, missing pictures and fonts.
    """

    lProblem = []
    for filePath in ListFiles(os.path.join(publicPath, 'css'), '.css'):
        sheetName = RelativePath(filePath, publicPath)
        sheetStr  = ReadText(filePath)
        if '{{' in sheetStr or '{%' in sheetStr:
            lProblem.append(f'unrendered template tag in {sheetName}')
        if sheetName != 'css/Theme.css':
            continue #<! The other sheets are unmodified libraries
        sheetStr = re.sub(r'/\*.*?\*/', '', sheetStr, flags = re.S)
        for linkStr in re.findall(r'url\(\s*[\'"]?([^\'")]+)', sheetStr):
            urlPath = LocalPath(urljoin(SITE_URL, sheetName), linkStr)
            if urlPath is not None and not IsServed(publicPath, urlPath):
                lProblem.append(f'missing file named in {sheetName}: {urlPath}')

    return lProblem


# %% Main

def Main() -> None:

    oParser = argparse.ArgumentParser(description = 'Checks the built site: the listed addresses, broken links, style sheets and files which must not be published.')
    oParser.add_argument('--public', default = PUBLIC_FOLDER_PATH, help = 'The folder of the built site (default: `public`).')
    oArgs = oParser.parse_args()

    if not os.path.isdir(oArgs.public):
        oParser.error(f'The folder `{oArgs.public}` was not found: run `hugo` first.')

    sys.stdout.reconfigure(encoding = 'utf-8') #<! Addresses may have non ASCII characters

    lUrl     = [urlStr for fileName in L_INVENTORY_FILE_NAME for urlStr in ReadLines(fileName)]
    lProblem = CheckInventory(oArgs.public, lUrl) + CheckPublished(oArgs.public) + CheckLinks(oArgs.public) + CheckStyleSheets(oArgs.public)

    for problemStr in lProblem:
        print(problemStr)
    print(f'{len(lUrl)} addresses checked, {len(lProblem)} problem(s)')

    sys.exit(1 if lProblem else 0)


if __name__ == '__main__':
    Main()
