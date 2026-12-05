---
title: "Interface (ImageReceiver)"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-image-imagereceiver
fileName: arkts-apis-image-imagereceiver
lang: en
section: "Guides and API references > API references > Media > Image Kit > ArkTS APIs > @ohos.multimedia.image (Image Processing)"
updated: "2026-12-02 11:54:15"
---
# Interface (ImageReceiver)

The **ImageReceiver** class provides APIs to obtain the surface ID of a component, read the latest image, read the next image, and release the ImageReceiver instance. The ImageReceiver acts as the receiver and consumer of images. Its parameter properties do not actually affect the received images. The configuration of image properties should be done on the sending side (the producer), such as when creating a camera preview stream with [createPreviewOutput](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-camera-cameramanager#createpreviewoutput).

Before calling any APIs in ImageReceiver, you must use [image.createImageReceiver](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-image-f#imagecreateimagereceiver11) to create an ImageReceiver instance.

Since API version 23, you are advised to use [image.createImageReceiver](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-image-f#imagecreateimagereceiver23) to create an **ImageReceiver** instance based on the passed [ImageReceiverOptions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-image-i#imagereceiveroptions23).

Images occupy a large amount of memory. When you finish using an ImageReceiver instance, call [release](#release9) to free the memory promptly. Before releasing the instance, ensure that all asynchronous operations associated with the instance have finished and the instance is no longer needed.

- The initial APIs of this module are supported since API version 6. Newly added APIs will be marked with a superscript to indicate their earliest API version.
- The initial APIs of this interface are supported since API version 9.

#### Modules to Import

```
import { image } from '@kit.ImageKit';
```

#### Properties

**System capability**: SystemCapability.Multimedia.Image.ImageReceiver

| Name | Type | Read Only | Optional | Description |
| --- | --- | --- | --- | --- |
| size9+ | [Size](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-image-i#size) | Yes | No | Image size. This parameter does not affect the size of the received image. The actual returned size is determined by the producer, for example, the camera. |
| capacity9+ | number | Yes | No | Maximum number of images that can be accessed at the same time. This parameter is used only as an expected value. The actual capacity is determined by the device hardware. |
| format9+ | [ImageFormat](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-image-e#imageformat9) | Yes | No | Image format. The value is an enum value of [ImageFormat](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-image-e#imageformat9). (Currently, only **ImageFormat:JPEG** is supported. The format actually returned depends on the producer, for example, camera.) |

#### getReceivingSurfaceId9+

getReceivingSurfaceId(callback: AsyncCallback<string>): void

Obtains a surface ID for the camera or other components. This API uses an asynchronous callback to return the result.

**System capability**: SystemCapability.Multimedia.Image.ImageReceiver

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| callback | AsyncCallback<string> | Yes | Callback used to return the result. If the operation is successful, **err** is **undefined** and **data** is the surface ID obtained. Otherwise, **err** is an error object. |

**Example**

```
import { BusinessError } from '@kit.BasicServicesKit';

async function GetReceivingSurfaceId(receiver : image.ImageReceiver) {
  receiver.getReceivingSurfaceId((err: BusinessError, id: string) => {
    if (err) {
      console.error(`Failed to get the ReceivingSurfaceId.code ${err.code},message is ${err.message}`);
    } else {
      console.info('Succeeded in getting the ReceivingSurfaceId.');
    }
  });
}
```

#### getReceivingSurfaceId9+

getReceivingSurfaceId(): Promise<string>

Obtains a surface ID for the camera or other components. This API uses a promise to return the result.

**System capability**: SystemCapability.Multimedia.Image.ImageReceiver

**Return value**

| Type | Description |
| --- | --- |
| Promise<string> | Promise used to return the surface ID. |

**Example**

```
import { BusinessError } from '@kit.BasicServicesKit';

async function GetReceivingSurfaceId(receiver : image.ImageReceiver) {
  receiver.getReceivingSurfaceId().then((id: string) => {
    console.info('Succeeded in getting the ReceivingSurfaceId.');
  }).catch((error: BusinessError) => {
    console.error(`Failed to get the ReceivingSurfaceId.code ${error.code},message is ${error.message}`);
  })
}
```

#### readLatestImage9+

readLatestImage(callback: AsyncCallback<Image>): void

Reads the latest image from the ImageReceiver instance. This API uses an asynchronous callback to return the result.

This API must be called after the [on](#on9) callback is triggered to receive data properly. In addition, after the [Image](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-image-image) object returned by this API is used, the [release](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-image-image#release9) method must be called to release it. Only after the release can new data be received.

**System capability**: SystemCapability.Multimedia.Image.ImageReceiver

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| callback | AsyncCallback<[Image](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-image-image)> | Yes | Callback used to return the result. If the operation is successful, **err** is **undefined** and **data** is the latest image obtained; otherwise, **err** is an error object. |

**Example**

```
import { BusinessError } from '@kit.BasicServicesKit';

async function ReadLatestImage(receiver : image.ImageReceiver) {
  receiver.readLatestImage((err: BusinessError, latestImage: image.Image) => {
    if (err || latestImage === undefined) {
      console.error('Failed to readLatestImage.');
      return;
    }
    // Parse the image content.
    latestImage.getComponent(image.ComponentType.JPEG, async (err: BusinessError,
      imgComponent: image.Component) => {
      if (err || imgComponent === undefined) {
        console.error('Failed to getComponent.');
        return;
      }
      if (imgComponent.byteBuffer) {
        // Process the binary image data.
        console.info(`getComponent with width:${latestImage.size.width} height:${latestImage.size.height}`);
      } else {
        console.error('byteBuffer is null');
      }
    })
  });
}
```

#### readLatestImage9+

readLatestImage(): Promise<Image>

Reads the latest image from the ImageReceiver instance. This API uses a promise to return the result.

This API must be called after the [on](#on9) callback is triggered to receive data properly. In addition, after the [Image](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-image-image) object returned by this API is used, the [release](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-image-image#release9) method must be called to release it. Only after the release can new data be received.

**System capability**: SystemCapability.Multimedia.Image.ImageReceiver

**Return value**

| Type | Description |
| --- | --- |
| Promise<[Image](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-image-image)> | Promise used to return the latest image. |

**Example**

```
import { BusinessError } from '@kit.BasicServicesKit';

async function ReadLatestImage(receiver : image.ImageReceiver) {
  receiver.readLatestImage().then((latestImage: image.Image) => {
    // Parse the image content.
    latestImage.getComponent(image.ComponentType.JPEG, async (err: BusinessError,
      imgComponent: image.Component) => {
      if (err || imgComponent === undefined) {
        console.error('Failed to getComponent.');
        return;
      }
      if (imgComponent.byteBuffer) {
        // Process the binary image data.
        console.info(`getComponent with width:${latestImage.size.width} height:${latestImage.size.height}`);
      } else {
        console.error('byteBuffer is null');
      }
    })
  }).catch((error: BusinessError) => {
    console.error(`Failed to read the latest Image.code ${error.code},message is ${error.message}`);
  });
}
```

#### readNextImage9+

readNextImage(callback: AsyncCallback<Image>): void

Reads the next image from the ImageReceiver instance. This API uses an asynchronous callback to return the result.

This API must be called after the [on](#on9) callback is triggered to receive data properly. In addition, after the [Image](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-image-image) object returned by this API is used, the [release](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-image-image#release9) method must be called to release it. Only after the release can new data be received.

**System capability**: SystemCapability.Multimedia.Image.ImageReceiver

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| callback | AsyncCallback<[Image](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-image-image)> | Yes | Callback used to return the result. If the operation is successful, **err** is **undefined** and **data** is the next image obtained. Otherwise, **err** is an error object. |

**Example**

```
import { BusinessError } from '@kit.BasicServicesKit';

async function ReadNextImage(receiver : image.ImageReceiver) {
  receiver.readNextImage((err: BusinessError, nextImage: image.Image) => {
    if (err || nextImage === undefined) {
      console.error('Failed to readNextImage.');
      return;
    }
    // Parse the image content.
    nextImage.getComponent(image.ComponentType.JPEG, async (err: BusinessError,
      imgComponent: image.Component) => {
      if (err || imgComponent === undefined) {
        console.error('Failed to getComponent.');
        return;
      }
      if (imgComponent.byteBuffer) {
        // Process the binary image data.
        console.info(`getComponent with width:${nextImage.size.width} height:${nextImage.size.height} stride:${imgComponent.rowStride}`);
      } else {
        console.error('byteBuffer is null');
      }
    })
  });
}
```

#### readNextImage9+

readNextImage(): Promise<Image>

Reads the next image from the ImageReceiver instance. This API uses a promise to return the result.

This API must be called after the [on](#on9) callback is triggered to receive data properly. In addition, after the [Image](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-image-image) object returned by this API is used, the [release](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-image-image#release9) method must be called to release it. Only after the release can new data be received.

**System capability**: SystemCapability.Multimedia.Image.ImageReceiver

**Return value**

| Type | Description |
| --- | --- |
| Promise<[Image](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-image-image)> | Promise used to return the next image. |

**Example**

```
import { BusinessError } from '@kit.BasicServicesKit';

async function ReadNextImage(receiver : image.ImageReceiver) {
  receiver.readNextImage().then((nextImage: image.Image) => {
    console.info('Succeeded in reading the next Image.');
    nextImage.getComponent(image.ComponentType.JPEG, async (err: BusinessError,
      imgComponent: image.Component) => {
      if (err || imgComponent === undefined) {
        console.error('Failed to getComponent.');
        return;
      }
      if (imgComponent.byteBuffer) {
        // Process the binary image data.
        console.info(`getComponent with width:${nextImage.size.width} height:${nextImage.size.height} stride:${imgComponent.rowStride}`);
      } else {
        console.error('byteBuffer is null');
      }
    })
  }).catch((error: BusinessError) => {
    console.error(`Failed to read the next Image.code ${error.code},message is ${error.message}`);
  });
}
```

#### on9+

on(type: 'imageArrival', callback: AsyncCallback<void>): void

Listens for image arrival events. This API uses an asynchronous callback to return the result.

**System capability**: SystemCapability.Multimedia.Image.ImageReceiver

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| type | string | Yes | Type of event to listen for. The value is fixed at **'imageArrival'**. This event is triggered when an image is received. |
| callback | AsyncCallback<void> | Yes | Callback used to return the result. If the operation is successful, **err** is **undefined**; otherwise, **err** is an error object. |

**Example**

```
async function On(receiver : image.ImageReceiver) {
  receiver.on('imageArrival', () => {
    // After the image arrival callback is triggered, read the latest or next image for processing.
    receiver.readLatestImage().then((img: image.Image) => {
      console.info('Succeeded in reading the latest Image.');
      // Process the image data.
    }).catch((error: BusinessError) => {
      console.error(`Failed to read the latest Image.`);
    });
  });
}
```

#### off13+

off(type: 'imageArrival', callback?: AsyncCallback<void>): void

Unregisters the callback function that is triggered when the buffer is released. This API uses an asynchronous callback to return the result.

**System capability**: SystemCapability.Multimedia.Image.ImageReceiver

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| type | string | Yes | Type of event, which is **'imageArrival'**. |
| callback | AsyncCallback<void> | No | Callback to unregister. |

**Example**

```
async function Off(receiver : image.ImageReceiver) {
  let callbackFunc = ()=>{
      // Implement the callback logic.
  };
  receiver.on('imageArrival', callbackFunc);
  receiver.off('imageArrival', callbackFunc);
}
```

#### release9+

release(callback: AsyncCallback<void>): void

Releases this ImageReceiver instance. This API uses an asynchronous callback to return the result.

Images occupy a large amount of memory. When you finish using an ImageReceiver instance, call this API to free the memory promptly.

Before releasing the instance, ensure that all asynchronous operations associated with the instance have finished and the instance is no longer needed.

**System capability**: SystemCapability.Multimedia.Image.ImageReceiver

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| callback | AsyncCallback<void> | Yes | Callback used to return the result. If the operation is successful, **err** is **undefined**; otherwise, **err** is an error object. |

**Example**

```
import { BusinessError } from '@kit.BasicServicesKit';

async function Release(receiver : image.ImageReceiver) {
  receiver.release((err: BusinessError) => {
    if (err) {
      console.error(`Failed to release the receiver.code ${err.code},message is ${err.message}`);
    } else {
      console.info('Succeeded in releasing the receiver.');
    }
  })
}
```

#### release9+

release(): Promise<void>

Releases this ImageReceiver instance. This API uses a promise to return the result.

Images occupy a large amount of memory. When you finish using an ImageReceiver instance, call this API to free the memory promptly.

Before releasing the instance, ensure that all asynchronous operations associated with the instance have finished and the instance is no longer needed.

**System capability**: SystemCapability.Multimedia.Image.ImageReceiver

**Return value**

| Type | Description |
| --- | --- |
| Promise<void> | Promise that returns no value. |

**Example**

```
import { BusinessError } from '@kit.BasicServicesKit';

async function Release(receiver : image.ImageReceiver) {
  receiver.release().then(() => {
    console.info('Succeeded in releasing the receiver.');
  }).catch((error: BusinessError) => {
    console.error(`Failed to release the receiver.code ${error.code},message is ${error.message}`);
  })
}
```

#### setMemoryName

setMemoryName(name: string): void

Sets a memory name for the image buffer received by the **ImageReceiver**, so that the buffer can be identified during memory debugging or issue locating. You are advised to set the identifier before registering the [on](#on9) callback and before calling [readNextImage](#readnextimage9) or [readLatestImage](#readlatestimage9) to read an image.

- To ensure that the value passed in is consistent with the buffer identifier that actually takes effect, set name according to the following rules:
  - Use only visible ASCII characters (0x21~0x7E). Do not include spaces, line breaks, tabs, or other control characters.
  - The name length is 1 to 255 bytes.
  - When the name consists of digits only, the API will automatically add the prefix ImageReceiver: to the name. The total length of the buffer identifier after the prefix is added cannot exceed 255 bytes, that is, the maximum length of a pure numeric name is 241 bytes.
- If you want the value passed in to be exactly the same as the buffer identifier that actually takes effect, the recommendation is that the name contains at least one non-digit character.

**Since:** 26.0.1

**Model restriction**: This API can be used only in the stage model.

**System capability**: SystemCapability.Multimedia.Image.ImageReceiver

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| name | string | Yes | Memory name of the image buffer received by the **ImageReceiver**. Use visible ASCII characters (0x21 to 0x7E), with a length of 1 to 255 bytes. When the name consists of digits only, the API automatically adds the prefix **ImageReceiver:**. The total length of the memory name after the prefix is added cannot exceed 255 bytes, that is, a name consisting of digits only can be up to 241 bytes. |

**Error codes**

For details about the error codes, see [Image Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-image).

| ID | Error Message |
| --- | --- |
| 7900201 | Invalid parameter. Possible causes: Name is empty. Name contains no visible characters after filtering. The length of name exceeds 255 bytes. Ensure the name parameter contains visible ASCII characters. |

**Example**

```
import { BusinessError } from '@kit.BasicServicesKit';

function setMemoryNameSync(receiver: image.ImageReceiver) {
  try {
    // It is recommended to set the buffer identifier before registering the imageArrival callback and reading the image.
    receiver.setMemoryName('ImageReceiverNameTest');
    console.info('Succeeded in setting memory name.');
  } catch (error) {
    const err = error as BusinessError;
    console.error(`Failed to set memory name. Code: ${err.code}, message: ${err.message}`);
    return;
  }

  receiver.on('imageArrival', () => {
    receiver.readNextImage().then((nextImage: image.Image) => {
      console.info('Succeeded in reading the next Image.');
      // Process the image activation.
      nextImage.release();
    }).catch((error: BusinessError) => {
      console.error(`Failed to read the next Image. Code: ${error.code}, message: ${error.message}`);
    });
  });
}
```
