---
title: Fixel EdgeHancer 4 - User Guide
date: 2026-12-28
author: Fixel Algorithms
hidden: true
slug: fixel-edgehancer-4-user-guide
tags: [EdgeHancer, Sharpening, User Guide]
---
![Fixel EdgeHancer 4 Simple, Smart & Effective Edge Enhancer Adobe Photoshop Plug In][01]

<!--more-->

# Fixel EdgeHancer 4 - Simple, Smart & Effective Edge Enhancer Filter - User Guide

## Introduction

[Fixel EdgeHancer 4][98] is all about enhancing edges. If you want to enhance a texture, hair, fabric, wood, fur, etc... this is the Plug In you need.

[Fixel EdgeHancer 4][98] is the 4th generation of the [Fixel EdgeHancer][97] family.  
This version adds the following features:

 *	Support for the New Generation of Photoshop  
	The panel is built on *Adobe Photoshop*'s UXP technology.  
	It can be used as a side panel with the image always available for peaking, zooming and panning.
 *	Faster Execution  
	The image processing runs on our own, fully independent, library.
 *	Smoother Intensity Control  
	Strong edges are bounded before blending, so highlights don't blow out at low `Intensity Level` settings.
 *	`LAB` Color Space Support  
	Besides `RGB` and Grayscale, the Plug In works on `LAB` documents.
 *	Modern Luminosity Spaces  
	`Luminosity Mode` works in `YCgCo` (Default) or `Oklab`.
 *	Presets  
	Built in presets and saving your own ones.

This user guide presents [Fixel EdgeHancer 4][98] to the user with simple guidelines on how to use properly to achieve optimal results.


{{< note >}}Fixel EdgeHancer 4 requires Adobe Photoshop 2027 (Version 28) on Windows (64 Bit) or macOS (14 and above). The CPU must be Apple Silicon (M1 and above) or an Intel / AMD CPU with `AVX2` support. For Photoshop CC2017 → CC2021 the user should use [Fixel EdgeHancer 3](</products/edgehancer3/> "Fixel EdgeHancer 3").{{< /note >}}


## Installation
The installation is done by the Creative Cloud desktop application.  
Please follow the following steps:

 *	Verify *Adobe Photoshop* is not running.
 *	Unzip the `ZIP` file downloaded on purchase.
 *	*Double Click* on `Fixel EdgeHancer 4 PS.ccx` and follow instructions.  
	The user may be asked for *Administrator* privileges in order to install the Plug In.
 *	Start *Adobe Photoshop* and launch the UI by going `Plugins -> Fixel EdgeHancer 4 PS` (See below).

If any issue arises, please refer to [Fixel EdgeHancer 4 Installation Guide][03].

## Fixel EdgeHancer 4 UI

This section will show [Fixel EdgeHancer 4][98] User Interface (UI) and how to use it.

### Launching EdgeHancer 4 User Interface (Panel)

In order to launch the panel the user should:

 *	Open Photoshop.
 *	In Photoshop menu click on `Plugins -> Fixel EdgeHancer 4 PS`.

Once done, the EdgeHancer 4 UI will present itself:

![][Figure001]
{class="center-img"}

The UI enable simple and intuitive operation of the edge enhancement process.  
The panel allows the user to interact with the image while adjusting its parameters as it was any other native *Panel* of *Photoshop*.  
Namely you can zoom in, zoom out and do panning while interacting with the panel.

### Main Window UI Components

This section elaborates on each UI Component.

![][Figure002]
{class="center-img"}

As can be seen above, the Panel is composed of the following sections:

 *	Presets  
	Built in presets: `Default`, `Classic Edge`, `Hair`, `Texture` and `Local Contrast`.  
	The `+` button saves the current settings as a user preset and the trash button deletes the selected one.
 *	Edge Enhancement
	*	Edge Radius Slider  
		Sets the size of the edges to be enhanced. `0` leaves the image unchanged. Small values (`1` to `5`) sharpen fine edges and hair, medium values (`8` to `15`) bring out texture and large values (`25` to `50`) boost local contrast. The range is `0` to `50`.
	*	Threshold Level Slider  
		Limits the amplification of faint or dark edges to control noise and avoid harsh contrast jumps. The range is `0` to `20`.
 *	Intensity Slider  
	Sets the overall intensity of the filter. The range is `0` to `100` (Default `75`).
 *	Edge Preserving Mode  
	When set to `ON` the *Edge Preserving* engine is used, which reduces halos around high contrast boundaries. It is ideal for larger radii and local contrast.  
	When set to `OFF` (Default) the classic mode is used: crisp sharpening for fine detail, hair and texture.
 *	Luminosity Mode  
	When set to `ON` the filter is applied on the *Luminosity* of the image only, so colors do not shift.  
	When set to `OFF` the filter is applied on each color channel.
 *	Panel State Elements - *Apply*, *Cancel* and *Preview*.  
	In case the `Live Preview` is disabled one must click on `Apply` to run the filter. The button *Cancel* sets the controls into their default values and restores the image. Holding `Alt` (`Option` on macOS) turns it into *Reset* which only resets the controls. The *Preview* button toggles between seeing the input image and the output image.
 *	Home Page, Options, User Guide and About Screen Link Buttons.  
	Home Page opens a browser with the Fixel Website, Options opens the Options Window (See below) of the Plug In, User Guide open a web browser with this address and the About icon opens a window with the version string of the Plug In.

The main feature of the Plug In is being able to truly enhance edges in a manner which can not be found anywhere else.  
Hence the user, at most time, will interact with the 2 upper sliders to adjust the Plug In effect to taste.  
Double clicking the label of a slider resets it to its default.

### Options Window Parameters

The options window is controlling the behavior of the Plug In.

![][Figure003]
{class="center-img"}

As can be seen above, the parameters are:

 *	Live Preview
	*	`ON` (Default) - The output image is updated with each interaction with the main panel window.  
		The update happens once a slider is released.
	*	`OFF` - The output image isn't updated automatically as above. In order to update the output image according to the Plug In's parameters one must click `Apply`.
 *	Layer Mode
	*	`Active Layer` (Default) - The Plug In will work on the current layer (Given it is a Bit Map / Rasterized Layer) of Photoshop and will adjust it according to parameters.
	*	`Stamp Visible` - The Plug In will create a new layer from the current view and will use it as input image.
 *	Luminosity Space - The color space which separates the luminosity of `RGB` images.
	*	`YCgCo` (Default).
	*	`Oklab` - Perceptual color space which preserves hues best.
 *	Theme - The colors of the panel. `Auto` follows the theme of Photoshop.
 *	Accent - `Red` or `Blue`.

The options are saved and kept between Photoshop sessions.

### Color Modes and the LAB Color Space

[Fixel EdgeHancer 4][98] supports `RGB` and Grayscale images in `8`, `16` and `32 Bit` Mode and `LAB` images in `8` and `16 Bit` Mode.  
In `LAB` images the luminosity is already separated from the color. Hence `Luminosity Mode` has a direct meaning:

 *	`ON` - Only the `L` channel is processed. The color channels, `a` and `b`, are untouched.
 *	`OFF` - All 3 channels are processed. Expect color shifts.


{{< note >}}On `LAB` documents keep `Luminosity Mode` set to `ON`.{{< /note >}}


## Using Fixel EdgeHancer 4

This section describe how to use [Fixel EdgeHancer 4][98].

### Workflow

[Fixel EdgeHancer 4][98] is designed to give the user the experience of classic Plug In yet within Photoshop main window.  
The recommended usage of Plug In is as following:

 *	Start a new session by launching the Panel.
 *	Interact and adjust its parameters (Move a slider or pick a preset).
 *	Pan & Zoom In / Out to evaluate result.
 *	Tweak parameters to adjust output to taste.
 *	Use `Preview` switch to compare output to input.
 *	Click `Apply` to keep the result or `Cancel` to discard it.

The preview is shown on a temporary locked layer. `Apply` leaves a single step in the History of Photoshop.  
In case there is an active selection, the effect is limited to it, including feathered edges.


{{< note >}}Changing the document or the selected layer cancels the preview. Closing or minimizing the panel does not, so use `Apply` or `Cancel`.{{< /note >}}


### Effect of Parameters

[Fixel EdgeHancer 4][98] has few parameters to adjust.  
This section will focus on the ability of [Fixel EdgeHancer 4][98] (Basically the whole [Fixel EdgeHancer][97] family) to enhance edges.  
[EdgeHancer][98] can target different sizes (*Radius*) of edges by adjusting its parameters.


![][Figure006]
{class="center-img" srcset="/news/images/FixelEdgeHancer3/FixelEdgeHancer3RadiusImage@2x.png 2x"}

In the above figure one could see 6 images where one is the *Original Image* and all the other are created by applying [Fixel EdgeHancer][97] with different *radius* as written.
As can be seen, the *radius* parameter allows targeting different size of edges to enhance.


![][Figure007]
{class="center-img" width="900" height="600"}

The above figure is displays the effect of the *Threshold Level* parameter.  
The *Threshold Level* parameter allows regulating the effect in order to prevent noise and artifact amplifications.  
As can be seen above, with higher regulation the over sharpened edged are regulated and the effect is limited on those.


![][Figure008]
{class="center-img" width="900" height="600"}

The above image displays the effect of the *Luminosity Mode* parameter.  
The *Luminosity Mode* toggles whether to run the effect on the Luminosity only (When set to `On`) or on each of the `RGB` channels (When set to `Off`).  
As can be seen above, When set to `Off` the result is more saturated yet with more color shift which is a balance to be chosen by the user.  
Pay attention that when set to `Off` it means the filter is running 3 times, which, trivially, takes more time.


![][Figure009]
{class="center-img" width="900" height="675"}

The above image displays the effect of the *Edge Preserving Mode* parameter.  
The *Edge Preserving Mode* toggles whether to use Edge Preserving algorithm (When set to `On`) or use the classic algorithm (When set to `Off`).  
As can be seen above, When set to `On` the **Halos** are almost completely eliminated. The result is more subtle.

### Tips & Tricks

There are some simple guidelines to keep in order to maximize the effectiveness of using [Fixel EdgeHancer 4][98]:

 *	The *Edge Radius* parameter should match the size of the edges one wants to enhance.
 *	By turning on the *Edge Preserving Mode* one could achieve more subtle effect.
 *	Raise the *Threshold Level* when the noise of the image gets amplified.
 *	In most cases one should set `Luminosity Mode` to `ON` for no color shift. When using high values one might want to set it to `OFF` in order to prevent reduction in saturation.


## Showcase

This section shows few images with *Before & After* animation. Under each image one could see the settings used to generate result.


![][Figure010]
{class="center-img" width="900" height="500"}

{{< callout type="info" >}}`Edge Radius = 3`, `Threshold Level = 0`, `Intensity Level = 90`, `Edge Preserving Mode = OFF`, `Luminosity Mode = ON`{{< /callout >}}


![][Figure011]
{class="center-img" width="900" height="600"}

{{< callout type="info" >}}`Edge Radius = 12`, `Threshold Level = 15`, `Intensity Level = 75`, `Edge Preserving Mode = OFF`, `Luminosity Mode = ON`{{< /callout >}}


![][Figure012]
{class="center-img" width="900" height="675"}

{{< callout type="info" >}}`Edge Radius = 2`, `Threshold Level = 0`, `Intensity Level = 100`, `Edge Preserving Mode = OFF`, `Luminosity Mode = OFF`{{< /callout >}}


### Users Showcase  
This section displays images created by users of [Fixel EdgeHancer][97].


{{< image-user src="https://i.imgur.com/x9xKkVA.jpg" alt="spotshow13235" style="width: 900px; height: 900px;" >}}Credit: [spotshow13235](https://flickr.com/photos/149616586@N06/26393322048/) by Ossst Dzesss{{< /image-user >}}


## Summary
[Fixel EdgeHancer 4][98] is the new generation of [Fixel EdgeHancer][97]. While [Fixel EdgeHancer 2][02] brought the concept of targeting edges specifically and [Fixel EdgeHancer 3][05] brought Edge Preserving Based & Halos Free Edge Enhancement, [Fixel EdgeHancer 4][98] makes it faster and ready for the new generation of Photoshop.  
It is intuitive and easy to use (Classic Plug In behavior within Photoshop *Main Window*) yet in utilizes state of the art algorithm which is proprietary to Fixel Algorithms after years of development.  

We hope you'll find it useful as well and hope to hear your feedback to get even better with the upcoming iterations.


## Resources
 *  [Fixel EdgeHancer 4 Product Page][98].
 *  [Fixel EdgeHancer 4 Installation Guide][03].
 *  [Fixel EdgeHancer 3 Product Page][05].

Key Words: [Fixel Algorithms][99], [Fixel][99], [Fixel EdgeHancer][98], [Image Enhancement][98], [Image Contrast][98], [Image Sharpening][98], [Detail Enhancement][98], [Contrast Enhancement][98], [Detail Boosting][98], [Edge Enhancement][98], [Edge Filter][98], [LAB][98], [Photoshop][99], [Plug In][99], [Photoshop Plug In][99].


[01]: /news/images/FixelEdgeHancer3/FixelEdgeHancer3Icon150px.png "Fixel EdgeHancer 4 Icon"
[02]: /products/edgehancer2 "Fixel EdgeHancer 2"
[03]: /support/fixel-edgehancer-4-installation-guide.html "Fixel EdgeHancer 4 Installation Guide"
[05]: /products/edgehancer3/ "Fixel EdgeHancer 3"
[97]: /products/edgehancer/ "Fixel EdgeHancer - Simple, Smart & Effective Edge Enhancer Filter - Adobe Photoshop Plug In"
[98]: /products/edgehancer4/ "Fixel EdgeHancer 4 - Simple, Smart & Effective Edge Enhancer Filter - Adobe Photoshop Plug In"
[99]: / "Fixel Algorithms"
[Figure001]: /news/images/FixelEdgeHancer4UserInterface001.svg "Figure 001 - Fixel EdgeHancer 4 User Interface"
[Figure002]: /products/edgehancer4/images/UserInterface.svg "Figure 002 - Fixel EdgeHancer 4 User Interface Sections"
[Figure003]: /news/images/FixelEdgeHancer4UserInterface002.svg "Figure 003 - Fixel EdgeHancer 4 User Interface (Options Window)"
[Figure006]: /news/images/FixelEdgeHancer3/FixelEdgeHancer3RadiusImage.png "Figure 006 - Demonstration of Different Radius"
[Figure007]: /news/images/FixelEdgeHancer3/FixelEdgeHancer3ThresholdImage.png "Figure 007 - Demonstration of Threshold Effect"
[Figure008]: /news/images/FixelEdgeHancer3/FixelEdgeHancer3LuminosityImage.png "Figure 008 - Demonstration of Luminosity Mode"
[Figure009]: /news/images/FixelEdgeHancer3/FixelEdgeHancer3EdgePreservingImage.png "Figure 009 - Demonstration of Edge Preserving Mode"
[Figure010]: /news/images/FixelEdgeHancer3/FixelEdgeHancer3ShowCase001.png "Figure 010 - Showcase Image"
[Figure011]: /news/images/FixelEdgeHancer3/FixelEdgeHancer3ShowCase002.png "Figure 011 - Showcase Image"
[Figure012]: /news/images/FixelEdgeHancer3/FixelEdgeHancer3ShowCase003.png "Figure 012 - Showcase Image"
