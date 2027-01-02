---
title: Fixel Zone Selector 3 - User Guide
date: 2026-12-31
author: Fixel Algorithms
hidden: true
beforeafter: true
slug: fixel-zone-selector-3-user-guide
tags: [Zone Selector, Luminosity Masks, User Guide]
---
![Fixel Zone Selector 3 - Simple, Smart & Effective Zone System Luminosity Masks Generator Plug In for Adobe Photoshop][01]

<!--more-->

# Fixel Zone Selector 3 - Simple, Smart & Effective Zone System Luminosity Masks Generator - User Guide

## Introduction

[Fixel Zone Selector 3][98] is a Luminosity Mask generator. It is implemented as a Plug In with the highest quality and accuracy in mind.  
The user experience was designed to mimic Ansel Adams's Zone System by dividing the tonal range into 11 zones. The user is able to generate a mask by any combination of the zones.  

[Fixel Zone Selector 3][98] is the 3rd generation of the [Fixel Zone Selector][97] family.  
This version adds the following features:

 *	Support for the New Generation of Photoshop  
	The panel is built on *Adobe Photoshop*'s UXP technology.  
	It can be used as a side panel with the image always available for peaking, zooming and panning.
 *	Mask Feathering  
	The `Feather` slider smooths the edges of the mask.
 *	Selectable Kernel Type  
	Smooth (Gaussian) zones or accurate (Linear) zones.
 *	Modern Luminosity Spaces  
	The `Lum` and `Sat` sources work in `YCgCo` (Default) or `Oklab`.
 *	`LAB` Color Space Support  
	On `LAB` documents the `L`, `a` and `b` channels are the sources of the mask.
 *	Live Histogram  
	The histogram of the source, with the range used by `Auto Tone`, is shown behind the curve of the mask.
 *	Presets  
	Built in presets and saving your own ones.

This user guide presents [Fixel Zone Selector 3][98] to the user with simple guidelines on how to use properly to achieve optimal results.


{{< note >}}Fixel Zone Selector 3 requires Adobe Photoshop 2027 (Version 28) on Windows (64 Bit) or macOS (14 and above). The CPU must be Apple Silicon (M1 and above) or an Intel / AMD CPU with `AVX2` support. For Photoshop CC2017 → CC2021 the user should use [Fixel Zone Selector 2](</products/zoneselector2/> "Fixel Zone Selector 2").{{< /note >}}


## Installation
The installation is done by the Creative Cloud desktop application.  
Please follow the following steps:

 *	Verify *Adobe Photoshop* is not running.
 *	Unzip the `ZIP` file downloaded on purchase.
 *	*Double Click* on `Fixel Zone Selector 3 PS.ccx` and follow instructions.  
	The user may be asked for *Administrator* privileges in order to install the Plug In.
 *	Start *Adobe Photoshop* and launch the UI by going `Plugins -> Fixel Zone Selector 3 PS` (See below).

If any issue arises, please refer to [Fixel Zone Selector 3 Installation Guide][03].

## Fixel Zone Selector 3 UI

This section will show [Fixel Zone Selector 3][98] User Interface (UI) and how to use it.

### Launching Zone Selector 3 User Interface (Panel)

In order to launch the panel the user should:

 *	Open Photoshop.
 *	In Photoshop menu click on `Plugins -> Fixel Zone Selector 3 PS`.

Once done, the Zone Selector 3 UI will present itself:

![][Figure001]
{class="center-img"}

The panel allows the user to interact with the image while adjusting its parameters as it was any other native *Panel* of *Photoshop*.  
Namely you can zoom in, zoom out and do panning while interacting with the panel.

### Main Window UI Components

This section elaborates on each UI Component.

![][Figure002]
{class="center-img"}

As can be seen above, the Panel is composed of the following sections:

 *	Presets  
	Built in presets: `Default`, `Shadows`, `Midtones`, `Highlights`, `Shadows + Highlights`, `Shadows + Midtones` and `Midtones + Highlights`.  
	The `+` button saves the current settings as a user preset and the trash button deletes the selected one.
 *	Zones
	*	Curve & Histogram  
		Shows the response of the mask over the zones. During a preview it also shows the histogram of the source and, with `Auto Tone`, the range of the image.
	*	11 Zone Buttons  
		Each button sets whether to include or exclude the specific tonal range zone in the output mask, from pure black (`0`) through middle gray (`V`) to pure white (`X`).
	*	Quick Shapes  
		6 one click tonal ranges. `Invert` toggles all 11 zones.
 *	Mask
	*	Source  
		Sets the source channel of the mask. On `RGB` images: `Lum`, `R`, `G`, `B` or `Sat` (Saturation). On `LAB` images: `L`, `a` or `b`. On Grayscale images only `Lum` is available.
	*	Contrast  
		Controls the roll off of the mask. Positive values sharpen the transitions between zones, negative values soften them. The range is `-50` to `50` (Default `0`).
	*	Feather  
		Blurs the mask to smooth its edges. The range is `0` to `30` pixels (Default `0`).
 *	Auto Tone  
	When set to `ON` (Default) the range of the source is stretched so the 11 zones span the actual tonal range of the image.
 *	View Mode  
	`Composite` shows the image with its mask applied. `Mask` shows the mask itself.
 *	Panel State Elements - *Apply*, *Cancel* and *Preview*.  
	`Apply` keeps the mask. `Cancel` sets the controls into their default values and restores the document. Holding `Alt` (`Option` on macOS) turns it into *Reset* which only resets the controls. The *Preview* button toggles the mask in order to compare the result to the image.
 *	Home Page, Options, User Guide and About Screen Link Buttons.  
	Home Page opens a browser with the Fixel Website, Options opens the Options Window (See below) of the Plug In, User Guide open a web browser with this address and the About icon opens a window with the version string of the Plug In.

Double clicking the label of a slider resets it to its default.  
The main feature of the Plug In is being able to include or exclude tonal ranges (Zones) from the output.  
While most Luminosity Masks Actions / Panels just automates Photoshop procedure [Fixel Zone Selector 3][98]'s algorithm is implemented by a proprietary Plug In. It is not constrained by the limitations of Photoshop's tools as described in [Luminosity Mask - How Does It (Really) Work?][04] and [Luminosity Mask Done Right!][05] posts.  
Hence the user, at most time, will easily achieve the results with the highest quality in the industry.

### Options Window Parameters

The options window is controlling the behavior of the Plug In.

![][Figure003]
{class="center-img"}

As can be seen above, the parameters are:

 *	Live Preview
	*	`ON` (Default) - The mask of the layer is updated with each interaction with the main panel window.
	*	`OFF` - Nothing is changed until one clicks `Apply`. No histogram is shown.
 *	Kernel Type - The shape of each zone.
	*	`Smooth (Gaussian)` (Default) - Smooth bell shaped roll off, as in [Fixel Zone Selector 2][02].
	*	`Accurate (Linear)` - Linear zones with exact peaks, where adjacent zones sum to 1.
 *	Luminosity Space - The color space of the `Lum` and `Sat` sources.
	*	`YCgCo` (Default).
	*	`Oklab` - Perceptual color space.
 *	Theme - The colors of the panel. `Auto` follows the theme of Photoshop.
 *	Accent - `Red` or `Blue`.

The options and the user presets are saved and kept between Photoshop sessions.

## Using Fixel Zone Selector 3

This section describe how to use [Fixel Zone Selector 3][98].

### Workflow

The recommended usage of Plug In is as following:

 *	Launch the Panel and select the layer to work on.
 *	Click a zone, a quick shape or pick a preset. This starts a preview.
 *	Adjust the `Source`, `Contrast` and `Feather` parameters to taste.
 *	Toggle between `Composite` / `Mask` modes to evaluate result.
 *	Click `Apply` to keep the mask or `Cancel` to discard it.

The mask is written into the *Layer Mask* of the selected layer (Added if needed). `Apply` leaves a single step in the History of Photoshop.  
The generated mask depends on the type of the layer:

 *	Pixel Layer - The layer is the source of the mask. A locked `Background` layer is converted into a normal layer.
 *	Clipped Adjustment Layer - The layer it is clipped to is the source.
 *	Adjustment Layer - The visible image below it is the source.

In case there is an active selection, the mask is limited to it, including feathered edges.


{{< note >}}Switching to another document or layer cancels the preview. Closing or minimizing the panel does not, so use `Apply` or `Cancel`.{{< /note >}}


### Color Modes

[Fixel Zone Selector 3][98] supports `RGB` and Grayscale images in `8`, `16` and `32 Bit` Mode and `LAB` images in `8` and `16 Bit` Mode.


### Effect of Parameters

[Fixel Zone Selector 3][98] has few parameters to adjust with the main ones being the selection of zones.  
This section will focus on the different values of the main parameter of [Fixel Zone Selector 3][98].  
[Fixel Zone Selector 3][98] can generate different masks targeting different tonal ranges quite easily.


![][Figure006]
{class="center-img" width="900" height="600"}

In the above figure one could see 7 images: The big one as the input and 6 small ones represent the 6 tonal ranges ordered as in the top left corner.
As can be seen, the quick shapes indeed generate the expected mask. The masks are very smooth yet selective.

{{< carousel id="ContrastImage" width="800px" interval="false"
    base="/news/images/FixelZoneSelector2"
    images="FixelZoneSelectorContrastImage001.png|FixelZoneSelectorContrastImage002.png|FixelZoneSelectorContrastImage003.png|FixelZoneSelectorContrastImage004.png|FixelZoneSelectorContrastImage005.png"
    captions_p="Green Channel, Very Soft|Green Channel, Soft|Green Channel, Neutral|Green Channel, Focused|Green Channel, Very Focused" >}}

The above image carousel shows the effect of the parameter `Contrast`. The parameter can be used to change how harsh the transition between included tonal range to those which are excluded.  
The higher the contrast the sharper the transition. Intuitive way to think about it is how focused one wants the mask to be.

{{< carousel id="ChannelsImage" width="800px" interval="false"
    base="/news/images/FixelZoneSelector2"
    images="FixelZoneSelectorChannelsImage001.png|FixelZoneSelectorChannelsImage002.png|FixelZoneSelectorChannelsImage003.png"
    captions_p="Shadows|Midtones|Highlights" >}}

The above image carousel shows the effect of the parameter `Source`. In each image one could see the different channels of `RGB` for different tonal ranges - Shadows, Midtones and Highlights.  
In many cases working on different channels can generate the perfect selection as we add color information to the tonal range.
As one could see, in some cases the tool can even generate interesting grayscale look (*High Key*).


### Tips & Tricks

There are some simple guidelines to keep in order to maximize the effectiveness when using [Fixel Zone Selector 3][98]:

 *	Start with the given presets and add or remove specific zones as needed.
 *	Explore different channels as sometimes the information is in the color and not only in the Luminosity.
 *	Use the `Contrast` and `Feather` parameters as the final step to tweak the output mask.


## Showcase

This section shows few images with different parameters applied on them.

{{< carousel id="ShowCase001" width="900px" interval="false"
    base="/news/images/FixelZoneSelector2"
    images="ShowCase001Image001.png|ShowCase001Image002.png|ShowCase001Image003.png|ShowCase001Image004.png|ShowCase001Image005.png|ShowCase001Image006.png|ShowCase001Image007.png"
    captions_p="Input Image|Shadows|Midtones|Highlights|Shadows & Highlights|Shadows & Midtones|Highlights & Midtones" >}}

In the above show case (Click on Left / Right to scroll the images) one could see the results of each 6 tonal ranges.  
The image is fairly complicated with high dynamic range to show the quality and accuracy of [Fixel Zone Selector 3][98].


{{< before-after before="/news/images/FixelZoneSelector2/ShowCase002Image001.png" after="/news/images/FixelZoneSelector2/ShowCase002Image002.png" width="900" height="600" >}}


{{< callout type="info" >}}`Preset - Midtones + Highlights`, `Source = R`, `Contrast = -50`, `Auto Tone = ON`{{< /callout >}}


![][Figure007]
{class="center-img" width="900" height="600"}

{{< callout type="info" >}}`Preset - Shadows`, `Source = B`, `Contrast = -25`, `Auto Tone = ON`{{< /callout >}}


## Summary
[Fixel Zone Selector 3][98] is a different kind of a Luminosity Mask generator. It prioritizes the accuracy and quality of the mask with the simplest user experience in order to be effective. The idea is a tool that does one thing but does it very well.  
[Fixel Zone Selector 3][98] utilizes state of the art algorithm which is proprietary to Fixel Algorithms. It builds on [Fixel Zone Selector 2][02] and makes it ready for the new generation of Photoshop with feathering, a live histogram and your own presets.  

We hope you'll find it useful as well and hope to hear your feedback to get even better with the upcoming iterations.


## Resources
 *  [Fixel Zone Selector 3 Product Page][98].
 *  [Fixel Zone Selector 3 Installation Guide][03].
 *  [Fixel Zone Selector 2 Product Page][02].

Key Words: [Fixel Algorithms][99], [Fixel][99], [Fixel Zone Selector][98], [Image Enhancement][98], [Luminosity Mask][98], [Saturation Mask][98], [Tonal Range Selection][98], [Zone System][98], [LAB][98], [Photoshop][99], [Plug In][99], [Photoshop Plug In][99].


[01]: /news/images/FixelZoneSelector2/FixelZoneSelector2Icon150px.png "Fixel Zone Selector 3 Icon"
[02]: /products/zoneselector2/ "Fixel Zone Selector 2"
[03]: /support/fixel-zone-selector-3-installation-guide.html "Fixel Zone Selector 3 Installation Guide"
[04]: /news/2018/03/luminosity-mask-001/index.html "Luminosity Mask - How Does It (Really) Work?"
[05]: /news/2018/11/luminosity-mask-002/index.html "Luminosity Mask Done Right!"
[97]: /products/zoneselector/ "Fixel Zone Selector - Zone System Luminosity Masks - Adobe Photoshop Plug In"
[98]: /products/zoneselector3/ "Fixel Zone Selector 3 - Zone System Luminosity Masks - Adobe Photoshop Plug In"
[99]: / "Fixel Algorithms"
[Figure001]: /news/images/FixelZoneSelector3UserInterface001.svg "Figure 001 - Fixel Zone Selector 3 User Interface"
[Figure002]: /products/zoneselector3/images/UserInterface.svg "Figure 002 - Fixel Zone Selector 3 User Interface Sections"
[Figure003]: /news/images/FixelZoneSelector3UserInterface002.svg "Figure 003 - Fixel Zone Selector 3 User Interface (Options Window)"
[Figure006]: /news/images/FixelZoneSelector2/FixelZoneSelectorPresets.png "Figure 006 - Demonstration of Different Zones"
[Figure007]: /news/images/FixelZoneSelector2/ShowCase003.png "Figure 007 - Demonstration of Threshold Effect"
