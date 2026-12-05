---
title: "@ohos.screenshot (Screenshot)"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-screenshot
fileName: js-apis-screenshot
lang: en
section: "Guides and API references > API references > Application Framework > ArkUI > ArkTS API > Screen Management"
updated: "2026-12-02 11:56:23"
---
# @ohos.screenshot (Screenshot)

This module provides screenshot capabilities, supporting both regional and full-screen screenshot capture modes, to help you obtain the screen content.

- The initial APIs of this module are supported since API version 12. Newly added APIs will be marked with a superscript to indicate their earliest API version.

#### Modules to Import

```
import { screenshot } from '@kit.ArkUI';
```

#### Rect

Describes the region of the screen to capture.

**Atomic service API**: This API can be used in atomic services since API version 12.

**System capability**: SystemCapability.WindowManager.WindowManager.Core

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| left | number | No | No | Left boundary of the screen region to capture, in px. The value must be a non-negative integer. |
| top | number | No | No | Top boundary of the screen region to capture, in px. The value must be a non-negative integer. |
| width | number | No | No | Width of the screen region to capture, in px. The value must be a positive integer. |
| height | number | No | No | Height of the screen region to capture, in px. The value must be a positive integer. |

#### CaptureOption14+

Describes the capture option.

**System capability**: SystemCapability.WindowManager.WindowManager.Core

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| displayId | number | No | Yes | ID of the [display](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-display#display) to capture. The default value is **0**. The value must be an integer greater than or equal to 0. If a non-integer is passed, error code [401](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal#section401-parameter-check-failed) is reported. **Atomic service API**: This API is supported in atomic services since API version 14. |
| blackWindowIds21+ | Array<number> | No | Yes | List of window IDs that are not displayed during screen capture. By default, this list is empty. Valid window IDs must be integers greater than 0. Currently, this parameter applies only to [floating ball windows](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-floatingball). If a window ID does not correspond to a floating ball window, is not an integer, is less than or equal to 0, or does not exist, error code [401](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal#section401-parameter-check-failed) is reported. You are advised to call [getFloatingBallWindowInfo()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-floatingball#getfloatingballwindowinfo) to obtain the floating ball window ID attribute. **Atomic service API**: This API is supported in atomic services since API version 21. |

#### PickInfo

Describes the screenshot options.

**Atomic service API**: This API can be used in atomic services since API version 12.

**System capability**: SystemCapability.WindowManager.WindowManager.Core

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| pickRect | [Rect](#rect) | No | No | Region of the screen to capture. |
| pixelMap | [image.PixelMap](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-image-pixelmap) | No | No | PixelMap object of the captured image. |

#### screenshot.pick

pick(): Promise<PickInfo>

Obtains this screenshot. Currently, only the screenshot of the display whose ID is **0** can be obtained. (If a screenshot of the extended screen is needed, you can use the [capture](#screenshotcapture14) API.) This API uses a promise to return the result.

The **PixelMap** object in **PickInfo** returned must be manually released. After using the object, you must call [release()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-image-pixelmap#release7) to release the memory. Otherwise, memory leakage may occur.

**Atomic service API**: This API can be used in atomic services since API version 12.

**System capability**: SystemCapability.WindowManager.WindowManager.Core

**Device behavior differences**: This API can be properly called on PC/2-in-1 devices. If it is called on other device types, error code 801 is returned.

**API comparison**: The [pick](#screenshotpick) API supports regional screenshot capturing and can only be used on the primary screen (**displayId** is **0**), without requiring permissions. The [capture](#screenshotcapture14) API supports full-screen screenshot capturing and can be used on both the primary screen and extended screen (specified by **displayId**), with requiring permission.

**Selection suggestion**: Use the [pick](#screenshotpick) API for regional screenshot capturing and the [capture](#screenshotcapture14) API for full-screen or extended-screen screenshot capturing.

**Return value**

| Type | Description |
| --- | --- |
| Promise<[PickInfo](#pickinfo)> | Promise used to return the PickInfo object. |

**Error codes**

For details about the error codes, see [Universal Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal) and [Display Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-display).

| ID | Error Message |
| --- | --- |
| 801 | Capability not supported. |
| 1400003 | This display manager service works abnormally. |

**Example**

```
import { BusinessError } from '@kit.BasicServicesKit';

try {
  // Call the pick API to obtain the screenshot.
  let promise = screenshot.pick();
  promise.then((pickInfo: screenshot.PickInfo) => {
    console.info(`pick Pixel bytes number: ${pickInfo.pixelMap.getPixelBytesNumber()}`);
    console.info(`pick Rect: ${pickInfo.pickRect}`);
    pickInfo.pixelMap.release(); // Release the memory in time after the PixelMap is no longer needed.
  }).catch((err: BusinessError) => {
    console.error(`Failed to pick. Code: ${err.code}, message: ${err.message}`);
  });
} catch (exception) {
  console.error(`Failed to pick. Code: ${exception.code}, message: ${exception.message}`);
}
```

#### screenshot.capture14+

capture(options?: CaptureOption): Promise<image.PixelMap>

Takes a screenshot of the entire screen. This API uses a promise to return the result.

This API allows you to take screenshots of different screens by setting various **displayId** values, but only full-screen captures are supported. The [pick](#screenshotpick) API allows you to take screenshots of a specified region.

The returned **PixelMap** object must be manually released. After using the object, you must call [release()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-image-pixelmap#release7) to release the memory. Otherwise, memory leakage may occur.

**Atomic service API**: This API can be used in atomic services since API version 14.

**System capability**: SystemCapability.WindowManager.WindowManager.Core

**Device behavior differences**: In versions earlier than API version 21, this API can be properly called on PCs/2-in-1 devices and tablets. If it is called on other device types, error code 801 is returned. Since API version 21, this API can be properly called on phones, PCs/2-in-1 devices, and tablets. If it is called on other device types, error code 801 is returned.

**Required permissions**:

- API versions 22+: ohos.permission.CUSTOM_SCREEN_CAPTURE or ohos.permission.CUSTOM_SCREEN_RECORDING
- API versions 14 to 21: ohos.permission.CUSTOM_SCREEN_CAPTURE

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| options | [CaptureOption](#captureoption14) | No | Capture options. If this parameter is left blank, the display with ID 0 is captured by default. |

**Return value**

| Type | Description |
| --- | --- |
| Promise<[image.PixelMap](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-image-pixelmap)> | Promise used to return a PixelMap object. |

**Error codes**

For details about the error codes, see [Universal Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal) and [Display Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-display).

| ID | Error Message |
| --- | --- |
| 201 | Permission verification failed. The application does not have the permission required to call the API. |
| 401 | Parameter error. Possible causes: 1. Incorrect parameter types. 2. Parameter verification failed. |
| 801 | Capability not supported. |
| 1400003 | This display manager service works abnormally. |

**Example**

```
import { BusinessError } from '@kit.BasicServicesKit';
import { image } from '@kit.ImageKit';

// Set screenshot parameters and specify the screen whose displayId is 0.
let captureOption: screenshot.CaptureOption = {
  displayId: 0
};
try {
  // Call the capture API to obtain a full-screen screenshot.
  let promise = screenshot.capture(captureOption);
  promise.then((pixelMap: image.PixelMap) => {
    console.info(`Succeeded in saving screenshot. Pixel bytes number: ${pixelMap.getPixelBytesNumber()}`);
    pixelMap.release(); // Release the memory in time after the PixelMap is used.
  }).catch((err: BusinessError) => {
    console.error(`Failed to save screenshot. Code: ${err.code}, message: ${err.message}`);
  });
} catch (exception) {
  console.error(`Failed to save screenshot. Code: ${exception.code}, message: ${exception.message}`);
}
```
