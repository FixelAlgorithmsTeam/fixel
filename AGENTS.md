# Repository Instructions

These instructions apply to this project folder (where `AGENTS.md` resides), its subfolders and related folders.

## Revision History

| Version | Date       | User        | Content / Changes |
|---------|------------|-------------|-------------------|
| 1.0.005 | 2026_12_22 | Royi Avital | Host versions     |
| 1.0.004 | 2026_12_22 | Royi Avital | LFS access check  |
| 1.0.003 | 2026_12_22 | Royi Avital | Folder `assets`   |
| 1.0.002 | 2026_12_22 | Royi Avital | Prompts and TODO  |
| 1.0.001 | 2026_12_22 | Royi Avital | Site structure    |
| 1.0.000 | 2026_12_22 | Royi Avital | First version     |

## Project

 - Domain: Company Website (Static Site).
 - Description: The source of `https://fixelalgorithms.co`, built with Hugo and published on GitHub Pages by a push to `master`.

 - Structure: See `Site Structure` in `README.md`.
 - Build Outputs: `public/` (Site) and `tools/Artifacts/` (Logos).
 - Checks: After changing the site, run `hugo --cleanDestinationDir` and then `python tools/CheckUrls.py`.  
   Use the `hugo` on the path. Published addresses must keep working.

## Guidelines

 - Start by reading `README.md` rather than scanning all files. Open other files only when the task needs them.
 - Keep `README.md` up to date, mainly `Site Structure`.
 - Open tasks are in `TODO.md`. Update it when a task is done or found. The repository is public: never write secrets or private details in it.
 - Role prompts are kept in `PROMPTS.md`, not in this file.
 - Do not scan `static/`, `assets/` or `public/`. They hold mostly binary and generated files.
 - Keep the implementation clear, easy to follow and well commented for humans.
 - Coding style should match the existing code, both in writing conventions and abstraction style.
 - Be focused and short on documentation and text.
 - Use `YYYY_MM_DD` for dates. Hugo post file names and front matter keep `YYYY-MM-DD`.
 - Use `CRLF` line endings for text files in this repository.
 - The Operator may leave inline hints in text for the agent, such as `<Agent: Complete this according to description>`.
 - Use the native targeted edit tool of the agent when changing text files.
 - Do not change the project folder structure (Adding, removing, renaming or moving folders) unless explicitly asked.  
   If a structural change is needed, ask the Operator.
 - Notify the Operator when a binary file is added.
 - State exactly the host versions a product supports (For example `2027` or `CC2017 → CC2021`).  
   Never use open ended versions (`2027+`, `and above`). Add a version only once it is released and supported.
 - Never leave any hint that code, documentation or operations were produced by an agent, except in `AGENTS.md` and `PROMPTS.md`.  
   All repository artifacts must read as written by Royi Avital.  
   When credit or authorship is added (Only when asked or needed), use `Royi Avital`.
 - When listing items for the Operator to address, assign a unique identifier to every item (`1.`, `2.`, ...).
 - Create plans only when explicitly requested. Report changes and checks in the final response.
 - Add a row to the revision history (Newest first) when changing this file.
 - The Operator (Royi Avital) may override any guideline / rule in this document.

## Environments

 - Never read the `.env` file.

### Python

1. Use the `python` on the path.
2. Never create new environments or virtual environments.
3. Do not install packages. You may ask the Operator to install them.
4. Follow the coding style of these scripts:
   - [tools/FixelLogo.py](tools/FixelLogo.py)
   - [tools/FixelLogoSketch.py](tools/FixelLogoSketch.py)
   - [tools/FixelLogoText.py](tools/FixelLogoText.py)
5. Use `os.path` for paths. Avoid `pathlib`.
6. Prefer `imageio` over `PIL` / `pillow` for loading images.
7. Avoid `opencv` unless it is a must. Prefer `scikit-image`.

### Git

1. Use only the `git` on the path.
2. Never run `git init`, `git add`, `git commit`, `git pull`, `git fetch` or `git push`.  
   In general, do not run `git` commands which change the tree (`git reset`, `git restore`, `git checkout`, `git clean`, `git stash`, etc.).
3. You may use `git` for other file related operations (For example `git status`, `git diff` and `git log`).
4. Do not change `.gitignore` or `.gitattributes` files (In any folder) unless explicitly asked or asked and approved.
5. Check that `git config lfs.access` returns `basic`. Otherwise a push may fail with `You must have push access to verify locks`.  
   If it does not, ask the Operator to run `git config lfs.access basic`.

### Markdown

1. Use _Title Case_ for titles.
2. Pad the columns of tables to a common width, so the pipes align.
3. Do not use "," before the "and" / "or" of the last item in a list (Avoid the Oxford comma).
4. Use short concise sentences.

## Notations / Conventions

### General

 - Variables are _camelCase_ with a type prefix (See below).
 - Constants are `UPPER_SNAKE_CASE`.
 - Variable names should be at least 2 words.  
   For example, `eps` should be `valEps` and `gain` should be `valGain`.  
   Use `ii`, `jj`, `kk` for loop indices. Include units where ambiguous (`strideBytes`, `offsetPixels`, `delayMs`).
 - Self written functions, methods and classes are _PascalCase_.
 - Align `=` and end of line comments across consecutive lines when readable.
 - Prefer a single exit point at the end of a function. Avoid early `return` statements.

### Python

```python
someVar    = 2                          #<! Notation for a variable
SOME_CONST = 1000                       #<! Notation for a constant
vVector    = np.random.rand(4)          #<! Notation for 1D array
mMatrix    = np.random.rand(4, 3)       #<! Notation for 2D array
tTensor    = np.random.rand(4, 3, 2, 3) #<! Notation for nD array (Tensor)
tuTuple    = (1, 2, 3)                  #<! Notation for a tuple
lList      = [1, 2, 3]                  #<! Notation for a list
dDict      = {1: 3, 2: 2, 3: 1}         #<! Notation for a dictionary
oObj       = MyClass()                  #<! Notation for an object
hObj       = plt.Axes()                 #<! Notation for an object / handler / function handler
```

 - Use `#<!` for inline end of line comments.
 - Use type hints for function signatures. Use `NDArray` (`from numpy.typing import NDArray`) for NumPy arrays.

### JavaScript

```js
const MAX_PREVIEW_PX = 2048;     //<! Constant
let   valFineGain    = 0.5;      //<! Scalar value
let   numScales      = 5;        //<! Count / dimension
let   isBypass       = false;    //<! Boolean flag
const lPresets       = [];       //<! List / array
const dParams        = {};       //<! Plain object / map
const hOnChange      = () => {}; //<! Callback / handler
```

 - Use `//<!` for inline end of line comments.
