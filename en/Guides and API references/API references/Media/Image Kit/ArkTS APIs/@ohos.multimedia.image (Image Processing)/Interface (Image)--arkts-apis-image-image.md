---
title: "Interface (Image)"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-image-image
fileName: arkts-apis-image-image
lang: en
section: "Guides and API references > API references > Media > Image Kit > ArkTS APIs > @ohos.multimedia.image (Image Processing)"
updated: "2026-12-02 11:54:04"
---
# Interface (Image)

The Image class is used by ImageReceiver and ImageCreator for transferring image objects, with the actual content determined by the producer. For example, the Image object provided by a camera preview stream contains YUV data, whereas the image object provided by a camera photo contains a JPEG file.

An Image instance is returned when [readNextImage](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-image-imagereceiver#readnextimage9) and [readLatestImage](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-image-imagereceiver#readlatestimage9) are called.

Image properties are initialized only during image creation and cannot be changed later. These properties do not affect the actual image content. You should always rely on the properties written by the image producer, that is, the content actually sent to the [ImageReceiver](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-image-imagereceiver) by the data source.

Images occupy a large amount of memory. When you finish using an Image instance, call [release](#release9) to free the memory promptly. Before releasing the instance, ensure that all asynchronous operations associated with the instance have finished and the instance is no longer needed.

- The initial APIs of this module are supported since API version 6. Newly added APIs will be marked with a superscript to indicate their earliest API version.
- The initial APIs of this interface are supported since API version 9.

#### Modules to Import

```
import { image } from '@kit.ImageKit';
```

#### Properties

**System capability**: SystemCapability.Multimedia.Image.Core

| Name | Type | Read Only | Optional | Description |
| --- | --- | --- | --- | --- |
| clipRect9+ | [Region](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-image-i#region8) | No | No | Image area to be cropped. It is always equal to the entire image and cannot be modified. |
| size9+ | [Size](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-image-i#size) | Yes | No | Image size. If the Image object stores camera preview stream data (YUV image data), the width and height in **size** reflect the dimensions of the YUV image. If the Image object stores camera capture stream data (JPEG image data), given that it is an encoded file, the width in **size** is the size of the JPEG file, while the height is set to **1**. Whether the data stored in the Image object is a preview stream or a capture stream depends on whether the application passes **surfaceId** in the receiver to the camera via the [createPreviewOutput](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-camera-cameramanager#createpreviewoutput) or [createPhotoOutput](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-camera-cameramanager#createphotooutputdeprecated) API. For details about the best practices of camera preview and photo capture, see [Dual-Channel Preview (ArkTS)](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/camera-dual-channel-preview) and [Photo Capture Sample (ArkTS)](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/camera-shooting-case). |
| format9+ | number | Yes | No | Image format. For details, see [OH_NativeBuffer_Format](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-buffer-common-h#oh_nativebuffer_format). |
| timestamp12+ | number | Yes | No | Image timestamp. Timestamps, measured in nanoseconds, are usually monotonically increasing. The specific meaning and baseline of these timestamps are determined by the image producer, which is the camera in the camera preview and photo scenarios. As a result, images from different producers may carry timestamps with distinct meanings and baselines, making direct comparison between them infeasible. To obtain the generation time of a photo, you can use the [getImageProperty](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-image-imagesource#getimageproperty11) API to read the Exif timestamp information. |
| colorSpace23+ | [colorSpaceManager.ColorSpace](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-colorspacemanager#colorspace) | Yes | No | Color space of the image. **Model restriction**: This API can be used only in the stage model. |

#### getComponent9+

getComponent(componentType: ComponentType, callback: AsyncCallback<Component>): void

Obtains the component buffer from the Image instance based on the color component type. This API uses an asynchronous callback to return the result.

**System capability**: SystemCapability.Multimedia.Image.Core

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| componentType | [ComponentType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-image-e#componenttype9) | Yes | Component type. (Currently, only **ComponentType:JPEG** is supported. The actual format is determined by the producer, for example, camera.) |
| callback | AsyncCallback<[Component](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-image-i#component9)> | Yes | Callback used to return the result. If the operation is successful, **err** is **undefined** and **data** is the component buffer obtained; otherwise, **err** is an error object. |

**Example**

```
import { BusinessError } from '@kit.BasicServicesKit';

async function GetComponent(img : image.Image) {
  img.getComponent(image.ComponentType.JPEG, (err: BusinessError, component: image.Component) => {
    if (err) {
      console.error(`Failed to get the component.code ${err.code},message is ${err.message}`);
    } else {
      console.info('Succeeded in getting component.');
    }
  })
}
```

#### getComponent9+

getComponent(componentType: ComponentType): Promise<Component>

Obtains the component buffer from the Image instance based on the color component type. This API uses a promise to return the result.

**System capability**: SystemCapability.Multimedia.Image.Core

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| componentType | [ComponentType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-image-e#componenttype9) | Yes | Component type. (Currently, only **ComponentType:JPEG** is supported. The actual format is determined by the producer, for example, camera.) |

**Return value**

| Type | Description |
| --- | --- |
| Promise<[Component](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-image-i#component9)> | Promise used to return the component buffer. |

**Example**

```
import { BusinessError } from '@kit.BasicServicesKit';

async function GetComponent(img : image.Image) {
  img.getComponent(image.ComponentType.JPEG).then((component: image.Component) => {
    console.info('Succeeded in getting component.');
  }).catch((error: BusinessError) => {
    console.error(`Failed to get the component.code ${error.code},message is ${error.message}`);
  })
}
```

#### release9+

release(callback: AsyncCallback<void>): void

Releases this Image instance. This API uses an asynchronous callback to return the result.

The corresponding resources must be released before another image arrives.

Images occupy a large amount of memory. When you finish using an Image instance, call this API to free the memory promptly.

Before releasing the instance, ensure that all asynchronous operations associated with the instance have finished and the instance is no longer needed.

**System capability**: SystemCapability.Multimedia.Image.Core

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| callback | AsyncCallback<void> | Yes | Callback used to return the result. If the operation is successful, **err** is **undefined**; otherwise, **err** is an error object. |

**Example**

```
import { BusinessError } from '@kit.BasicServicesKit';

async function Release(img : image.Image) {
  img.release((err: BusinessError) => {
    if (err) {
      console.error(`Failed to release the image instance.code ${err.code},message is ${err.message}`);
    } else {
      console.info('Succeeded in releasing the image instance.');
    }
  })
}
```

#### release9+

release(): Promise<void>

Releases this Image instance. This API uses a promise to return the result.

The corresponding resources must be released before another image arrives.

Images occupy a large amount of memory. When you finish using an Image instance, call this API to free the memory promptly.

Before releasing the instance, ensure that all asynchronous operations associated with the instance have finished and the instance is no longer needed.

**System capability**: SystemCapability.Multimedia.Image.Core

**Return value**

| Type | Description |
| --- | --- |
| Promise<void> | Promise that returns no value. |

**Example**

```
import { BusinessError } from '@kit.BasicServicesKit';

async function Release(img : image.Image) {
  img.release().then(() => {
    console.info('Succeeded in releasing the image instance.');
  }).catch((error: BusinessError) => {
    console.error(`Failed to release the image instance.code ${error.code},message is ${error.message}`);
  })
}
```

#### getBufferData23+

getBufferData(): ImageBufferData | null

Obtains ImageBufferData from an image.

**byteBuffer** in **ImageBufferData** is a shallow copy of the internal buffer. When the lifecycle of an image ends, do not perform any operations on **byteBuffer**, as this may lead to undefined behavior.

**Model restriction**: This API can be used only in the stage model.

**System capability**: SystemCapability.Multimedia.Image.Core

**Return value**

| Type | Description |
| --- | --- |
| [ImageBufferData](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-image-i#imagebufferdata23) \| null | Struct that encapsulates the image data buffer. If no struct is obtained, **null** is returned. |

**Example**

```
function GetBufferData(img: image.Image) {
  const bufferData = img.getBufferData();
  if (bufferData == null) {
    console.error('Failed to get the bufferData: bufferData is null.');
    return;
  }
  console.info('Succeeded in getting bufferData.');
}
```

#### getMetadata23+

getMetadata(key: HdrMetadataKey): HdrMetadataValue | null

Obtains the HDR metadata from an image based on the HDR metadata type.

**Model restriction**: This API can be used only in the stage model.

**System capability**: SystemCapability.Multimedia.Image.Core

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| key | [HdrMetadataKey](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-image-e#hdrmetadatakey12) | Yes | HDR metadata key. |

**Return value**

| Type | Description |
| --- | --- |
| [HdrMetadataValue](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-image-t#hdrmetadatavalue12) \| null | Value of the HDR metadata key. If the image does not have HDR metadata, **null** is returned. |

**Error codes**:

For details about the error codes, see [Image Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-image).

| Error Code | Error Message |
| --- | --- |
| 7600206 | Invalid parameter. |
| 7600302 | Memory copy failed. |

**Example**

```
async function GetMetadata(img : image.Image) {
  try {
    let staticMetadata = img.getMetadata(image.HdrMetadataKey.HDR_STATIC_METADATA);
    console.info(`getMetadata:${staticMetadata}`);
  } catch (err) {
    console.error('Failed to getMetadata.' + err);
  }
}
```
