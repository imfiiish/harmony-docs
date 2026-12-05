---
title: "image"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-components-basic-image
fileName: js-components-basic-image
lang: en
section: "Guides and API references > API references > Application Framework > ArkUI > JavaScript Components > JavaScript-compatible Web-like Development Paradigm (ArkUI.Full) > Basic Components"
updated: "2026-12-02 11:59:52"
---
# image

This component is supported since API version 4. Updates will be marked with a superscript to indicate their earliest API version.

The **<image>** component is used to render and display images.

#### Child Components

Not supported

#### Attributes

In addition to the [universal attributes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-components-common-attributes), the following attributes are supported.

| Name | Type | Default Value | Mandatory | Description |
| --- | --- | --- | --- | --- |
| src | string | - | No | Image path, which supports local paths. The supported image formats include PNG, JPG, BMP, SVG, and GIF. - The Base64 string6+ is supported in the following format: data:image/[png \| jpeg \| bmp \| webp];base64, [base64 data], where **[base64 data]** is a Base64 string. - The path prefix of **dataability://** is supported, which allows access to the image path provided by the Data ability.6+ |
| alt | string | - | No | Alternative information for the image, which is displayed during image loading. |

#### Styles

In addition to the [universal styles](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-components-common-styles), the following styles are supported.

| Name | Type | Default Value | Mandatory | Description |
| --- | --- | --- | --- | --- |
| object-fit | string | cover | No | Image scale type. This style is not supported for SVG images. For details about available values, see **object-fit**. |
| match-text-direction | boolean | false | No | Whether the image orientation changes with the text direction. This style is not supported for SVG images. Default value: **false**, indicating that the image orientation does not change with the text direction. |
| fit-original-size | boolean | false | No | Whether the [image](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-components-basic-image) component adapts to the image source size when its width and height are not set. If this style is set to **true**, **object-fit** will not take effect. This style is not supported for SVG images. The default value is **false**, indicating that the [image](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-components-basic-image) component does not adapt to the image source when its width and height are not set. |
| object-position7+ | string | 0px 0px | No | Position where the image is displayed within the component. There are two setting types: 1. Pixel, in px. For example, **15px 15px** represents the positions moved along the x axis and y axis, respectively. 2. Character. The options are as follows: - **left**: the image is displayed on the left of the component. - **top**: the image is displayed at the top of the component. - **right**: the image is displayed on the right of the component. - **bottom**: the image is displayed at the bottom of the component. |

**Table 1** object-fit

| Type | Description |
| --- | --- |
| cover | The image is scaled with its aspect ratio retained for both sides to be greater than or equal to the display boundaries and displayed in the middle. |
| contain | The image is scaled with the aspect ratio retained for the image to be completely displayed within the display boundaries and displayed in the middle. |
| fill | The image is scaled to fill the display area, and its aspect ratio is not retained. |
| none | The image is displayed in the middle with its aspect ratio and size retained. |
| scale-down | The image is displayed in the middle with its aspect ratio retained. The size is equal to or smaller than the original size. |

When using an SVG image, note that:

- The SVG image will not be drawn if the length or width of the **<image>** component is infinity.
- If the image length and width are not specified in the SVG description, the SVG image fills the **<image>** component area.
- If the image length and width are specified in the SVG description, the following rules are adopted to decide the final display effect:

1. If the **<image>** component is too small to afford the SVG image, the SVG image is cropped and only its upper left part is displayed in the component.
2. If the **<image>** component is big enough to afford the SVG image, this SVG image is displayed in the upper left corner of the component.

- For SVG images, only the following tags are included in the supported list: svg, rect, circle, ellipse, path, line, polyline, polygon, animate, animateMotion, and animateTransform.

#### Events

In addition to the [universal events](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-components-common-events), the following events are supported.

| Name | Parameter | Description |
| --- | --- | --- |
| complete | { width: width, height: height } | Triggered when an image is successfully loaded. The loaded image size is returned. |
| error | { width: width, height: height } | Triggered when an exception occurs during image loading. In this case, the width and height are **0**. |

#### Methods

The [universal methods](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-components-common-methods) are supported.

#### Example

```
<!-- xxx.hml -->
<div class="container">
  <image src="common/images/example.png" style="width: 300px; height: 300px; object-fit:{{fit}}; object-position: center center; border: 1px solid red;">
  </image>
  <select class="selects" onchange="change_fit"><option for="{{fits}}" value="{{$item}}">{{$item}}</option></select>
</div>
```

```
/* xxx.css */
.container {
  justify-content: center;
  align-items: center;
  flex-direction: column;
}
.selects{
  margin-top: 20px;
  width:300px;
  border:1px solid #808080;
  border-radius: 10px;
}
```

```
// xxx.js
export default {
  data: {
    fit:"cover",
    fits: ["cover", "contain", "fill", "none", "scale-down"],
  },
  change_fit(e) {
    this.fit = e.newValue;
  },
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/60/v3/dSDRCRZ5TsSKJxOpz97Nzw/en-us_image_0000002828671477.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130534Z&HW-CC-Expire=31536000000&HW-CC-Sign=704492AEFA9826F15BC312DB154AE3094E98A8B2FBC7EB2DBFB2FFC02BE36DCD)
