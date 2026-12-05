---
title: "How can I resolve canvas drawing issues?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-atomic-service/faqs-canvas-api-problem
fileName: faqs-canvas-api-problem
lang: en
section: "Development and testing > Atomic service development > Guides > Developing an Atomic Service with ASCF > FAQs > ASCF Runtime"
updated: "2026-11-19 02:50:16"
---
# How can I resolve canvas drawing issues?

**Context**

- ArkUI defines the [pixel units](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-pixel-units) px and vp, which are related to the units of the underlying **canvas** API parameters.
- **canvas** is a same-layer rendering component. Use the **canvas** component in ArkUI to draw images.

#### Why are the width and height of the image drawn by the has.canvasPutImageData API inconsistent with the parameter values?

**Symptom**

When the **has.canvasPutImageData** API is called to draw an image on the **canvas** component, the expected result is that the width and height of the drawn image are the same as the passed values of the **width** and **height** parameters. However, the actual width and height of the drawn image are smaller than the values of the **width** and **height** parameters.

**Cause**

The implementation principle of **has.canvasPutImageData** is to convert the pixel data (unit: px) passed by a developer into a [imageData](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-components-canvas-imagedata) object (unit: vp), and then draw the image on the **canvas** component using the [putImageData](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-components-canvas-common-method#putimagedata) method. Due to unit conversion (px→vp), the actual width and height of the image on the **canvas** component are inconsistent with the passed values of **width** and **height**.

**Solution**

You are advised to use the [CanvasRenderingContext2D](https://developer.huawei.com/consumer/en/doc/atomic-references/apis-canvas-rendering-context-2d) API instead of the **CanvasContext** API. The [CanvasRenderingContext2D.putImageData](https://developer.huawei.com/consumer/en/doc/atomic-references/apis-canvas-rendering-context-2d#canvasrenderingcontext2dputimagedata) API fixes this issue. It is also significantly optimized in terms of performance and feature support, providing more stable and efficient rendering capabilities.

#### Why are the width and height returned by has.canvasGetImageData inconsistent with the passed parameter values?

**Symptom**

When the **has.canvasGetImageData** API is called to obtain the pixel data in a specified area, the expected result is that the returned **width** and **height** are the same as the passed **width** and **height**. However, the actual result is that the returned **width** and **height** are greater than the passed **width** and **height**.

**Cause**

The implementation principle of **has.canvasGetImageData** is to call the [getImageData](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-components-canvas-common-method#getimagedata) method to obtain the pixel data in the specified area of the **canvas** component (the default unit of the API parameters is vp). After obtaining the return values, the data is returned to the developer. However, ASCF sets the pixel unit of the returned **imageData** object to px. Due to the inconsistent pixel units, the returned values of **width** and **height** are different from passed values of **width** and **height**.

**Solution**

You are advised to use the [CanvasRenderingContext2D](https://developer.huawei.com/consumer/en/doc/atomic-references/apis-canvas-rendering-context-2d) API instead of the **CanvasContext** API. The [CanvasRenderingContext2D.getImageData](https://developer.huawei.com/consumer/en/doc/atomic-references/apis-canvas-rendering-context-2d#canvasrenderingcontext2dgetimagedata) API fixes this issue. It is also significantly optimized in terms of performance and feature support, providing more stable and efficient rendering capabilities.
