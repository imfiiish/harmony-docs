---
title: "image"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-service-widget-basic-image
fileName: js-service-widget-basic-image
lang: en
section: "Guides and API references > API references > Application Framework > ArkUI > JavaScript Components > JavaScript Service Widget UI Components > Basic Components"
updated: "2026-12-02 12:00:01"
---
# image

The **<image>** component is used to render and display images.

The initial APIs of this module are supported since API version 8. Updates will be marked with a superscript to indicate their earliest API version.

#### Child Components

Not supported.

#### Attributes

In addition to the [universal attributes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-service-widget-common-attributes), the following attributes are supported.

| Name | Type | Default Value | Mandatory | Description |
| --- | --- | --- | --- | --- |
| src | string | - | No | Image path. - The local path is supported. Supported formats are as follows: PNG, JPG, BMP, SVG, and GIF. - The path to the in-memory image is also supported in the format of **memory://**. **NOTE** To display an online image, download it and then access it with its in-memory path. Do not use URLs. |
| alt | string | - | No | Placeholder image displayed during image loading. |

#### Styles

In addition to the [universal styles](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-service-widget-common-styles), the following styles are supported.

| Name | Type | Default Value | Mandatory | Description |
| --- | --- | --- | --- | --- |
| object-fit | string | cover | No | Image scale type. For details about available values, see **object-fit**. This style is not supported for SVG images. |
| match-text-direction | boolean | false | No | Whether image orientation changes with the text direction. This style is not supported for SVG images. The default value is **false**, indicating that image orientation does not change with the text direction. |
| fit-original-size | boolean | false | No | Whether the [<image>](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-service-widget-basic-image) component adapts to the image source size when its width and height are not set. If this style is set to **true**, **object-fit** will not take effect. This style is not supported for SVG images. The default value is **false**, indicating that the [<image>](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-service-widget-basic-image) component does not adapt to the image source size when its width and height are not set. |

**Table 1** object-fit

| Type | Description |
| --- | --- |
| cover | The image is scaled with its aspect ratio retained for both sides to be greater than or equal to the display boundaries and displayed in the middle. |
| contain | The image is scaled with the aspect ratio retained for the image to be completely displayed within the display boundaries and displayed in the middle. |
| fill | The image is scaled to fill the display area, and its aspect ratio is not retained. |
| none | The image is displayed in the middle with its aspect ratio and size retained. |
| scale-down | The image is displayed in the middle with its aspect ratio retained. The size is equal to or smaller than the original size. |

When using SVG image resources:

- It is recommended that the width and height of the image component be set. Otherwise, the SVG resource will not be drawn when the width or height of the parent component is infinite.
- If the width and height are not specified in the SVG description, the SVG will fill the image component area.
- If the width and height are specified in the SVG description, the effect of the width and height of the image component itself is as follows:
  - If the width and height of the image component itself are smaller than those in the SVG, the SVG will be cropped, and only the upper left part will be displayed.
  - If the width and height of the image component itself are greater than those in the SVG, the SVG will be placed in the upper left corner of the image component, and the rest of the image component will be blank.

#### Events

| Name | Parameter | Description |
| --- | --- | --- |
| click | - | Triggered when the component is clicked. |
| complete | - | Triggered when an image is successfully loaded. |
| error | - | Triggered when an exception occurs during image loading. |

#### Example

```
<!-- xxx.hml -->
<stack class="content">
    <image src="/common/bg3.jpg" class="img"></image>
</stack>
```

```
/* xxx.css */
.img{
  object-fit: contain
}
```

**4 x 4 widget**

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f0/v3/1ENwMLGBRD2c4FGHjw_Q3w/en-us_image_0000002828551783.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T130537Z&HW-CC-Expire=31536000000&HW-CC-Sign=57E61749569C598EE74C46F453E65F70072B135A71E55DB1BC1B4AC33417F23E)
