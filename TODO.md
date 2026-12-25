# TODO

Open tasks. Remove a task once it is done. Do not reuse its identifier.

## Publishing

 - P7. Once the new site is online, move the DNS of `fixelalgorithms.co` to an account of my own (Operator).

## Detailizer 4

The page is built but not linked: `content/products/detailizer4/index.md`.

 - D1. Create the FastSpring product `FixelDetailizer4` and test the Buy button (Operator).
 - D2. Replace the pictures borrowed from Detailizer 3: before / after examples and the presentation image.
 - D4. Decide on an upgrade policy (Operator) and add it to the page.
 - D5. At launch: move `current`, `weight` and `aliases` from Detailizer 3, add `og` and update the date and MD5 of the release.
 - D6. Review `content/support/fixel-algorithms-support-detailizer4.html`. It is a copy of the support page: keep them in step or merge them.
 - D7. Review `content/news/2026-12-22-fixel-detailizer-4.md`. At launch update its date.
 - D8. Review the panel images, created by `tools/FixelDetailizerUi.py`.
 - D9. Replace the example images of the user guide, which are of Detailizer 3, and check its tips and settings on Detailizer 4.
 - D10. Test both manual installation methods of the installation guide on Photoshop 2027 (Operator).

## Content

 - C1. Add the 4 missing pictures of the PixelGear 2 user guide (Listed in `tools/BASELINE_BROKEN.txt`).
 - C2. Replace or remove the videos of `content/news/2017-03-09-fixel-detailizer-post.md` which return error 403.
 - C3. `static/products/NBPFreqsepControl2T.html` loads with no style: the host of its style sheets is gone.

## Tools

 - T1. Check the position of the dot of the `i` in text logo 4 (`compact` layout of `tools/FixelLogoText.py`).
 - T2. Change the dates in the script headers to `YYYY_MM_DD`.
 - T3. Remove the early `return` statements of `tools/CheckUrls.py`.
