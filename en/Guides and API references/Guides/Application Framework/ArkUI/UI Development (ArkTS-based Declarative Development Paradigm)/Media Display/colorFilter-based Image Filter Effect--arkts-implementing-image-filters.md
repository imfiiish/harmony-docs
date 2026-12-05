---
title: "colorFilter-based Image Filter Effect"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-implementing-image-filters
fileName: arkts-implementing-image-filters
lang: en
section: "Guides and API references > Guides > Application Framework > ArkUI > UI Development (ArkTS-based Declarative Development Paradigm) > Media Display"
updated: "2026-12-02 11:51:01"
---
# colorFilter-based Image Filter Effect

#### Overview

In beauty app development, image processing and beautification features have become key elements for improving user experience. By adjusting color filters of original images with different parameters, you can create complex and diverse filter effects for beautifying images.

The ArkUI framework provides the [colorFilter](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-image#colorfilter9) attribute in the [Image](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-image) component, which is the core for implementing the image filter effect. It allows you to manipulate the color channels of pixels using a mathematical matrix or underlying graphics objects.

This topic describes how to use the [colorFilter](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-image#colorfilter9) attribute to implement common filter effects such as retro, color inversion, saturation enhancement, and skin whitening based on the original image. It also provides detailed explanations of the 4 x 5 RGBA conversion matrix and color filter usage modes of [colorFilter](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-image#colorfilter9), and offers optimization suggestions and FAQs.

#### How to Implement

The [colorFilter](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-image#colorfilter9) attribute is essentially a linear transformation of the RGBA channels of a pixel. This transformation is usually performed in the fragment shader stage of the rendering pipeline, and finally affects the color result of the rendering output. The ArkUI framework provides a 4 × 5 RGBA transformation matrix and color filter to implement this transformation.

The fragment shading stage of the rendering pipeline is a key step in computer graphics processing, which is responsible for calculating the final color of each pixel on the screen.

#### 4 × 5 RGBA Transformation Matrix

The color matrix is a common method in the industry. It is implemented by passing a 4 x 5 RGBA conversion matrix through [colorFilter](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-image#colorfilter9). This matrix is the core of implementing the image filter effect. Mathematically, this is a 4 × 5 two-dimensional matrix. However, in the ArkTS API implementation, the matrix needs to be expanded by row priority and encapsulated into a one-dimensional array (in **number[]** format) containing 20 values. The first five elements of the array correspond to the first row (R channel transformation) of the matrix, the next five elements correspond to the second row (G channel transformation), and so on.

**Mathematical semantics of the color matrix**

In graphics, a pixel consists of four channels: red, green, blue, and alpha (RGBA). The defined formula of the color transformation matrix is as follows:

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/0e/v3/hYQiz_I9S7ybG0k7d5DiiA/en-us_image_0000002828669017.png?HW-CC-KV=V1&HW-CC-Date=20261205T130419Z&HW-CC-Expire=31536000000&HW-CC-Sign=5240B68FE0E47379FFBC4F0359A4E87DFF77B83CA943B534EA1C93FD7FF96662)

Relevant parameters need to be set as follows:

- R, G, B, A: red, green, blue, and transparency components of the original pixel. The value range is [0, 255].
- R', G', B', A': color components after transformation. The value range is [0,255].
- mxy(0≤x≤3, 0≤y≤3): transformation coefficient between color channels.
- m04, m14, m24, m34: color offset (the actual offset value is obtained by multiplying the value by 255).

**Detailed analysis of color transformation matrix parameters**

To construct a desired filter effect, you need to understand the meaning of each position in the matrix.

| Row | Output Channel | Formulas |
| --- | --- | --- |
| **Row 0** | **Red (Red')** | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d9/v3/pPJBzMMjRDOCGrOuHmN3QA/en-us_image_0000002800269134.png?HW-CC-KV=V1&HW-CC-Date=20261205T130419Z&HW-CC-Expire=31536000000&HW-CC-Sign=22EC14D43B1F09E6C20A6D1E88A8B27C0C156AEE6E2B347036EB5A145ECD70DA) |
| **Row 1** | **Green (Green')** | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/21/v3/oYVZAgpgSGCrXzgmS2ob8Q/en-us_image_0000002800109196.png?HW-CC-KV=V1&HW-CC-Date=20261205T130419Z&HW-CC-Expire=31536000000&HW-CC-Sign=7020809C2CF16A7190746954AAA6A4E923FDF762C9E6FC8E5411B37CF3198533) |
| **Row 2** | **Blue (Blue')** | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9f/v3/B_EfPM_HQxSBUYCyXmcksA/en-us_image_0000002828549093.png?HW-CC-KV=V1&HW-CC-Date=20261205T130419Z&HW-CC-Expire=31536000000&HW-CC-Sign=1E55A28E4504F49E71855C044A193A852E9B6AF7356C0B3FFD97CFE2C7161487) |
| **Row 3** | **Transparency (Alpha')** | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/30/v3/XcIX3UK0SSmxXQzIncUcng/en-us_image_0000002828669019.png?HW-CC-KV=V1&HW-CC-Date=20261205T130419Z&HW-CC-Expire=31536000000&HW-CC-Sign=09CF4CEBDB0C0823DC4BFD8D37BE1D81EEB6BD666F9AA6A855CC929A0AC867B2) |

- **Diagonal elements (m00, m11, m22, m33)**: control the scaling of the corresponding channel. For example, **m00 = 1** indicates that the original red value is retained, and **m00 = 2** indicates that the red value is doubled.
  - = 1: The original color is retained.
  - 1: The channel is enhanced.
  - < 1: The channel is weakened.
  - = 0: The channel is completely removed.
  | Filter Effect | Removing the Red Channel (m00 = 0) | Weakening the Red Channel (m00 = 0.5) | Retaining the original color (m00 = 1) | Enhancing the Red Channel (m00 = 2) |
  | --- | --- | --- | --- | --- |
  | **Matrix Value** | [ 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 1, 0 ]; | [ 0.5, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 1, 0 ]; | [ 1, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 1, 0 ]; | [ 2, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 1, 0 ]; |
  | **Effect** | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/46/v3/v-OPliZLSxu2uT3ob0TYxg/en-us_image_0000002800269136.png?HW-CC-KV=V1&HW-CC-Date=20261205T130419Z&HW-CC-Expire=31536000000&HW-CC-Sign=FB7DFB042269D9F43C8705B0611D2284F75705E4F9E1675223CA4B7BBB5F4CB4) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1d/v3/eHGU2L_mSlS7arbmT-0CBA/en-us_image_0000002800109198.png?HW-CC-KV=V1&HW-CC-Date=20261205T130419Z&HW-CC-Expire=31536000000&HW-CC-Sign=5DA8914FB14B5762EE13BDB4C91D0F4A46AB879E66965688E1391531D5390622) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7b/v3/UjPsvn4ORaWRgRNSc6SiJw/en-us_image_0000002828549095.png?HW-CC-KV=V1&HW-CC-Date=20261205T130419Z&HW-CC-Expire=31536000000&HW-CC-Sign=17B2D8524C2EAEF1FDF718241E1079C2D511A4A85988C69C8F2002801E50F55C) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/90/v3/UBEVOx0jTpqp6moxHZAi-g/en-us_image_0000002828669021.png?HW-CC-KV=V1&HW-CC-Date=20261205T130419Z&HW-CC-Expire=31536000000&HW-CC-Sign=426E1BB523855F1ABCAD25C81FAC309971D94F453D800857F5FF3085061EBC4E) |
- **Non-diagonal elements**: control **channel mixing** to implement effects such as hue offset and desaturation. For example, if the value of m01 (green column) is set in the red row (Row 0), the green component of the source pixel is added to the output red channel, which is the basis for implementing the grayscale filter.
  - Positive value: increases the contribution of other channels to the current channel.
  - Negative value: implements reverse mixing.
  | Filter Effect | Original Image | Black and White Film (RGB is mixed by using the sensitivity of the human eye to green (BT.709 standard) to eliminate hue and retain only luminance.) | Red and Blue Reversal (Red objects become blue, and blue objects become red.) |
  | --- | --- | --- | --- |
  | **Matrix Value** | [ 1, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 1, 0 ]; | // Classic grayscale blending coefficients [ 0.213, 0.715, 0.072, 0, 0, // R' blends r, g, b 0.213, 0.715, 0.072, 0, 0, // G' blends r, g, b 0.213, 0.715, 0.072, 0, 0, // B' blends r, g, b 0, 0, 0, 1, 0 // A' (alpha channel) remains unchanged ]; | // R row reads B value, B row reads R value [ // R' = B (R channel takes the value of the blue channel entirely) 0, 0, 1, 0, 0, // G' = G (Green channel remains unchanged) 0, 1, 0, 0, 0, // B' = R (B channel takes the value of the red channel entirely) 1, 0, 0, 0, 0, // A' = A (Alpha channel remains unchanged) 0, 0, 0, 1, 0 ]; |
  | **Effect** | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e8/v3/A-bUKv8sRZKUvfxQoipZMQ/en-us_image_0000002800269138.png?HW-CC-KV=V1&HW-CC-Date=20261205T130419Z&HW-CC-Expire=31536000000&HW-CC-Sign=0AB9B4606FA513EE227947E1ECED69E018D1CD42B50A40E757C3351817C1E46C) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/24/v3/zBs2g-klSpC5QBO6p-Dxig/en-us_image_0000002800109200.png?HW-CC-KV=V1&HW-CC-Date=20261205T130419Z&HW-CC-Expire=31536000000&HW-CC-Sign=AF6C6E588662ED620E44B7A902FF8DA892D925866822494B44178F992129469D) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/15/v3/053ilPNLQrCaboTMG_JOqg/en-us_image_0000002828549097.png?HW-CC-KV=V1&HW-CC-Date=20261205T130419Z&HW-CC-Expire=31536000000&HW-CC-Sign=2F9B5B2B0E5956A65B09EEFEEB5C159CF7134740B67B1B8CFEEA984EF56780B8) |
- **Column 5 (mx4, 0≤x≤3)**: Controls the color offset, which is used for overall brightening, darkening, and hue shifting. In HarmonyOS, the value has been normalized, and its range is [0,1]. For example, value **1** in the color inversion filter example indicates 255/255 (complete offset).
  - The actual offset is the value multiplied by 255.
  | Filter Effect | Original Image | Adding a Fixed Value (for Example, 0.1) for All Channels to Enhance the Image Brightness and Produce a Whitish or Misty Effect | Enhancing the Red Channel and Properly Increasing the Green Channel to Simulate the Warm Yellow Filter Effect While Retaining the Original Image Structure |
  | --- | --- | --- | --- |
  | **Matrix value** | [ 1, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 1, 0 ]; | // Add 0.1 to each RGB channel (approximately 25.5 brightness value) [ 1, 0, 0, 0, 0.1, // R' = R + 25.5 0, 1, 0, 0, 0.1, // G' = G + 25.5 0, 0, 1, 0, 0.1, // B' = B + 25.5 0, 0, 0, 1, 0 ]; | // R increased by 0.2, G increased by 0.1, B unchanged [ 1, 0, 0, 0, 0.2, // Enhances red channel for warmer tone 0, 1, 0, 0, 0.1, // Subtle green enhancement creates orange-yellow balance 0, 0, 1, 0, 0, // Blue channel preserved as-is 0, 0, 0, 1, 0 ]; |
  | **Effect** | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1f/v3/R6VFPnQMTB6ozvTkUGgm2Q/en-us_image_0000002828669023.png?HW-CC-KV=V1&HW-CC-Date=20261205T130419Z&HW-CC-Expire=31536000000&HW-CC-Sign=E5A40DB0EFD3989EBFE0F433ED9C11D4FFF074C09C0478076B542ECE29D93CCB) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ff/v3/un4mSRmNS2C14tX0kGEr2Q/en-us_image_0000002800269140.png?HW-CC-KV=V1&HW-CC-Date=20261205T130419Z&HW-CC-Expire=31536000000&HW-CC-Sign=F56AC5254A250C4FB00E0076ABEBF07E7180B0B270632CEAF5297575EE69D5BB) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/97/v3/f86BArrgRg-jgOdzuyHEUw/en-us_image_0000002800109202.png?HW-CC-KV=V1&HW-CC-Date=20261205T130419Z&HW-CC-Expire=31536000000&HW-CC-Sign=8BCA7EE749DAB9E58E9151F87A7ECD5B91A7D5DD1668F4A1565592A4CBDECCAC) |

#### Color Filter

Since API version 12, ArkUI has opened up the color filter in the [@ohos.graphics.drawing](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-graphics-drawing) module (the [DrawingColorFilter](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-image#drawingcolorfilter12) API type, which is an alias of the [ColorFilter](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-graphics-drawing-colorfilter) type). Methods that use color filters as parameters implement filter creation in a more advanced, semantic, and simple way. You can specify the color value in ARGB format (see the following description) based on the filter effect to be implemented, and select the preset [BlendMode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-graphics-drawing-e#blendmode) blending mode to create a color filter, so as to implement color filter effects under different blending algorithms.

- API: static createBlendModeColorFilter(color: common2D.Color | number, mode: BlendMode) : ColorFilter
- Parameter semantics:
  - color: target color for blending (a color value of the unsigned integer or common2D.Color type in hexadecimal ARGB format).
  - mode: preset color blending mode algorithm. The common blending modes include but are not limited to the following:
    - BlendMode.SRC_IN: changes the icon color (transparency retained).
    - BlendMode.DST_OVER: draws the background color under the image.
    - BlendMode.MODULATE: multiplies the colors to darken or color the image.

In HarmonyOS development, ARGB and RGBA are two different color channel sequences.

- They are essentially the same: Both contain the red, green, blue, and alpha channels.
- Their usage scenarios are different in the following aspects:
  - ARGB is often used to represent colors in hexadecimal and common2D.Color formats (for example, #FFFF0000 and { alpha: 255, red: 255, green: 0, blue: 0 } both represent opaque red), which is a common format for color resources in HarmonyOS development.
  - RGBA is often used in CSS styles, SVG parsing, and API parameters (for example, rgba(r, g, b, a)). The color matrix calculation of the Image component in ArkUI depends on the normalized RGBA values.

#### Differences and Application Scenarios of the Color Transformation Matrix and Color Filter

| Dimension | Color Transformation Matrix | Color Filter (Using createBlendModeColorFilter) |
| --- | --- | --- |
| Core Principles | 4 × 5 transformation matrix linearly transforms the RGB/Alpha values of pixels. | The source image and target image are blended based on blending rules. |
| Scenario | It is suitable for fine parameter control (such as brightness and saturation) and special color transformation in image editing, which is flexible and controllable as well as supports linear transformation. | It is suitable for simple UI coloring, overlay, and masking scenarios. |

#### Filter Implementation

#### Displaying the Original Image and Initializing the Unit Matrix

In the filter list, the first option is usually the original image or no effect. In terms of technical implementation, the unit matrix is used to correspond to this option.

**Color transformation matrix definition:**

```
export const ORIGINAL_MATRIX: number[] = [
  1, 0, 0, 0, 0,
  0, 1, 0, 0, 0,
  0, 0, 1, 0, 0,
  0, 0, 0, 1, 0
];
```

**Principle analysis:**

This is a standard unit matrix. According to the matrix multiplication principle, it does not change any RGBA value of the pixel, thereby keeping the original image effect or resetting the image.

**The following figure shows the preview.**

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/73/v3/ET7lRkEGSMyLAsqrJVXKrg/en-us_image_0000002828549099.png?HW-CC-KV=V1&HW-CC-Date=20261205T130419Z&HW-CC-Expire=31536000000&HW-CC-Sign=92F3AA7B25ECE2C58FFD2BD1AB67324D4E41D1631379D63D8FF8217D81DB8321)

#### Implementing the Retro Grayscale Filter

**Color transformation matrix definition:**

```
const RETRO_COLOR_MATRIX: number[] = [
  0.213, 0.715, 0.072, 0, 0,
  0.213, 0.715, 0.072, 0, 0,
  0.213, 0.715, 0.072, 0, 0,
  0, 0, 0, 1, 0
];
```

**Principle analysis:**

- R, G, and B channels use the same weight coefficients (0.213, 0.715, and 0.072). These coefficients are standard grayscale transformation coefficients, which are derived from the luminance calculation formula in the ITU-R BT.709 international standard (HD video color space standard). The formula is as follows:
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ac/v3/LqIhhhcvRnyey9dq-E40eQ/en-us_image_0000002828669025.png?HW-CC-KV=V1&HW-CC-Date=20261205T130419Z&HW-CC-Expire=31536000000&HW-CC-Sign=226AD6CD5ADCE4D3FDF545AF96C0F863A0C46BB011169D9402C2787A570581F2)
  A grayscale image is a color image in which the red, green, and blue (RGB) values of each pixel are equal. Therefore, when **R' = G' = B'** is implemented using the transformation matrix, the hue of the image is lost, and only the luminance remains. Based on this principle, you can use the preceding grayscale value transformation formula to set R', G', and B' to L to implement the retro grayscale filter effect.
- Each channel is based on the same luminance value, so that a monochrome grayscale effect is generated.
- When the retro effect is implemented, the value of the fourth row remains unchanged to retain the transparency of the original image.

The following uses a pure color image as an example to describe how to implement the grayscale filter.

Assume that the RGBA color value of the original image is rgba(255, 255, 0, 255), that is, the original [R, G, B, A]. The color transformation matrix is **RETRO_COLOR_MATRIX** defined above.

According to the defined formula, the following can be calculated:

R' = 0.213 × 255 + 0.715 × 255 + 0.072 × 0 + 0 × 255 + 0 × 255 = 236.64 (red),

G' = 0.213 × 255 + 0.715 × 255 + 0.072 × 0 + 0 × 255 + 0 × 255 = 236.64 (green),

B' = 0.213 × 255 + 0.715 × 255 + 0.072 × 0 + 0 × 255 + 0 × 255 = 236.64 (blue),

A' = 0 × 255 + 0 × 255 + 0 × 0 + 1 × 255 + 0 × 255 = 255 (transparency).

The transformed pixel color component (rounded) is rgba(237, 237, 237, 255).

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/89/v3/GarvSiBHTA6X4VI_bBSmIw/en-us_image_0000002800269142.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T130419Z&HW-CC-Expire=31536000000&HW-CC-Sign=3A0CF7EE90E0EFBBC5FD98DBFB386F2D8D14E685610D5D265E4CBF4829A4AC31)

**The following figure shows the preview.**

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4c/v3/WuACLeXYSIm7Tl0hnR5LjQ/en-us_image_0000002800109204.png?HW-CC-KV=V1&HW-CC-Date=20261205T130419Z&HW-CC-Expire=31536000000&HW-CC-Sign=E25FBE64499E7DBE498590205EE7BC021CE4E3786CEC360C2224F327A48C3B95)

#### Implementing the Color Inversion Filter

**Color transformation matrix definition:**

```
const REVERSE_COLOR_MATRIX: number[] = [
  -1, 0, 0, 0, 1,
  0, -1, 0, 0, 1,
  0, 0, -1, 0, 1,
  0, 0, 0, 1, 0
];
```

**Principle analysis:**

- The coefficient of each color channel is -1, implementing color inversion.
- The offset of the fifth column is 1 (that is, 255), which compensates for the negative value to ensure that the result is within the range of [0, 255].
- Mathematical formula: New color = 255 – Original color, implementing color inversion.

**Final effect**

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f8/v3/3AHTIfKeT-mOZwFbHgu0HA/en-us_image_0000002828549101.png?HW-CC-KV=V1&HW-CC-Date=20261205T130419Z&HW-CC-Expire=31536000000&HW-CC-Sign=0DE6BCB96384423F309D76B96D44B5C88CCD0BB3F9933643BA0C66CFD67D8843)

#### Implementing the Saturation Enhancement Filter

**Color transformation matrix definition:**

```
const ENHANCE_COLOR_MATRIX: number[] = [
  1.63, -0.5723, -0.0577, 0, 0,
  -0.17, 1.2277, -0.0577, 0, 0,
  -0.17, -0.5723, 1.7423, 0, 0,
  0, 0, 0, 1, 0
];
```

**Principle analysis:**

- The diagonal elements (1.63, 1.2277, and 1.7423) increase to enhance the color strength of each channel.
- The negative values of non-diagonal elements reduce interference from other channels, making the color more pure.
- Overall effect: The saturation increases by about 1.8 times, making the color more vivid.

Description of diagonal values:

- **Core algorithm**: Based on the linear interpolation principle, weighted mixing is performed between the grayscale image and the original image. The formula is as follows:
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/eb/v3/GhuS_zekQ5y8vPBZpu1mRg/en-us_image_0000002828669027.png?HW-CC-KV=V1&HW-CC-Date=20261205T130419Z&HW-CC-Expire=31536000000&HW-CC-Sign=4BAC3200C95168D1E629FB329781C22A3C1594CBC0808198BB2517C7ABEADEAD)
  S indicates the saturation coefficient. In this example, S ≈ 1.8, which means that the saturation is increased by about 80%. Gray indicates the luminance value of a pixel. It is calculated based on the luminance calculation formula in the ITU-R BT.709 international criterion (high definition video color space criterion). For details about the formula, see the principle analysis in the section [Implementing the Retro Grayscale Filter](#implementing-the-retro-grayscale-filter).
- Coefficient derivation: The main diagonal element (1.63) of the red channel is used as an example.
  - Formula expansion:
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2c/v3/9L3Dzm8QTFaHxjW2XQuT9w/en-us_image_0000002800269144.png?HW-CC-KV=V1&HW-CC-Date=20261205T130419Z&HW-CC-Expire=31536000000&HW-CC-Sign=FEA46BD597F962B5C3CB6414672048001281AB7E35B300C3AC47C788E85FCEE4)
  - Combined coefficient:
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/bc/v3/_65j-nNyREy4EJh5IRBaEA/en-us_image_0000002800109206.png?HW-CC-KV=V1&HW-CC-Date=20261205T130419Z&HW-CC-Expire=31536000000&HW-CC-Sign=00D9CD3F84BCCE0A4280433D20BA9E99CF32F79C0E2172765A232BB585EDFD8F)
- Effect: The matrix calculated by the formula retains the luminance information of the image and significantly enhances the differences between the R, G, and B channels, achieving a bright and transparent color effect.

**The following figure shows the preview.**

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d1/v3/oNNU0FShSLOyI2YJvg-Jbw/en-us_image_0000002828549103.png?HW-CC-KV=V1&HW-CC-Date=20261205T130419Z&HW-CC-Expire=31536000000&HW-CC-Sign=A0A7A89C0D1E2008FD9226B0785664D24F60F2D3E4B8428F0E0947A0E9244BAF)

#### Implementing the Whitening Filter

**Color filter definition:**

```
const WHITENING_COLOR_CONFIG: common2D.Color = {
  alpha: 30,
  red: 255,
  green: 255,
  blue: 255
};

const WHITENING_COLOR_FILTER =
  drawing.ColorFilter.createBlendModeColorFilter(WHITENING_COLOR_CONFIG, drawing.BlendMode.PLUS);
```

**Principle analysis:**

- Use createBlendModeColorFilter to create a blending mode filter.
- The color is set to white with a low alpha (alpha = 30/255 ≈ 12%).
- The BlendMode.PLUS blending mode is used to overlay white on the original image.
- The overall image is brightened, making the skin tone fairer while retaining the details.

**The following figure shows the preview.**

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/44/v3/KOijrIFqTNKT-36MEWJn0w/en-us_image_0000002828669029.png?HW-CC-KV=V1&HW-CC-Date=20261205T130419Z&HW-CC-Expire=31536000000&HW-CC-Sign=32114486034056379AB614C40E56CE8D4CBCC792FA023637F7432973D52314BB)

#### How to Develop

1. Define a filter data structure.
  Define the image filter option API for easy management and extension.
  ```
  export interface FilterOption {
    label: string;
    value: string;
    filter: ColorFilter | number[];
  }
  ```
2. Initialize the filter configuration.
  Define filter matrices and filter option lists in the component.
  - For details about the filter matrix definition, see [Filter Implementation](#filter-implementation).
  - A filter option list is defined as follows:
    ```
    export const FILTER_OPTIONS: FilterOption[] = [
      { label: 'Original', value: 'original', filter: ORIGINAL_MATRIX },
      { label: 'Retro', value: 'retro', filter: RETRO_COLOR_MATRIX },
      { label: 'Invert', value: 'invert', filter: REVERSE_COLOR_MATRIX },
      { label: 'Enhance', value: 'enhance', filter: ENHANCE_COLOR_MATRIX },
      { label: 'Whiten', value: 'whitening', filter: WHITENING_COLOR_FILTER }
    ];
    ```
3. Initialize the filter state.
  Initialize the filter state of each image in the component lifecycle.
  ```
  aboutToAppear(): void {
    this.imageFilterTags = new Array<string>(CAROUSEL_DATA_SOURCE.length).fill('original');
  }
  ```
4. Apply a filter to an image.
  Use [colorFilter](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-image#colorfilter9) to apply the filter effect to the image component. This step is the core implementation.
  ```
  Image(imgRes)
    .width('100%')
    .height('100%')
    .objectFit(ImageFit.Contain)
    .borderRadius(16)
    .colorFilter(this.getFilterByTag(this.imageFilterTags[index]))
  ```
  For carousel image display, different images are switched and each image needs to be set with a filter. Therefore, you need to obtain the filter object based on the filter tag recorded for each image. The key auxiliary method is as follows:
  ```
  private getFilterByTag(tag: string): ColorFilter | number[] {
    const option = FILTER_OPTIONS.find(opt => opt.value === tag);
    return option ? option.filter : ORIGINAL_MATRIX;
  }
  ```

#### FAQs

#### Why Does colorFilter Not Take Effect for SVG Images?

**Symptom**

**colorFilter** functions properly for PNG and JPG images, but does not take effect for SVG images.

**Possible Cause**

This is related to the API version and SVG internal structure.

- In API version 11 and earlier versions, the SVG image source does not support colorFilter.
- In API version 12 and later versions, DrawingColorFilter is supported, but it takes effect only when the stroke attribute is set for the SVG image.
- In API version 21 or later, colorFilter takes effect on the entire SVG image only when supportSvg2(true) is set.

**Solution**

If you want to change the color of an SVG image in an earlier version, you are advised to convert the SVG image to a PNG or PixelMap image and then apply [colorFilter](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-image#colorfilter9) to it, or use the [fillColor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-image#fillcolor) attribute. (This attribute is applicable to monochrome icons. The image source must contain the parameter configuration of the **fill** attribute, and the value of the **fill** attribute cannot be **none**.)

#### Why Does renderMode Not Take Effect After colorFilter Is Set?

**Symptom**

The [renderMode: ImageRenderMode.Template](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-image#imagerendermode) attribute was originally set to color the icon black. However, the [colorFilter](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-image#colorfilter9) attribute was used to add a filter, causing the template effect to disappear and the color to be displayed abnormally.

**Possible Cause**

The system specifications are not followed. According to the system specifications, when the [colorFilter](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-image#colorfilter9) attribute is set, the [renderMode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-image#rendermode) attribute setting does not take effect.

**Solution**

Do not use [colorFilter](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-image#colorfilter9) and [renderMode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-image#rendermode) attributes at the same time. If you need to color the image, use the [colorFilter](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-image#colorfilter9) to simulate the template mode (that is, ignore the pixel color of the original image and retain only the alpha channel, and color the entire image with the target color). For example, to color the image red, the corresponding monochrome color matrix is as follows:

```
[
  0, 0, 0, 0, 1,
  0, 0, 0, 0, 0,
  0, 0, 0, 0, 0,
  0, 0, 0, 1, 0
]
```

#### Sample Code

- Image Filter Effect Based on colorFilter
