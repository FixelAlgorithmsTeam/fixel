---
title: Fixel Detailizer 4 - User Guide
date: 2026-12-25
author: Fixel Algorithms
hidden: true
slug: fixel-detailizer-4-user-guide
tags: [Detailizer, Sharpening, User Guide]
---
![Fixel Detailizer 4 Multi Scale Detail Booster Adobe Photoshop Plug In][01]

<!--more-->

# Fixel Detailizer 4 - Multi Scale Detail Booster Adobe Photoshop Plug In - User Guide

## Introduction

[Fixel Detailizer 4][98] is the 4th generation of the [Fixel Detailizer][97] family.  
This version adds the following features:

 *	Support for the New Generation of Photoshop  
	The panel is built on *Adobe Photoshop*'s UXP technology.  
	It can be used as a side panel with the image always available for peaking, zooming and panning.
 *	Faster Execution  
	The image processing runs on our own, fully independent, library.
 *	`LAB` Color Space Support  
	Besides `RGB` and Grayscale, the Plug In works on `LAB` documents.
 *	Modern Luminosity Spaces  
	`Luminosity Mode` works in `YCgCo` (Default) or `Oklab`.
 *	Presets  
	Built in presets and saving your own ones.

This user guide presents [Fixel Detailizer 4][98] to the user with simple guidelines on how to use properly to achieve optimal results.


{{< note >}}Fixel Detailizer 4 requires Adobe Photoshop 2027 (Version 28) on Windows (64 Bit) or macOS (14 and above). The CPU must be Apple Silicon (M1 and above) or an Intel / AMD CPU with `AVX2` support. For Photoshop CC2017 → CC2021 the user should use [Fixel Detailizer 3](</products/detailizer3/> "Fixel Detailizer 3").{{< /note >}}


## Installation
The installation is done by the Creative Cloud desktop application.  
Please follow the following steps:

 *	Verify *Adobe Photoshop* is not running.
 *	Unzip the `ZIP` file downloaded on purchase.
 *	*Double Click* on `Fixel Detailizer 4 PS.ccx` and follow instructions.  
	The user may be asked for *Administrator* privileges in order to install the Plug In.
 *	Start *Adobe Photoshop* and launch the UI by going `Plugins -> Fixel Detailizer 4 PS` (See below).

If any issue arises, please refer to [Fixel Detailizer 4 Installation Guide][03].

## Fixel Detailizer 4 UI

This section will show [Fixel Detailizer 4][98] User Interface (UI) and how to use it.

### Launching Detailizer 4 User Interface (Panel)

In order to launch the panel the user should:

 *	Open Photoshop.
 *	In Photoshop menu click on `Plugins -> Fixel Detailizer 4 PS`.

Once done, the Detailizer 4 UI will present itself:

![][Figure001]
{class="center-img"}

The UI enable simple and intuitive operation of the sharpening process.  
The panel allows the user to interact with the image while adjusting its parameters as it was any other native *Panel* of *Photoshop*.  
Namely you can zoom in, zoom out and do panning while interacting with the panel.

### Main Window UI Components

This section elaborates on each UI Component.

![][Figure002]
{class="center-img"}

As can be seen above, the Panel is composed of the following sections:

 *	Presets  
	Built in presets: `Default`, `Subtle Crisp`, `Portrait`, `Landscape Structure`, `Micro Texture` and `Pseudo-HDR`.  
	The `+` button saves the current settings as a user preset and the trash button deletes the selected one.
 *	Plug In Parameters
	*	5 Bands Detail Boosting Sliders.  
		Each slider boost / enhance details of different scale (Size). The range is `0` to `250`.
	*	Intensity Slider.  
		Sets the overall intensity of the filter. The range is `0` to `100`.
	*	Luminosity Mode.  
		When set to `ON` the filter is applied on the *Luminosity* of the image only, so colors do not shift.  
		When set to `OFF` the filter is applied on each color channel.
 *	Panel State Elements - *Apply*, *Cancel* and *Preview*.  
	In case the `Live Preview` is disabled one must click on `Apply` to run the filter. The button *Cancel* sets the sliders into their default values and restores the image. Holding `Alt` (`Option` on macOS) turns it into *Reset* which only resets the sliders. The *Preview* button toggles between seeing the input image and the output image.
 *	Home Page, Options, User Guide and About Screen Link Buttons.  
	Home Page opens a browser with the Fixel Website, Options opens the Options Window (See below) of the Plug In, User Guide open a web browser with this address and the About icon opens a window with the version string of the Plug In.

The main feature of the Plug In is being able to boost details at different scales.  
Hence the user, at most time, will interact with the 5 upper sliders to adjust the Plug In effect to taste.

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

[Fixel Detailizer 4][98] supports `RGB` and Grayscale images in `8`, `16` and `32 Bit` Mode and `LAB` images in `8` and `16 Bit` Mode.  
In `LAB` images the luminosity is already separated from the color. Hence `Luminosity Mode` has a direct meaning:

 *	`ON` - Only the `L` channel is processed. The color channels, `a` and `b`, are untouched.
 *	`OFF` - All 3 channels are processed. Boosting the `a` and `b` channels also boosts the color contrast.


## Using Fixel Detailizer 4

This section describe how to use [Fixel Detailizer 4][98].

### Workflow

[Fixel Detailizer 4][98] is designed to give the user the experience of classic Plug In yet within Photoshop main window.  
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

[Fixel Detailizer 4][98] has few parameters to adjust.  
This section will focus on the ability of [Fixel Detailizer 4][98] (Basically the whole [Fixel Detailizer][97] family) to adjust different scales of details.  
The design was built to imitate *Hi-Fi Equalizer*. Just like equalizer can target different frequencies, [Detailizer][97] can target different scales (Which are equivalent of Frequencies in *Image Processing*).


![][Figure006]
{class="center-img" srcset="/news/images/FixelDetailizer3/FixelDetailizer3SclaesImage001@2x.png 2x"}

In the above figure one could 6 images where one is the *Original Image* and all the other are created by applying sharpening on single scale: Small, Medium Small, Medium, Medium Large, Large.  
As can be seen, each scale has different effect on the image and targets different size of details.


![][Figure007]
{class="center-img" width="900" height="500"}

The above figure is another example how could one use different scales to enhance different features in the image.  
As can be seen, even when pushed to extreme the Halos are almost non to exist.


![][Figure008]
{class="center-img" width="900" height="600"}

The above image displays another style of images where the scales approach works really well.  
The important advantage of [Fixel Detailizer][97] in this context is the minimal amount of artifact although the sharpening is applied with extreme intensity.

### Comparing to Unsharp Mask (USM) - Halos Free Sharpening

As stated above, [Fixel Detailizer][97] can create much less artifacts than classic sharpeners.  
This section compares [Fixel Detailizer][97] to *Photoshop*'s *Unsharp Mask* (USM).


![][Figure009]
{class="center-img" width="900" height="300"}

The figure above shows the *Original Image*, Image sharpened with *Unsharp Mask* (USM) with `Amount = 250` and `Radius = 15` using Luminosity Blend Mode and [Fixel Detailizer][97] with `Medium = 250` with `Luminosity Mode = ON`.  
As could one see above, [Fixel Detailizer][97] yields much less artifacts and *Halos*.  
For instance, have a look at the orange petals at the bottom left of the USM Image, the color is brighter due to [Light Halos][04] while there is no such effect on the [Fixel Detailizer][97] image.  
Looking at the drops all over the flower one could see both [dark and light Halos][04] on the USM image while no apparent *Halos* on [Fixel Detailizer][97] image.  
Of course in the above case values were exaggerated to show the point. Though if someone is after *Pseudo HDR Look* one could see the effectiveness of [Fixel Detailizer][97] which creates more natural and artifact & Halos free image.

### Tips & Tricks

There are some simple guidelines to keep in order to maximize the effectiveness of using [Fixel Detailizer 4][98]:

 *	Make sure that the sum of the Boosting Slider doesn't go above ~400. This will ensure limited level of artifacts and halos.
 *	Usually you can push small details boosting level to higher values without any issues.
 *	Intense boosting of Large Details can be used for *Pseudo HDR* effect with much less halos and more natural result then using *HiRaHiAm Sharpening* (High Radius, High Amplitude in USM).
 *	In most cases one should set `Luminosity Mode` to `ON` for no color shift. When using high values one might want to set it to `OFF` in order to prevent reduction in saturation.


## Showcase

This section shows few images with *Before & After* animation. Under each image one could see the settings used to generate result.


![][Figure010]
{class="center-img" width="900" height="600"}

{{< callout type="info" >}}`Small = 100`, `Medium Small = 35`, `Medium = 50`, `Medium Large = 95`, `Large = 50`, `Intensity Level = 75`, `Luminosity Mode = OFF`{{< /callout >}}


![][Figure011]
{class="center-img" width="900" height="600"}

{{< callout type="info" >}}`Small = 100`, `Medium Small = 250`, `Medium = 160`, `Medium Large = 40`, `Large = 130`, `Intensity Level = 50`, `Luminosity Mode = ON`{{< /callout >}}


![][Figure012]
{class="center-img" width="900" height="600"}

{{< callout type="info" >}}`Small = 50`, `Medium Small = 50`, `Medium = 150`, `Medium Large = 100`, `Large = 50`, `Intensity Level = 80`, `Luminosity Mode = OFF`{{< /callout >}}


### Users Showcase  
This section displays images created by users of [Fixel Detailizer][97].


{{< image-user src="https://i.imgur.com/0s8kLb7.png" alt="Jane" style="width: 800px; height: 711px;" >}}Credit: [Jane](https://www.flickr.com/photos/151740882@N05/47029584231) by Mireille Lannoo{{< /image-user >}}


{{< image-user src="https://i.imgur.com/ggvQmZq.png" alt="911 Memorial Lights September 11, 2020, New York City" style="width: 600px; height: 800px;" >}}Credit: [Memorial Lights](https://ndawards.net/winners-gallery/nd-awards-2020/professional/buildings/hm/12392/) September 11, 2020, New York City by [Bob Graham Jr.](https://www.philadelphiaarchitecturalphotography.com/){{< /image-user >}}


## Summary
[Fixel Detailizer 4][98] is the new generation of [Fixel Detailizer][97]. While [Fixel Detailizer 2][02] brought the Multi Scale / Frequency to the market surpassing any classic sharpening tool (*High Pass Sharpening*, *Unsharp Mask*, *Smart Sharpen*) and [Fixel Detailizer 3][05] brought Edge Preserving Based & Halos Free Sharpening, [Fixel Detailizer 4][98] makes it faster and ready for the new generation of Photoshop.  
It is intuitive and easy to use (Classic Plug In behavior within Photoshop *Main Window*) yet in utilizes state of the art algorithm which is proprietary to Fixel Algorithms after years of development.  

We hope you'll find it useful as well and hope to hear your feedback to get even better with the upcoming iterations.


## Resources
 *  [Fixel Detailizer 4 Product Page][98].
 *  [Fixel Detailizer 4 Installation Guide][03].
 *  [Fixel Detailizer 3 Product Page][05].
 *  [Davide Barranca's Video on *Dark and Light Halos*][04] ([DoubleUSM Plug In][06]).

Key Words: [Fixel Algorithms][99], [Fixel][99], [Fixel Detailizer][98], [Image Enhancement][98], [Image Contrast][98], [Image Sharpening][98], [Detail Enhancement][98], [Contrast Enhancement][98], [Detail Boosting][98], [Multi Scale][98], [Multi Frequency][98], [LAB][98], [Photoshop][99], [Plug In][99], [Photoshop Plug In][99].


[01]: /news/images/FixelDetailizer2Icon150px.png "Fixel Detailizer 4 Icon"
[02]: /products/detailizer2 "Fixel Detailizer 2"
[03]: /support/fixel-detailizer-4-installation-guide.html "Fixel Detailizer 4 Installation Guide"
[04]: https://www.youtube.com/watch?v=G-sO5rKc2B0 "DoubleUSM 2 Video - Dark and Light Halos"
[05]: /products/detailizer3/ "Fixel Detailizer 3"
[06]: https://cc-extensions.com/products/doubleusm/ "DoubleUSM 2 Product Page"
[97]: /products/detailizer/ "Fixel Detailizer - Multi Frequency / Scale Details Booster - Adobe Photoshop Plug In"
[98]: /products/detailizer4/ "Fixel Detailizer 4 - Multi Frequency / Scale Halos Free Details Booster - Adobe Photoshop Plug In"
[99]: / "Fixel Algorithms"
[Figure001]: /news/images/FixelDetailizer4UserInterface001.svg "Figure 001 - Fixel Detailizer 4 User Interface"
[Figure002]: /products/detailizer4/images/UserInterface.svg "Figure 002 - Fixel Detailizer 4 User Interface Sections"
[Figure003]: /news/images/FixelDetailizer4UserInterface002.svg "Figure 003 - Fixel Detailizer 4 User Interface (Options Window)"
[Figure006]: /news/images/FixelDetailizer3/FixelDetailizer3SclaesImage001.png "Figure 006 - Demonstration of Different Scales"
[Figure007]: /news/images/FixelDetailizer3/FixelDetailizer3SclaesImage002.png "Figure 007 - Demonstration of Different Scales"
[Figure008]: /news/images/FixelDetailizer3/FixelDetailizer3SclaesImage003.png "Figure 008 - Demonstration of Different Scales"
[Figure009]: /news/images/FixelDetailizer3/FixelDetailizer3USMCompare.png "Figure 009 - Detailizer vs USM (Halos Comparison)"
[Figure010]: /news/images/FixelDetailizer3/FixelDetailizer3ShowCase001.png "Figure 010 - Showcase Image"
[Figure011]: /news/images/FixelDetailizer3/FixelDetailizer3ShowCase002.png "Figure 011 - Showcase Image"
[Figure012]: /news/images/FixelDetailizer3/FixelDetailizer3ShowCase003.png "Figure 012 - Showcase Image"
