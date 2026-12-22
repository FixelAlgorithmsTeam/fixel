# %% [markdown]
#
# [![Fixel Algorithms](https://fixelalgorithms.co/images/CCExt.png)](https://fixelalgorithms.gitlab.io)
#
# # Fixel Algorithms - Process Assets
# Synchronizes the `assets` folder with a private Cloudflare R2 bucket.
#
# Three indices (Relative path -> size and SHA-256) are compared:
#
#  - The local files of `assets/`.
#  - The shared index, `assets/assets.json`: what everyone should have. Tracked by Git.
#  - The base index, `assets/.sync.json`: what this machine had after its last sync. Not tracked.
#
# | Since the last sync                      | `sync` does                        |
# |------------------------------------------|------------------------------------|
# | Only the local file changed or is new    | Uploads it, updates `assets.json`  |
# | Only `assets.json` changed or has a new  | Downloads it                       |
# | The local file was deleted               | Removes it from `assets.json`      |
# | `assets.json` dropped the file           | Deletes the local file             |
# | Both changed, differently                | Nothing: reports a conflict        |
#
#  - The files are stored in the bucket by their SHA-256. Nothing is ever deleted from the bucket.
#  - It asks before deleting, removing from the index or discarding a local change.
#  - Hidden files and folders and `~` temporary files are not synchronized.
#  - Only the standard library is used. The requests are signed with AWS Signature Version 4.
#  - The endpoint must be `https://`.
#
# The settings are read from `.env` in the root of the repository (Ignored by Git, never commit it).
# An environment variable of the same name takes precedence.
#
# | Variable                          | Value                                                |
# |-----------------------------------|------------------------------------------------------|
# | `CLOUDFLARE_R2_ENDPOINT`          | `https://<Account ID>.r2.cloudflarestorage.com`      |
# | `CLOUDFLARE_R2_BUCKET`            | The name of the bucket                               |
# | `CLOUDFLARE_R2_ACCESS_KEY_ID`     | Of an R2 API token (Object Read & Write, one bucket) |
# | `CLOUDFLARE_R2_SECRET_ACCESS_KEY` | Of the same token                                    |
#
# Usage:
#
# ```
# python tools/ProcessAssets.py                             #<! `status`: what `sync` would do (No network)
# python tools/ProcessAssets.py sync                        #<! Synchronizes, then commit `assets/assets.json`
# python tools/ProcessAssets.py sync --mine "FA Logo.psd"   #<! Keeps the local version of the file
# python tools/ProcessAssets.py sync --theirs "FA Logo.psd" #<! Takes the version of `assets.json`
# python tools/ProcessAssets.py sync --yes                  #<! Does not ask
# ```
#
# > Script by:
# > - Royi Avital RoyiAvital@fixelalgorithms.com
#
# ## Revision History
#
# | Version | Date       | User        |Content / Changes                                                   |
# |---------|------------|-------------|--------------------------------------------------------------------|
# | 1.2.000 | 2026_12_22 | Royi Avital | HTTPS only, atomic writes, index validation, always uploads        |
# | 1.1.000 | 2026_12_22 | Royi Avital | `sync` replaces `push` and `pull`, the folder is `assets`          |
# | 1.0.001 | 2026_12_22 | Royi Avital | The settings are read from `.env`                                  |
# | 1.0.000 | 2026_12_22 | Royi Avital | First version                                                      |

# %% Packages

# Miscellaneous
import argparse
import datetime
import hashlib
import hmac
import http.client
import json
import os
import re
import sys
import urllib.error
import urllib.request
from urllib.parse import quote, urlsplit

# Typing
from typing import Dict, List, Union


# %% Constants

SCRIPT_FOLDER_PATH = os.path.dirname(os.path.abspath(__file__))
ROOT_FOLDER_PATH   = os.path.dirname(SCRIPT_FOLDER_PATH)
ASSETS_FOLDER_NAME = 'assets'
ASSETS_FOLDER_PATH = os.path.join(ROOT_FOLDER_PATH, ASSETS_FOLDER_NAME)
ENV_FILE_PATH      = os.path.join(ROOT_FOLDER_PATH, '.env')

SHARED_FILE_NAME = 'assets.json' #<! In `assets`, tracked by Git
BASE_FILE_NAME   = '.sync.json'  #<! In `assets`, local

# Files which are never synchronized (Besides hidden files and `~` temporary files)
L_SKIP_NAME = [SHARED_FILE_NAME, 'Thumbs.db', 'desktop.ini']
PART_EXT    = '.part' #<! A file being written

# The actions of a sync, in the order of the report
D_ACTION_TITLE = {'upload': 'Upload', 'download': 'Download', 'delete': 'Delete local', 'remove': 'Drop from index', 'conflict': 'Conflict'}

ENDPOINT_NAME = 'CLOUDFLARE_R2_ENDPOINT'
BUCKET_NAME   = 'CLOUDFLARE_R2_BUCKET'
KEY_ID_NAME   = 'CLOUDFLARE_R2_ACCESS_KEY_ID'
SECRET_NAME   = 'CLOUDFLARE_R2_SECRET_ACCESS_KEY'
L_ENV_NAME    = [ENDPOINT_NAME, BUCKET_NAME, KEY_ID_NAME, SECRET_NAME]

REGION_NAME = 'auto' #<! The region of R2
TIME_OUT    = 300    #<! [Sec]


# %% Auxiliary Functions

# Files

def HashData( byData: bytes ) -> str:

    return hashlib.sha256(byData).hexdigest()

def ReadData( filePath: str ) -> bytes:

    with open(filePath, 'rb') as hFile:
        byData = hFile.read()

    return byData

def WriteData( filePath: str, byData: bytes ) -> None:
    """
    Replaces a file atomically: an interrupted run leaves the old content, not a half written file.
    """

    with open(filePath + PART_EXT, 'wb') as hFile:
        hFile.write(byData)
        hFile.flush()
        os.fsync(hFile.fileno())
    os.replace(filePath + PART_EXT, filePath)

def LocalPath( relPath: str ) -> str:

    return os.path.join(ASSETS_FOLDER_PATH, *relPath.split('/'))

def IsSkipped( fileName: str ) -> bool:
    """
    True for the name of a file or a folder which is never synchronized.
    """

    return fileName.startswith(('.', '~')) or fileName.endswith(PART_EXT) or (fileName in L_SKIP_NAME)

def IsAssetPath( relPath: str ) -> bool:
    """
    True for a path as `ScanAssets` makes them: relative, with `/`. It cannot leave `assets`.
    """

    lPart = relPath.split('/')

    return all(partStr and not IsSkipped(partStr) for partStr in lPart) and ('\\' not in relPath) and (':' not in relPath)

def ScanAssets() -> Dict[str, dict]:
    """
    The index of the local files.
    """

    dFile = {}
    for rootPath, lFolderName, lFileName in os.walk(ASSETS_FOLDER_PATH):
        # Changing the list in place keeps `os.walk` out of the folder
        lFolderName[:] = [folderName for folderName in lFolderName if not IsSkipped(folderName)]
        for fileName in lFileName:
            if not IsSkipped(fileName):
                filePath       = os.path.join(rootPath, fileName)
                byData         = ReadData(filePath)
                relPath        = os.path.relpath(filePath, ASSETS_FOLDER_PATH).replace(os.sep, '/')
                dFile[relPath] = {'size': len(byData), 'sha256': HashData(byData)}

    return dFile

def ReadIndex( fileName: str ) -> Dict[str, dict]:
    """
    An index file of `assets` (Empty if the file does not exist). Raises `ValueError` if it is not valid.
    """

    dFile    = {}
    filePath = os.path.join(ASSETS_FOLDER_PATH, fileName)
    if os.path.isfile(filePath):
        with open(filePath, 'r', encoding = 'utf-8-sig') as hFile:
            dFile = json.load(hFile)
        if not isinstance(dFile, dict):
            raise ValueError('Not an object of files')
        for relPath, dInfo in dFile.items():
            isEntry = isinstance(dInfo, dict) and isinstance(dInfo.get('size'), int) and re.fullmatch('[0-9a-f]{64}', str(dInfo.get('sha256')))
            if not (isEntry and IsAssetPath(relPath)):
                raise ValueError(f'Bad entry: {relPath}')

    return dFile

def WriteIndex( fileName: str, dFile: Dict[str, dict] ) -> None:
    """
    Writes an index, a line per file: Git can show and merge the changes.
    """

    lLine   = [f'  {json.dumps(relPath, ensure_ascii = False)}: {json.dumps(dFile[relPath])}' for relPath in sorted(dFile)]
    textStr = '{\n' + ',\n'.join(lLine) + '\n}\n' if lLine else '{}\n'

    os.makedirs(ASSETS_FOLDER_PATH, exist_ok = True)
    WriteData(os.path.join(ASSETS_FOLDER_PATH, fileName), textStr.replace('\n', '\r\n').encode('utf-8'))

# Bucket

def ReadSettings() -> Dict[str, str]:
    """
    The settings of the bucket: from the environment, else from the `.env` file (Lines of `NAME=value`).
    """

    dFile = {}
    if os.path.isfile(ENV_FILE_PATH):
        with open(ENV_FILE_PATH, 'r', encoding = 'utf-8-sig') as hFile:
            lLine = hFile.read().splitlines()
        for lineStr in lLine:
            nameStr, sepStr, valueStr = lineStr.partition('=')
            if sepStr:
                dFile[nameStr.strip().removeprefix('export ').strip()] = valueStr.strip().strip('\'"')

    dEnv = {nameStr: (os.environ.get(nameStr) or dFile.get(nameStr, '')).strip() for nameStr in L_ENV_NAME}
    # The dashboard shows the endpoint with the bucket appended as well
    dEnv[ENDPOINT_NAME] = dEnv[ENDPOINT_NAME].rstrip('/').removesuffix(f'/{dEnv[BUCKET_NAME]}')

    return dEnv

def IsSecureUrl( urlStr: str ) -> bool:
    """
    True if the requests to the address are encrypted.
    """

    oUrl = urlsplit(urlStr)

    return (oUrl.scheme == 'https') and bool(oUrl.netloc)

def SignHeaders( methodStr: str, urlStr: str, dHeader: Dict[str, str], hashStr: str, accessKey: str, secretKey: str, regionName: str, timeStr: str ) -> Dict[str, str]:
    """
    The headers of a request, including the `Authorization` of AWS Signature Version 4.
    """

    oUrl    = urlsplit(urlStr)
    dSigned = {nameStr.lower(): valueStr.strip() for nameStr, valueStr in dHeader.items()}
    dSigned.update({'host': oUrl.netloc, 'x-amz-content-sha256': hashStr, 'x-amz-date': timeStr})

    namesStr   = ';'.join(sorted(dSigned))
    headersStr = ''.join(f'{nameStr}:{dSigned[nameStr]}\n' for nameStr in sorted(dSigned))
    requestStr = '\n'.join([methodStr, oUrl.path, oUrl.query, headersStr, namesStr, hashStr])
    scopeStr   = f'{timeStr[:8]}/{regionName}/s3/aws4_request'
    signStr    = '\n'.join(['AWS4-HMAC-SHA256', timeStr, scopeStr, HashData(requestStr.encode())])

    byKey = f'AWS4{secretKey}'.encode()
    for partStr in scopeStr.split('/'):
        byKey = hmac.new(byKey, partStr.encode(), hashlib.sha256).digest()
    signStr = hmac.new(byKey, signStr.encode(), hashlib.sha256).hexdigest()

    dSigned['authorization'] = f'AWS4-HMAC-SHA256 Credential={accessKey}/{scopeStr},SignedHeaders={namesStr},Signature={signStr}'

    return dSigned

def SendRequest( methodStr: str, objKey: str, dEnv: Dict[str, str], byData: Union[bytes, None] = None ) -> Union[bytes, None]:
    """
    A request for an object of the bucket. Returns `None` if the object is missing (`GET`).
    """

    urlStr  = f'{dEnv[ENDPOINT_NAME]}/{quote(dEnv[BUCKET_NAME])}/{quote(objKey)}'
    timeStr = datetime.datetime.now(datetime.timezone.utc).strftime('%Y%m%dT%H%M%SZ')
    dHeader = SignHeaders(methodStr, urlStr, {}, HashData(byData or b''), dEnv[KEY_ID_NAME], dEnv[SECRET_NAME], REGION_NAME, timeStr)
    dHeader.update({'user-agent': 'ProcessAssets', 'content-type': 'application/octet-stream'}) #<! Not signed

    byReply  = None
    oRequest = urllib.request.Request(urlStr, data = byData, headers = dHeader, method = methodStr)
    try:
        with urllib.request.urlopen(oRequest, timeout = TIME_OUT) as oReply:
            byReply = oReply.read()
    except urllib.error.HTTPError as oError:
        if (oError.code != 404) or (methodStr != 'GET'):
            raise

    return byReply

# Synchronization

def PlanSync( dLocal: Dict[str, dict], dShared: Dict[str, dict], dBase: Dict[str, dict], lMine: List[str], lTheirs: List[str] ) -> Dict[str, str]:
    """
    The action for each file which differs between the local files and the shared index.
    A side is the one which changed if the other side still equals the base. `lMine` / `lTheirs` decide by hand.
    """

    dPlan = {}
    for relPath in sorted(set(dLocal) | set(dShared)):
        localHash  = dLocal.get(relPath, {}).get('sha256')
        sharedHash = dShared.get(relPath, {}).get('sha256')
        baseHash   = dBase.get(relPath, {}).get('sha256')
        if localHash != sharedHash:
            isMine   = (relPath in lMine) or ((relPath not in lTheirs) and (sharedHash == baseHash))
            isTheirs = (relPath in lTheirs) or ((relPath not in lMine) and (localHash == baseHash))
            if isMine:
                dPlan[relPath] = 'upload' if localHash else 'remove'
            elif isTheirs:
                dPlan[relPath] = 'download' if sharedHash else 'delete'
            else:
                dPlan[relPath] = 'conflict'

    return dPlan

def PrintPlan( dPlan: Dict[str, str], numFiles: int ) -> None:

    for actionName, titleStr in D_ACTION_TITLE.items():
        for relPath in (relPath for relPath in dPlan if dPlan[relPath] == actionName):
            print(f'{titleStr:16s} {relPath}')

    lCount = [f'{sum(valueStr == actionName for valueStr in dPlan.values())} {titleStr.lower()}' for actionName, titleStr in D_ACTION_TITLE.items() if actionName in dPlan.values()]
    print(f'{numFiles} local files: {", ".join(lCount) if lCount else "in sync"}')

def ConfirmPlan( dPlan: Dict[str, str], dLocal: Dict[str, dict], dBase: Dict[str, dict] ) -> bool:
    """
    Asks before an action which loses something: a deletion, a removal from the index or a local change.
    """

    lDrop = [relPath for relPath, actionName in dPlan.items() if actionName in ('delete', 'remove')]
    lLost = [relPath for relPath, actionName in dPlan.items()
             if (actionName in ('download', 'delete')) and (relPath in dLocal) and (dLocal[relPath]['sha256'] != dBase.get(relPath, {}).get('sha256'))]

    isConfirmed = True
    if lDrop or lLost:
        for relPath in lLost:
            print(f'Your changes of this file will be lost: {relPath}')
        try:
            replyStr = input(f'{len(lDrop)} deletions, {len(lLost)} local changes lost. Proceed? [y/N] ')
        except EOFError:
            replyStr = '' #<! No console: the answer is no
        isConfirmed = replyStr.strip().lower() in ('y', 'yes')

    return isConfirmed

def ApplySync( dPlan: Dict[str, str], dLocal: Dict[str, dict], dShared: Dict[str, dict], dBase: Dict[str, dict], dEnv: Dict[str, str] ) -> List[str]:
    """
    Executes the plan and writes both indices. Running it again after a failure completes the work.
    """

    lProblem   = []
    dNewShared = dict(dShared)
    # Files which are equal on both sides are the new base. The others keep the old one until handled.
    dNewBase = {relPath: dBase[relPath] for relPath in dPlan if relPath in dBase}
    dNewBase.update({relPath: dLocal[relPath] for relPath in dLocal if relPath not in dPlan})

    try:
        # Uploads first. Deletions before downloads: a rename of the letter case is the same file on Windows.
        for actionName in ('upload', 'remove', 'delete', 'download'):
            for relPath in (relPath for relPath in dPlan if dPlan[relPath] == actionName):
                isDone = False
                if actionName == 'upload':
                    dInfo  = dLocal[relPath]
                    byData = ReadData(LocalPath(relPath))
                    if HashData(byData) != dInfo['sha256']:
                        lProblem.append(f'changed while uploading, run again: {relPath}')
                    else:
                        # Always sent, so an existing object of this key is replaced by the verified bytes
                        SendRequest('PUT', dInfo['sha256'], dEnv, byData)
                        dNewShared[relPath] = dInfo
                        dNewBase[relPath]   = dInfo
                        isDone = True
                elif actionName == 'download':
                    dInfo  = dShared[relPath]
                    byData = SendRequest('GET', dInfo['sha256'], dEnv)
                    if (byData is None) or (HashData(byData) != dInfo['sha256']):
                        lProblem.append(f'missing or damaged in the bucket: {relPath}')
                    else:
                        filePath = LocalPath(relPath)
                        os.makedirs(os.path.dirname(filePath), exist_ok = True)
                        WriteData(filePath, byData)
                        dNewBase[relPath] = dInfo
                        isDone = True
                else: #<! `remove` (From the shared index) or `delete` (The local file)
                    if actionName == 'delete':
                        os.remove(LocalPath(relPath))
                    dNewShared.pop(relPath, None)
                    dNewBase.pop(relPath, None)
                    isDone = True
                if isDone:
                    print(f'Done: {D_ACTION_TITLE[actionName].lower()} {relPath}')
    finally:
        # Also after a failure: what was done is recorded
        if dNewShared != dShared:
            WriteIndex(SHARED_FILE_NAME, dNewShared)
            print(f'`{ASSETS_FOLDER_NAME}/{SHARED_FILE_NAME}` changed: commit it')
        WriteIndex(BASE_FILE_NAME, dNewBase)

    return lProblem


# %% Main

def Main() -> None:

    oParser = argparse.ArgumentParser(description = 'Synchronizes the `assets` folder with a private Cloudflare R2 bucket.')
    oParser.add_argument('action', nargs = '?', choices = ['status', 'sync'], default = 'status', help = 'The action (default: status).')
    oParser.add_argument('--mine', nargs = '+', action = 'extend', default = [], metavar = 'FILE', help = 'Files (Relative to `assets`) whose local version wins.')
    oParser.add_argument('--theirs', nargs = '+', action = 'extend', default = [], metavar = 'FILE', help = 'Files whose version of `assets.json` wins.')
    oParser.add_argument('--yes', action = 'store_true', help = 'Does not ask before deleting or discarding.')
    oArgs = oParser.parse_args()

    sys.stdout.reconfigure(encoding = 'utf-8') #<! Paths may have non ASCII characters

    dEnv   = ReadSettings()
    lUnset = [nameStr for nameStr in L_ENV_NAME if not dEnv[nameStr]]
    if (oArgs.action == 'sync') and lUnset:
        oParser.error(f'Set in `.env`: {", ".join(lUnset)}.')
    if (oArgs.action == 'sync') and not IsSecureUrl(dEnv[ENDPOINT_NAME]):
        oParser.error(f'`{ENDPOINT_NAME}` must be an `https://` address.')

    try:
        fileName = SHARED_FILE_NAME
        dShared  = ReadIndex(fileName)
        fileName = BASE_FILE_NAME
        dBase    = ReadIndex(fileName)
    except ValueError as oError: #<! Invalid JSON as well
        oParser.error(f'`{ASSETS_FOLDER_NAME}/{fileName}` is not a valid index (An unresolved Git merge?): {oError}')
    dLocal = ScanAssets()

    lMine, lTheirs = ([pathStr.replace('\\', '/').removeprefix(f'{ASSETS_FOLDER_NAME}/') for pathStr in lPath] for lPath in (oArgs.mine, oArgs.theirs))

    dPlan     = PlanSync(dLocal, dShared, dBase, lMine, lTheirs)
    lProblem  = [f'nothing to decide for: {relPath}' for relPath in lMine + lTheirs if relPath not in dPlan]
    lProblem += [f'both `--mine` and `--theirs`: {relPath}' for relPath in sorted(set(lMine) & set(lTheirs))]

    PrintPlan(dPlan, len(dLocal))
    if (oArgs.action == 'sync') and not lProblem:
        if oArgs.yes or ConfirmPlan(dPlan, dLocal, dBase):
            try:
                lProblem = ApplySync(dPlan, dLocal, dShared, dBase, dEnv)
            except urllib.error.HTTPError as oError:
                lProblem = [f'The bucket refused the request: {oError.code} {oError.reason}. Check `.env` and the token.']
            except urllib.error.URLError as oError:
                lProblem = [f'Cannot reach `{ENDPOINT_NAME}`: {oError.reason}']
            except (OSError, http.client.HTTPException) as oError: #<! A locked file, a dropped connection
                lProblem = [f'Stopped, run again: {oError}']
        else:
            lProblem = ['Nothing was changed.']

    numConflicts = sum(actionName == 'conflict' for actionName in dPlan.values())
    if numConflicts:
        lProblem.append(f'{numConflicts} conflicts: run `sync` with `--mine <file>` or `--theirs <file>`.')

    for problemStr in lProblem:
        print(problemStr)

    sys.exit(1 if lProblem else 0)


if __name__ == '__main__':
    Main()
