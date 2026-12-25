---
title: Fixel Detailizer 4 - Multi Scale, Edge Preserving & Halos Free Sharpening
date: 2026-12-22
author: Fixel Algorithms
slug: fixel-detailizer-4
---
Our newest product, [Fixel Detailizer 4][98] is [Fixel][99]'s new generation of Multi Scale Details Enhancer.  
It brings Detailizer to the new generation of Photoshop with a new engine and a new User Interface.

<!--more-->


# Fixel Detailizer 4 - Multi Scale, Edge Preserving & Halos Free Sharpening

## Introduction

Our newest product, [Fixel Detailizer 4][98] is [Fixel][99]'s new generation of Multi Scale Details Enhancer.  
It brings Detailizer to the new generation of Photoshop with a new engine and a new User Interface.

What's new compared to [Fixel Detailizer 3][02]:

 *	Support for the New Generation of Photoshop  
	Works with Photoshop 2027 (Version 28).
 *	Faster Execution  
	The image processing runs on our own, fully independent, library.
 *	New User Interface  
	The panel was rebuilt using Adobe UXP.
 *	Modern Luminosity Spaces  
	`Luminosity Mode` works in `YCgCo` (Default) or `Oklab`.

Currently [Detailizer 4][98] supports only Windows.

[Detailizer 4][98] main features are:

 *	Multi Scale Details Boosting  
	[Detailizer 4][98] works in a Multi Scale manner. Namely it analyzes the image in different scales.  
	Namely one tool to handle small, medium and large details.
 *	Edge Preserving Halos Free Sharpening  
	One of the artifacts of sharpening is Halos. Well, no more. [Detailizer 4][98] can sharpen without creating any artifact.
 *	5 Bands / Scales to Set Details Amplification and Enhancement Level  
	The user can set the amplification level of each detail scale as easy as setting amplification level for different bands in *Hi-Fi Equalizer*.
 *	Intuitive & User Friendly  
	Built in presets, saving your own presets, Live Preview and a single Undo step for `Apply`.
 *	32 Bit Internal Processing  
	All the *Math* is done in `32 Bit` precision to avoid clipping, quantization and histogram distortions effects.
 *	`8`, `16` and `32 Bit` Mode Support  
	The filter supports `8`, `16` and `32 Bit` Mode (RGB & Grayscale) including support for HDR Photography. Lab documents are supported in `8` and `16 Bit`.
 *	Selections Support  
	An active selection limits the effect, including feathered edges.

## The Panel

![Fixel Detailizer 4 User Interface][01]
{class="center-img"}

The `Presets` list has a few starting points: `Default`, `Subtle Crisp`, `Portrait`, `Landscape Structure`, `Micro Texture` and `Pseudo-HDR`.  
Once you find the settings you like, save them as your own preset.

The `Options` window sets the behavior of the panel:

 *	`Live Preview` - Show the result on the canvas while working.
 *	`Layer Mode` - Process the `Active Layer` or create a new layer from all visible layers (`Stamp Visible`).
 *	`Luminosity Space` - `YCgCo` or `Oklab`. `Oklab` is perceptual and preserves hues best.
 *	`Theme` and `Accent` - The looks of the panel.

## Edge Preserving Sharpening

Classic sharpeners, such as Unsharp Mask and High Pass, are built upon blurring filters which mix pixel values from both sides of an edge. The result is Halos.  
Detailizer uses our own *Global Edge Preserving Smoothing Filter*, so bright gets brighter and dark gets darker with no artifact.

We wrote about it in detail, with illustrations, in the [Fixel Detailizer 3 post][03].

## Multi Scale Sharpening

When we say Multi Scale Sharpening, we mean looking on the image at different resolutions / scales.  
Each slider of the `Contrast` section controls one of those scales, from fine texture (`Small`) to large structures (`Large`).

![Fixel Detailizer Multi Scale][Figure001]
{class="center-img"}

## Summary

[Fixel Detailizer 4][98] keeps what made [Fixel Detailizer 3][02] great - Edge Preserving Based & Halos Free Sharpening, and makes it faster and ready for the new generation of Photoshop.

We hope you'll find it useful and hope to hear your feedback to get even better with the upcoming iterations.


## Resources
 *  [Fixel Detailizer 4 Product Page][98].
 *  [Fixel Algorithms Support Page][04].

Key Words: [Fixel Algorithms][99], [Fixel][99], [Fixel Detailizer][98], [Image Enhancement][98], [Image Contrast][98], [Image Sharpening][98], [Detail Enhancement][98], [Contrast Enhancement][98], [Detail Boosting][98], [Multi Scale][98], [Multi Frequency][98], [Photoshop][99], [Plug In][99], [Photoshop Plug In][99], [UXP][99].


[01]: /products/detailizer4/images/UserInterface.svg "Fixel Detailizer 4 User Interface"
[02]: /products/detailizer3/ "Fixel Detailizer 3"
[03]: /news/2019/11/fixel-detailizer-3/ "Fixel Detailizer 3 - Multi Scale, Edge Preserving & Halos Free Sharpening"
[04]: /support/fixel-algorithms-support-detailizer4.html "Fixel Algorithms Support"
[98]: https://fixelalgorithms.co/products/detailizer4/ "Fixel Detailizer 4 - Multi Frequency / Scale Halos Free Details Booster - Adobe Photoshop Plug In"
[99]: https://fixelalgorithms.co "Fixel Algorithms"
[Figure001]: /news/images/FixelDetailizerScales004.png "Fixel Detailizer Multi Scale"
