---
# A new product: hugo new content products/<family><number>/index.md
# Put its pictures in static/products/<family><number>/images/
title: "Fixel Name N - Short Description for Photoshop"
class: product
sidebar: true
# one entry per popup that has data below
outputs: [html, systemrequirements, versionhistory, upgradepolicy]
# the next five lines only for the newest version of a product: sidebar, home badge, /products/<family>/
current: true
weight: 80
family: name
family_title: Name
aliases: [/products/name/]
name: Fixel Name N
# buy_title: only if the buy box should show another title than name
subtitle: One line description
hero: {src: images/PresentationImage.png, width: 840, height: 560, alt: Name Presentation Image}
features:                       # 3 or 4
  - {css: "feature-name name-first", title: Feature, text: "Text, <em>HTML</em> allowed."}
showcase:                       # any number, in order; types: beforeafter, image, video, tour
  - {type: beforeafter, before: images/Image001Before.jpg, after: images/Image001After.jpg, width: 850, height: 567}
  - {type: image, src: images/UserInterface.png, width: 750, height: 520, alt: User Interface, framed: true}
resources:
  - {title: Installation Guide, url: ../../support/guide.html, icon: common-doc-sprite common-installation-guide, text: "Installation guide."}
license: Multiplatform License
price: $40.00
buttons:                        # stores: fastspring (item), sendowl or link (url), aescripts
  - {store: fastspring, item: FixelName1, host: Photoshop, range: "CC2017 &rarr; CC2021", os: [Windows, macOS], version: 1.0.000}
reviews: []                     # title, stars, byline, text
requirements: {title: System Requirements, html: "<h3 class=\"licensing-title\">System Requirements</h3>"}
version_history:
  - {version: 1.0.000, notes: [First release.]}
upgrade_policy: "<h3 class=\"licensing-title\">Upgrade Policy</h3>"
---
