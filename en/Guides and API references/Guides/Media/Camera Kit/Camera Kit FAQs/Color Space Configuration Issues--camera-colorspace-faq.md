---
title: "Color Space Configuration Issues"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/camera-colorspace-faq
fileName: camera-colorspace-faq
lang: en
section: "Guides and API references > Guides > Media > Camera Kit > Camera Kit FAQs"
updated: "2026-12-02 11:47:41"
---
# Color Space Configuration Issues

#### Symptom

When an application is in a post-processing or video encoding scenario, the processed images or videos may exhibit abnormal effects such as color cast and overexposure.

#### Cause Analysis

When processing preview stream data or video recording stream data, you must handle the color space correctly. Otherwise, the processed data may exhibit abnormal effects such as color cast and overexposure. The specific causes are as follows:

1. The application does not actively set the color space, so the SDR color space is used by default, but the HDR format is used when configuring the camera output stream.
2. The application actively sets the color space, but uses a format that does not match the current color space when configuring the camera output stream data.

#### Solution

1. Call [getActiveColorSpace](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-camera-colormanagement#getactivecolorspace12) (ArkTS) or [OH_CaptureSession_GetActiveColorSpace](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-capture-session-h#oh_capturesession_getactivecolorspace) (C/C++) to query the color space currently in effect for the camera session, and configure the correct color space information when processing the camera output stream data.
2. Based on the queried colorSpace information, the camera application can configure the corresponding color space parameters through the setColorSpace-related APIs.
  - ImageReceiver scenario (ArkTS): If you use [ImageReceiver to receive images](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/image-receiver), first convert the [Image](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-image-image) data returned by the underlying layer through the imageArrival event listener into a [PixelMap](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-image-pixelmap) for image data processing or display. After creating the [PixelMap](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-image-pixelmap), you can set the color space property of the image through [setColorSpace](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-image-pixelmap#setcolorspace10).
  - NativeWindow scenario (C/C++): If you use [NativeWindow](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-nativewindow) to copy the preview stream or video recording stream data obtained from the camera, to avoid losing the color space property during data copying, you can first obtain the OHNativeWindow color space property through [OH_NativeWindow_GetColorSpace](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-external-window-h#oh_nativewindow_getcolorspace), and then set the NativeWindow color space property through [OH_NativeWindow_SetColorSpace](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-external-window-h#oh_nativewindow_setcolorspace).
