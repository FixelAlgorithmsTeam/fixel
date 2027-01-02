# Fixel Algorithms Website

The source of https://fixelalgorithms.co, built with [Hugo](https://gohugo.io) 0.172.4.

```sh
hugo server          # preview at http://localhost:1313
hugo                 # build into public/
```

## Site Structure

Hugo renders `content/` with the templates in `layouts/` and copies `static/` as it is.
There is no theme, no npm and no asset pipeline.

### Folders

| Folder                | Holds                                                                        |
|-----------------------|------------------------------------------------------------------------------|
| `content/`            | The pages: `products/`, `news/`, `support/`, `buy/` and `_index.md` (Home)   |
| `layouts/`            | Page templates, `_partials/`, `_shortcodes/` and `_markup/` (Images)         |
| `static/`             | Served under the same paths: images, CSS, JavaScript and PDF                 |
| `assets/`             | Source files (PSD, TIFF) and fonts. Not in Git, see Assets below             |
| `archetypes/`         | The template of a new product page                                           |
| `tools/`              | Site checker and its address lists, asset, logo and product image scripts    |
| `hugo.toml`           | Configuration: permalinks, pagination, tags, Markdown and popup formats      |
| `.github/workflows/`  | The publishing workflow                                                      |

Files in `static/` are kept out of Git LFS by the last rule in `.gitattributes`, as the publishing build does not download them.

### Addresses

| Address                            | Source                                    | Template (`layouts/`)         |
|------------------------------------|-------------------------------------------|-------------------------------|
| `/`                                | `content/_index.md` (Front matter only)   | `home.html`                   |
| `/products/<name>/`                | `content/products/<name>/index.md`        | `products/page.html`          |
| `/products/<name>/<popup>.html`    | The same front matter                     | `products/page.<format>.html` |
| `/products/<name>/TZ.html`, `R...` | `content/products/variants/*.md`          | `products/page.html`          |
| `/products/<family>/`              | `aliases` of the current product          | `alias.html` (Redirect)       |
| `/news/`, `/news/page/<n>/`        | `content/news/`                           | `news/section.html`           |
| `/news/<yyyy>/<mm>/<slug>/`        | `content/news/<file>.md`                  | `news/page.html`              |
| `/news/tags/`, `/news/tags/<tag>/` | `tags` of the posts                       | `taxonomy.html`, `term.html`  |
| `/support/`, `/support/<page>`     | `content/support/*.html`                  | `section.html`, `page.html`   |
| `/buy/` and its popups             | `content/buy/_index.html`, `static/buy/`  | `section.html`                |
| `/rss.xml`                         | The posts                                 | `home.rss.xml`                |
| Missing address                    |                                           | `404.html`                    |

There is no `/products/` list page. `static/news/page2/` and `page3/` redirect old pager addresses.

### Page Shell

 - `baseof.html` wraps every page with `head.html`, `nav.html`, `footer.html` and `scripts.html` (In `_partials/`).
 - Libraries come from CDNs: Bootstrap 3.3.7, jQuery 1.11.0 and Font Awesome 4.7.
 - The site has one style sheet of its own: `static/css/Theme.css`. It is divided into commented sections.
 - Services: FastSpring, SendOwl and aescripts (Buy buttons), MailChimp (Mailing list), CommentBox (Comments on posts),
   Iubenda (Cookies and privacy), Google Analytics and Cloudflare (In front of GitHub Pages).

### Front Matter Flags

| Key                 | Effect                                                                        |
|---------------------|-------------------------------------------------------------------------------|
| `class`             | `product`, `news`, `support` or `buy`: the active menu tab                    |
| `class: support`    | Also loads the FAQ search (`faq-patrol.min.js`)                               |
| `sidebar`           | Follows the scroll position in the product sidebar                            |
| `math`              | Loads MathJax: `$...$` and `$$...$$`                                          |
| `beforeafter`       | Loads the before / after slider on a post. Products get it from `showcase`    |
| `hidden`            | Not listed in the news and the RSS, only under its tags (User guides)         |
| `draft`             | The page is not built. Preview with `hugo server -D`                          |

### Product Pages

A product page is data only: all of it is in the front matter. `archetypes/products.md` shows the main keys.
The sections come in this order, each by a partial in `layouts/_partials/product/`:

| Front Matter                                                | Partial         | Notes                                              |
|-------------------------------------------------------------|-----------------|----------------------------------------------------|
| `name`, `subtitle`, `hero`                                  | `overview.html` |                                                    |
| `features`                                                  | `features.html` | 3 or 4 items: `css`, `title`, `text`               |
| `showcase`                                                  | `showcase.html` | Blocks of `beforeafter`, `image`, `video`, `tour`  |
| `resources`                                                 | `resources.html`| Links with an icon from a document sprite          |
| `license`, `price`, `buttons`, `buy_title`                  | `buy.html`      | `store`: `fastspring`, `sendowl`, `aescripts`      |
| `reviews`, `reviews_intro`                                  | `reviews.html`  | Optional                                           |
| `requirements`, `version_history`, `upgrade_policy`         | `popups.html`   | The popup links                                    |

 - `outputs` must list `html` and one entry per popup: `systemrequirements` (Or `minimumrequirements`, by the `requirements.title`),
   `versionhistory` and `upgradepolicy`.
 - `family` groups the versions of a product. Only the newest one has `current: true`, `weight` (Order), `family_title` and `aliases`.
   The sidebar, the home page badges and `/products/<family>/` follow from these.
 - A `fastspring` button needs `item` and a `sendowl` one needs `url`. Both also have `host`, `range`, `version` and `os` (`[Windows, macOS]`).
   An `aescripts` button has only `store`.
 - A variant page has `variant_of`, `url`, `buttons` and `sitemap: {disable: true}`. The product data comes from the base product.
 - `og` (Social tags) and `schema` (Structured data) are optional.
 - Pictures are in `static/products/<name>/images/` and are referenced as `images/<file>`.
   The folders without a number (`static/products/<family>/`) hold older pictures which are still linked.
 - A new family needs classes in `Theme.css`: `.product-badge-<family>` (A position in `images/ProductsSprite.png`),
   `.feature-<family>`, `.<family>-<feature>` and `.<family>-doc-sprite`.

### News Posts

 - A file `content/news/YYYY-MM-DD-name.md` with `title`, `date`, `author` and `slug`.
 - The text before `<!--more-->` is the summary. The posts may contain raw HTML. Links stay as written.
 - Pictures are in `static/news/images/` and are referenced as `/news/images/<file>`.
 - Shortcodes: `note`, `tip`, `warning`, `important` (Inner text), `callout` (`type`), `img`, `image-user`,
   `before-after`, `carousel` (Lists separated by `|`), `youtube-embed` (`id`) and `mailchimp`.
 - `tags` is a list taken from the ones below. The `Key Words` line at the end of a post is separate (For search engines).
     - Product: `Detailizer`, `Contrastica`, `EdgeHancer`, `Zone Selector`, `Recolor`, `FFT Wizard` and `PixelGear`.
     - Topic: `Sharpening`, `Contrast`, `Luminosity Masks`, `Color Grading` and `Restoration`.
     - Type: `Release`, `User Guide`, `Tutorial` and `Video` (The post embeds a video).
 - A new tag creates a new address. Add it to `tools/URL_INVENTORY.txt`.

### Support and Buy Pages

 - Hand written HTML with a front matter of `title` and `class`. A new support page also sets `url: /support/<name>.html`.
 - An FAQ item is `<div class="def"><dt>Question</dt><dd>Answer</dd></div>` inside a `<dl>`.
 - The popups of the buy page are the HTML files in `static/buy/`.

## Adding Things

| New     | How                                                                                              |
|---------|--------------------------------------------------------------------------------------------------|
| Post    | Add a file as described under News Posts                                                         |
| Product | `hugo new content products/<family><n>/index.md`, then fill in the fields                        |
| Version | Copy the product folder, then move `current`, `weight` and `aliases` from the old one to the new |

## Assets

`assets/` holds the source files. They are stored in a private Cloudflare R2 bucket, not in Git.
Git tracks only their index, `assets/assets.json` (Paths, sizes and checksums). The website build does not need them.
Hugo reserves this folder for its asset pipeline, which the site does not use: nothing in it is published.

```sh
python tools/ProcessAssets.py          # status: what sync would do (No network)
python tools/ProcessAssets.py sync     # synchronize, then commit assets/assets.json
```

Hidden files and folders and `~` temporary files are not synchronized.

The routine is `git pull`, `sync`, commit and `git push`. For each file, `sync` compares the local file,
`assets.json` and what this machine had after its last sync (`assets/.sync.json`):

| Since the last sync                     | `sync` does                        |
|-----------------------------------------|------------------------------------|
| Only the local file changed or is new   | Uploads it, updates `assets.json`  |
| Only `assets.json` changed or has a new | Downloads it                       |
| The local file was deleted              | Removes it from `assets.json`      |
| `assets.json` dropped the file          | Deletes the local file             |
| Both changed, differently               | Nothing: reports a conflict        |

It asks before deleting or discarding anything (`--yes` to skip). Decide a conflict with `--mine <file>` or `--theirs <file>`.
The bucket never loses a file, so an older `assets.json` can be synchronized again.

`sync` reads `.env` in the root of the repository. Git ignores it. Never commit it.
The endpoint must be `https://`.

```
CLOUDFLARE_R2_ENDPOINT=https://<Account ID>.r2.cloudflarestorage.com
CLOUDFLARE_R2_BUCKET=<Bucket name>
CLOUDFLARE_R2_ACCESS_KEY_ID=<Access Key ID>
CLOUDFLARE_R2_SECRET_ACCESS_KEY=<Secret Access Key>
```

The keys come from an R2 API token (Cloudflare dashboard, R2, Overview, API Tokens, Manage) with `Object Read & Write` on this bucket only.

## Publishing

A push to `master` builds the site and publishes it on GitHub Pages (`.github/workflows/hugo.yml`).
To use another Hugo version, change `HUGO_VERSION` there.

The domain is registered at GoDaddy and its DNS is served by Cloudflare.
A visitor may see an old style sheet, script or image for up to 4 hours after a change.

## Checking a Change

```sh
hugo --cleanDestinationDir
python tools/CheckUrls.py
```

It reports addresses that stopped working, new broken links and PSD files in the build.
The addresses which must keep working are listed in `tools/URL_INVENTORY.txt` and `tools/ASSET_INVENTORY.txt`.
If you remove a page or a file on purpose, remove it from those lists as well.
Addresses are case sensitive. Known broken links are in `tools/BASELINE_BROKEN.txt`.
The script needs Python with `beautifulsoup4`.

## Testing the Buy Button

FastSpring opens the checkout only on the real domain, so it does nothing on `localhost`.
To test it, keep `hugo server` running and start a separate Edge window that reads the domain from it:

```bat
"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe" --user-data-dir="%TEMP%\edge-fixel" --host-resolver-rules="MAP fixelalgorithms.co:80 127.0.0.1:1313" --disable-features=HttpsUpgrades,HttpsFirstBalancedModeAutoEnable http://fixelalgorithms.co/products/recolor1/
```

## Logos

The scripts in `tools/` generate the logos as SVG (Add `--png` for a PNG). Each one has its usage in its header.
They need Python with `numpy`, `imageio` and `matplotlib`, and these fonts:

| Script               | Makes           | Fonts                                                        |
|----------------------|-----------------|--------------------------------------------------------------|
| `FixelLogo.py`       | The logo        | Segoe UI Light (Windows), `MAMMAGAMMA.ttf` (Optional)        |
| `FixelLogoText.py`   | The text logos  | `MAMMAGAMMA.ttf`, `Mistral.ttf` for logos 3 and 5            |
| `FixelLogoSketch.py` | The sketch logo | `Futura-Medium.ttf`, `DancingScript.ttf` (See `--help`)      |

The scripts read the fonts from `assets/fonts/` and write into `tools/Artifacts/`.
Git ignores both, as some of the fonts may not be distributed. After a fresh clone, `sync` the assets to get the fonts.
