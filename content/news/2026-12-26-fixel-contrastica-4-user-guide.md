---
title: Fixel Contrastica 4 - User Guide
date: 2026-12-26
author: Fixel Algorithms
hidden: true
slug: fixel-contrastica-4-user-guide
tags: [Contrastica, Contrast, User Guide]
---
![Fixel Contrastica 4 Smart and Simple Local and Global Contrast Intensifier Plug In for Adobe Photoshop][01]

<!--more-->

# Fixel Contrastica 4 - Smart and Simple Local and Global Contrast Intensifier - User Guide

## Introduction

[Fixel Contrastica 4][98] is all about local and global contrast. If you want to intensify the local and global contrast in an intuitive and effective manner this is the Plug In you need.

[Fixel Contrastica 4][98] is the 4th generation of the [Fixel Contrastica][97] family.  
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

This user guide presents [Fixel Contrastica 4][98] to the user with simple guidelines on how to use properly to achieve optimal results.


{{< note >}}Fixel Contrastica 4 requires Adobe Photoshop 2027 (Version 28) on Windows (64 Bit) or macOS (14 and above). The CPU must be Apple Silicon (M1 and above) or an Intel / AMD CPU with `AVX2` support. For Photoshop CC2017 → CC2021 the user should use [Fixel Contrastica 3](</products/contrastica3/> "Fixel Contrastica 3").{{< /note >}}


## Installation
The installation is done by the Creative Cloud desktop application.  
Please follow the following steps:

 *	Verify *Adobe Photoshop* is not running.
 *	Unzip the `ZIP` file downloaded on purchase.
 *	*Double Click* on `Fixel Contrastica 4 PS.ccx` and follow instructions.  
	The user may be asked for *Administrator* privileges in order to install the Plug In.
 *	Start *Adobe Photoshop* and launch the UI by going `Plugins -> Fixel Contrastica 4 PS` (See below).

If any issue arises, please refer to [Fixel Contrastica 4 Installation Guide][03].

## Fixel Contrastica 4 UI

This section will show [Fixel Contrastica 4][98] User Interface (UI) and how to use it.

### Launching Contrastica 4 User Interface (Panel)

In order to launch the panel the user should:

 *	Open Photoshop.
 *	In Photoshop menu click on `Plugins -> Fixel Contrastica 4 PS`.

Once done, the Contrastica 4 UI will present itself:

![][Figure001]
{class="center-img"}

The UI enable simple and intuitive operation of the local & global contrast intensification process.  
The panel allows the user to interact with the image while adjusting its parameters as it was any other native *Panel* of *Photoshop*.  
Namely you can zoom in, zoom out and do panning while interacting with the panel.

### Main Window UI Components

This section elaborates on each UI Component.

![][Figure002]
{class="center-img"}

As can be seen above, the Panel is composed of the following sections:

 *	Presets  
	Built in presets: `Default`, `Classic Pop`, `Subtle Clarity`, `Portrait Soft`, `Dramatic Punch` and `Shadow Depth`.  
	The `+` button saves the current settings as a user preset and the trash button deletes the selected one.
 *	Local Contrast
	*	Resolution Drop Down Menu  
		Sets the *Local Contrast* effect according to the image resolution, from `Standard Definition (480p)` (Default) to `Ultra High Definition (8K)`. User should experience with different values to see the different effect.
	*	Level Slider  
		Sets the local contrast enhancement level. Higher values means stronger effect. The range is `0` to `500`.
	*	Regularization Slider  
		Sets the regularization level of the local contrast effect. Basically controls the *Edge Preserving* engine. Lower values follow the edges closely, hence *Halos* are suppressed. Higher values means local contrast is more pronounced. The range is `0` to `255`.
 *	Global Contrast
	*	Level Slider  
		Sets the global contrast level. Higher values means stronger global contrast effect. The range is `0` to `100`.
	*	Balance Slider  
		Shifts the global contrast towards the *Shadows* (Negative) or the *Highlights* (Positive). `0` centers it on the *Midtones*. The range is `-50` to `50`.
 *	Intensity Slider  
	Sets the overall intensity of the filter. The range is `0` to `100`.
 *	High Quality Mode  
	When set to `ON` the local contrast uses a *Gaussian* kernel: smoother and isotropic, with a wider effective scale which changes the look. When set to `OFF` (Default) it uses a faster box kernel.
 *	Luminosity Mode  
	When set to `ON` the filter is applied on the *Luminosity* of the image only, so colors do not shift.  
	When set to `OFF` the filter is applied on each color channel.
 *	Panel State Elements - *Apply*, *Cancel* and *Preview*.  
	In case the `Live Preview` is disabled one must click on `Apply` to run the filter. The button *Cancel* sets the controls into their default values and restores the image. Holding `Alt` (`Option` on macOS) turns it into *Reset* which only resets the controls. The *Preview* button toggles between seeing the input image and the output image.
 *	Home Page, Options, User Guide and About Screen Link Buttons.  
	Home Page opens a browser with the Fixel Website, Options opens the Options Window (See below) of the Plug In, User Guide open a web browser with this address and the About icon opens a window with the version string of the Plug In.

The main feature of the Plug In is applying Local & Global Contrast in effective and intuitive way while controlling the details size and the shadows and highlights balance.  
Hence the user, at most time, will interact with the 2 *Level* sliders to adjust the Plug In effect to taste.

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

[Fixel Contrastica 4][98] supports `RGB` and Grayscale images in `8`, `16` and `32 Bit` Mode and `LAB` images in `8` and `16 Bit` Mode.  
In `LAB` images the luminosity is already separated from the color. Hence `Luminosity Mode` has a direct meaning:

 *	`ON` - Only the `L` channel is processed. The color channels, `a` and `b`, are untouched.
 *	`OFF` - All 3 channels are processed. Expect color shifts: the saturation changes and a `Global Contrast Balance` other than `0` tints neutral grays.


{{< note >}}On `LAB` documents keep `Luminosity Mode` set to `ON`.{{< /note >}}


## Using Fixel Contrastica 4

This section describe how to use [Fixel Contrastica 4][98].

### Workflow

[Fixel Contrastica 4][98] is designed to give the user the experience of classic Plug In yet within Photoshop main window.  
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

[Fixel Contrastica 4][98] has few parameters to adjust in order to achieve the desired result.  
This section will focus on the effect of [Fixel Contrastica 4][98]'s parameters to enhance local and global contrast.  


[Contrastica][97] has few settings to handle different Local Contrast resolutions by the *resolution* parameter.


![][Figure006]
{class="center-img" width="900" height="900"}

In the above figure one could see animation of 6 images where one is the *Original Image* and all the other are created by applying [Fixel Contrastica][97] with different *resolution* settings.
As can be seen, the *resolution* parameter create different local contrast effect for different values.


![][Figure007]
{class="center-img" width="900" height="850"}

The above figure displays the effect of the *Local Contrast Level* parameter.  
The *Local Contrast Level* parameter sets the contrast level amplification level.  
As can be seen above, the higher the value the more the local contrast pop is pronounced.


![][Figure008]
{class="center-img" width="900" height="600"}

The above image displays the effect of the *Luminosity Mode* parameter.  
The *Luminosity Mode* toggles whether to run the effect on the Luminosity only (When set to `On`) or on each of the `RGB` channels (When set to `Off`).  
As can be seen above, When set to `Off` the result is more saturated yet with more color shift which is a balance to be chosen by the user.  
Pay attention that when set to `Off` it means the filter is running 3 times (*Red Channel*, *Green Channel* and *Blue Channel*), which, trivially, takes more time.


### Tips & Tricks

There are some simple guidelines to keep in order to maximize the effectiveness of using [Fixel Contrastica 4][98]:

 *	Don't strict the *Resolution* parameter to the image size. Experiment with it for different results and local contrast enhancement.
 *	Lower the *Local Contrast Regularization* for more subtle effect and reduced *halos*.
 *	Experiment with the *Global Contrast Balance* parameter. It can be used for subtle brightening or darkening of the image.
 *	In most cases one should set `Luminosity Mode` to `ON` for no color shift. When using high values one might want to set it to `OFF` in order to prevent reduction in saturation.


## Showcase

This section shows few images with *Before & After* animation. Under each image one could see the settings used to generate result.


![][Figure010]
{class="center-img" width="900" height="600"}

{{< callout type="info" >}}`Resolution = Full High Definition (1080p)`, `Local Contrast Level = 200`, `Local Contrast Regularization = 120`, `Global Contrast Level = 25`, `Global Contrast Balance = 5`, `Intensity Level = 85`, `High Quality Mode = ON`, `Luminosity Mode = ON`{{< /callout >}}


![][Figure011]
{class="center-img" width="900" height="600"}

{{< callout type="info" >}}`Resolution = Full High Definition (1080p)`, `Local Contrast Level = 250`, `Local Contrast Regularization = 60`, `Global Contrast Level = 20`, `Global Contrast Balance = 3`, `Intensity Level = 100`, `High Quality Mode = OFF`, `Luminosity Mode = OFF`{{< /callout >}}


![][Figure012]
{class="center-img" width="900" height="600"}

{{< callout type="info" >}}`Resolution = High Definition (720p)`, `Local Contrast Level = 225`, `Local Contrast Regularization = 60`, `Global Contrast Level = 20`, `Global Contrast Balance = 3`, `Intensity Level = 90`, `High Quality Mode = OFF`, `Luminosity Mode = OFF`{{< /callout >}}


### Users Showcase  
This section displays images created by users of [Fixel Contrastica][97].


{{< image-user src="https://i.imgur.com/n0aQP99.jpg" alt="Pink Flower Field" style="width: 900px; height: 600;" >}}Credit: [Pink Flower Field](https://www.pexels.com/photo/beautiful-bloom-blooming-blossom-414083/) by Pixabay{{< /image-user >}}


## Summary
[Fixel Contrastica 4][98] is the new generation of [Fixel Contrastica][97]. While [Fixel Contrastica 2][02] brought the concept of enhancing both local & global contrast in a single tool to the market and [Fixel Contrastica 3][05] brought Edge Preserving Based & Halos Free enhancement, [Fixel Contrastica 4][98] makes it faster and ready for the new generation of Photoshop.  
It is intuitive and easy to use (Classic Plug In behavior within Photoshop *Main Window*) yet in utilizes state of the art algorithm which is proprietary to Fixel Algorithms after years of development.  

We hope you'll find it useful as well and hope to hear your feedback to get even better with the upcoming iterations.


## Resources
 *  [Fixel Contrastica 4 Product Page][98].
 *  [Fixel Contrastica 4 Installation Guide][03].
 *  [Fixel Contrastica 3 Product Page][05].

Key Words: [Fixel Algorithms][99], [Fixel][99], [Fixel Contrastica][98], [Image Enhancement][98], [Image Contrast][98], [Image Sharpening][98], [Detail Enhancement][98], [Contrast Enhancement][98], [Detail Boosting][98], [Local Contrast][98], [Global Contrast][98], [Contrast Filter][98], [LAB][98], [Photoshop][99], [Plug In][99], [Photoshop Plug In][99].


[01]: /news/images/FixelContrastica3/FixelContrastica3Icon150px.png "Fixel Contrastica 4 Icon"
[02]: /products/contrastica2 "Fixel Contrastica 2"
[03]: /support/fixel-contrastica-4-installation-guide.html "Fixel Contrastica 4 Installation Guide"
[05]: /products/contrastica3/ "Fixel Contrastica 3"
[97]: /products/contrastica/ "Fixel Contrastica - Smart and Simple Local and Global Contrast Intensifier - Adobe Photoshop Plug In"
[98]: /products/contrastica4/ "Fixel Contrastica 4 - Smart and Simple Local and Global Contrast Intensifier - Adobe Photoshop Plug In"
[99]: / "Fixel Algorithms"
[Figure001]: /news/images/FixelContrastica4UserInterface001.svg "Figure 001 - Fixel Contrastica 4 User Interface"
[Figure002]: /products/contrastica4/images/UserInterface.svg "Figure 002 - Fixel Contrastica 4 User Interface Sections"
[Figure003]: /news/images/FixelContrastica4UserInterface002.svg "Figure 003 - Fixel Contrastica 4 User Interface (Options Window)"
[Figure006]: /news/images/FixelContrastica3/FixelContrastica3ResolutionImage.png "Figure 006 - Demonstration of Different Resolutions Effect"
[Figure007]: /news/images/FixelContrastica3/FixelContrastica3LocalContrastLevelImage.png "Figure 007 - Demonstration of Local Contrast Level Effect"
[Figure008]: /news/images/FixelContrastica3/FixelContrastica3LuminosityImage.png "Figure 008 - Demonstration of Luminosity Mode"
[Figure010]: /news/images/FixelContrastica3/FixelContrastica3ShowCase001.png "Figure 010 - Showcase Image"
[Figure011]: /news/images/FixelContrastica3/FixelContrastica3ShowCase002.png "Figure 011 - Showcase Image"
[Figure012]: /news/images/FixelContrastica3/FixelContrastica3ShowCase003.png "Figure 012 - Showcase Image"
