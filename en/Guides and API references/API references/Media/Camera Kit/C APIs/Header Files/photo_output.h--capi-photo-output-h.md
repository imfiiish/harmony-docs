---
title: "photo_output.h"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-photo-output-h
fileName: capi-photo-output-h
lang: en
section: "Guides and API references > API references > Media > Camera Kit > C APIs > Header Files"
updated: "2026-12-02 11:54:20"
---
# photo_output.h

#### Overview

The file declares the photo output concepts.

**File to include**: <ohcamera/photo_output.h>

**Library**: libohcamera.so

**System capability**: SystemCapability.Multimedia.Camera.Core

**Since**: 11

**Related module**: [OH_Camera](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-camera)

#### Summary

#### Structs

| Name | typedef Keyword | Description |
| --- | --- | --- |
| [PhotoOutput_Callbacks](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-camera-photooutput-callbacks) | PhotoOutput_Callbacks | Describes the callbacks related to photo output. |
| [Camera_PhotoOutput](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-camera-camera-photooutput) | Camera_PhotoOutput | Describes the photo output object. You can use [OH_CameraManager_CreatePhotoOutput](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-camera-manager-h#oh_cameramanager_createphotooutput) to create such an object. |
| [OH_Camera_PhotoCaptureSettingExt](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-camera-camera-photocapturesettingext) | OH_Camera_PhotoCaptureSettingExt | Defines a **PhotoCaptureSettingExt** object, providing basic photo settings such as mirroring and rotation and supporting continuous adjustment of image compression quality. |

#### Functions

| Name | typedef Keyword | Description |
| --- | --- | --- |
| [typedef void (*OH_PhotoOutput_OnFrameStart)(Camera_PhotoOutput* photoOutput)](#oh_photooutput_onframestart) | OH_PhotoOutput_OnFrameStart | Defines the callback defined in the [PhotoOutput_Callbacks](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-camera-photooutput-callbacks) struct and used to report photo output frame start events. |
| [typedef void (*OH_PhotoOutput_OnFrameShutter)(Camera_PhotoOutput* photoOutput, Camera_FrameShutterInfo* info)](#oh_photooutput_onframeshutter) | OH_PhotoOutput_OnFrameShutter | Defines the callback defined in the [PhotoOutput_Callbacks](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-camera-photooutput-callbacks) struct and used to report frame shutter events. |
| [typedef void (*OH_PhotoOutput_OnFrameEnd)(Camera_PhotoOutput* photoOutput, int32_t frameCount)](#oh_photooutput_onframeend) | OH_PhotoOutput_OnFrameEnd | Defines the callback defined in the [PhotoOutput_Callbacks](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-camera-photooutput-callbacks) struct and used to report photo output frame end events. |
| [typedef void (*OH_PhotoOutput_OnError)(Camera_PhotoOutput* photoOutput, Camera_ErrorCode errorCode)](#oh_photooutput_onerror) | OH_PhotoOutput_OnError | Defines the callback defined in the [PhotoOutput_Callbacks](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-camera-photooutput-callbacks) struct and used to report photo output errors. |
| [typedef void (*OH_PhotoOutput_CaptureEnd)(Camera_PhotoOutput* photoOutput, int32_t frameCount)](#oh_photooutput_captureend) | OH_PhotoOutput_CaptureEnd | Defines the callback invoked when the capture ends. |
| [typedef void (*OH_PhotoOutput_CaptureStartWithInfo)(Camera_PhotoOutput* photoOutput, Camera_CaptureStartInfo* Info)](#oh_photooutput_capturestartwithinfo) | OH_PhotoOutput_CaptureStartWithInfo | Defines the callback invoked when the capture starts. |
| [typedef void (*OH_PhotoOutput_OnFrameShutterEnd)(Camera_PhotoOutput* photoOutput, Camera_FrameShutterInfo* Info)](#oh_photooutput_onframeshutterend) | OH_PhotoOutput_OnFrameShutterEnd | Defines the callback invoked when frame shutter ends. |
| [typedef void (*OH_PhotoOutput_CaptureReady)(Camera_PhotoOutput* photoOutput)](#oh_photooutput_captureready) | OH_PhotoOutput_CaptureReady | Defines the callback invoked when the camera is ready to take photos. When the callback is received, the next capture can be performed. |
| [typedef void (*OH_PhotoOutput_EstimatedCaptureDuration)(Camera_PhotoOutput* photoOutput, int64_t duration)](#oh_photooutput_estimatedcaptureduration) | OH_PhotoOutput_EstimatedCaptureDuration | Defines the callback for the estimated capture duration. |
| [typedef void (*OH_PhotoOutput_PhotoAvailable)(Camera_PhotoOutput* photoOutput, OH_PhotoNative* photo)](#oh_photooutput_photoavailable) | OH_PhotoOutput_PhotoAvailable | Defines the callback invoked when a high-resolution photo is available. |
| [typedef void (*OH_PhotoOutput_PhotoAssetAvailable)(Camera_PhotoOutput* photoOutput, OH_MediaAsset* photoAsset)](#oh_photooutput_photoassetavailable) | OH_PhotoOutput_PhotoAssetAvailable | Defines the callback invoked when a photo asset is available. |
| [Camera_ErrorCode OH_PhotoOutput_RegisterCallback(Camera_PhotoOutput* photoOutput, PhotoOutput_Callbacks* callback)](#oh_photooutput_registercallback) | - | Registers a callback to listen for photo output events. |
| [Camera_ErrorCode OH_PhotoOutput_UnregisterCallback(Camera_PhotoOutput* photoOutput, PhotoOutput_Callbacks* callback)](#oh_photooutput_unregistercallback) | - | Unregisters the callback used to listen for photo output events. |
| [Camera_ErrorCode OH_PhotoOutput_RegisterCaptureStartWithInfoCallback(Camera_PhotoOutput* photoOutput, OH_PhotoOutput_CaptureStartWithInfo callback)](#oh_photooutput_registercapturestartwithinfocallback) | - | Registers a callback to listen for capture start events. |
| [Camera_ErrorCode OH_PhotoOutput_GetPhotoRotation(Camera_PhotoOutput* photoOutput, int deviceDegree, Camera_ImageRotation* imageRotation)](#oh_photooutput_getphotorotation) | - | Obtains the photo rotation angle. |
| [Camera_ErrorCode OH_PhotoOutput_GetPhotoRotationWithoutDeviceDegree(Camera_PhotoOutput* photoOutput, Camera_ImageRotation* imageRotation)](#oh_photooutput_getphotorotationwithoutdevicedegree) | - | Obtains the photo rotation angle. |
| [Camera_ErrorCode OH_PhotoOutput_UnregisterCaptureStartWithInfoCallback(Camera_PhotoOutput* photoOutput, OH_PhotoOutput_CaptureStartWithInfo callback)](#oh_photooutput_unregistercapturestartwithinfocallback) | - | Unregisters the callback used to listen for capture start events. |
| [Camera_ErrorCode OH_PhotoOutput_RegisterCaptureEndCallback(Camera_PhotoOutput* photoOutput, OH_PhotoOutput_CaptureEnd callback)](#oh_photooutput_registercaptureendcallback) | - | Registers a callback to listen for capture end events. |
| [Camera_ErrorCode OH_PhotoOutput_UnregisterCaptureEndCallback(Camera_PhotoOutput* photoOutput, OH_PhotoOutput_CaptureEnd callback)](#oh_photooutput_unregistercaptureendcallback) | - | Unregisters the callback used to listen for capture end events. |
| [Camera_ErrorCode OH_PhotoOutput_RegisterFrameShutterEndCallback(Camera_PhotoOutput* photoOutput, OH_PhotoOutput_OnFrameShutterEnd callback)](#oh_photooutput_registerframeshutterendcallback) | - | Registers a callback to listen for frame shutter end events. |
| [Camera_ErrorCode OH_PhotoOutput_UnregisterFrameShutterEndCallback(Camera_PhotoOutput* photoOutput, OH_PhotoOutput_OnFrameShutterEnd callback)](#oh_photooutput_unregisterframeshutterendcallback) | - | Unregisters the callback used to listen for frame shutter end events. |
| [Camera_ErrorCode OH_PhotoOutput_RegisterCaptureReadyCallback(Camera_PhotoOutput* photoOutput, OH_PhotoOutput_CaptureReady callback)](#oh_photooutput_registercapturereadycallback) | - | Registers a callback to listen for camera ready events. When the callback is received, the next capture can be performed. |
| [Camera_ErrorCode OH_PhotoOutput_UnregisterCaptureReadyCallback(Camera_PhotoOutput* photoOutput, OH_PhotoOutput_CaptureReady callback)](#oh_photooutput_unregistercapturereadycallback) | - | Unregisters the callback used to listen for camera ready events. |
| [Camera_ErrorCode OH_PhotoOutput_RegisterEstimatedCaptureDurationCallback(Camera_PhotoOutput* photoOutput, OH_PhotoOutput_EstimatedCaptureDuration callback)](#oh_photooutput_registerestimatedcapturedurationcallback) | - | Registers a callback to listen for estimated capture duration events. |
| [Camera_ErrorCode OH_PhotoOutput_UnregisterEstimatedCaptureDurationCallback(Camera_PhotoOutput* photoOutput, OH_PhotoOutput_EstimatedCaptureDuration callback)](#oh_photooutput_unregisterestimatedcapturedurationcallback) | - | Unregisters the callback used to listen for estimated capture duration events. |
| [Camera_ErrorCode OH_PhotoOutput_RegisterPhotoAvailableCallback(Camera_PhotoOutput* photoOutput, OH_PhotoOutput_PhotoAvailable callback)](#oh_photooutput_registerphotoavailablecallback) | - | Registers a callback to listen for photo availability events. |
| [Camera_ErrorCode OH_PhotoOutput_UnregisterPhotoAvailableCallback(Camera_PhotoOutput* photoOutput, OH_PhotoOutput_PhotoAvailable callback)](#oh_photooutput_unregisterphotoavailablecallback) | - | Unregisters the callback used to listen for photo availability events. |
| [Camera_ErrorCode OH_PhotoOutput_RegisterPhotoAssetAvailableCallback(Camera_PhotoOutput* photoOutput, OH_PhotoOutput_PhotoAssetAvailable callback)](#oh_photooutput_registerphotoassetavailablecallback) | - | Registers a callback to listen for photo asset availability events. |
| [Camera_ErrorCode OH_PhotoOutput_UnregisterPhotoAssetAvailableCallback(Camera_PhotoOutput* photoOutput, OH_PhotoOutput_PhotoAssetAvailable callback)](#oh_photooutput_unregisterphotoassetavailablecallback) | - | Unregisters the callback used to listen for photo asset availability events. |
| [Camera_ErrorCode OH_PhotoOutput_Capture(Camera_PhotoOutput* photoOutput)](#oh_photooutput_capture) | - | Captures a photo. This function must be called in prior to [OH_PreviewOutput_Release](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-preview-output-h#oh_previewoutput_release). Otherwise, photo capture fails. |
| [Camera_ErrorCode OH_PhotoOutput_Capture_WithCaptureSetting(Camera_PhotoOutput* photoOutput, Camera_PhotoCaptureSetting setting)](#oh_photooutput_capture_withcapturesetting) | - | Captures a photo with photographing parameters. |
| [Camera_ErrorCode OH_PhotoOutput_Release(Camera_PhotoOutput* photoOutput)](#oh_photooutput_release) | - | Releases a PhotoOutput instance. |
| [Camera_ErrorCode OH_PhotoOutput_IsMirrorSupported(Camera_PhotoOutput* photoOutput, bool* isSupported)](#oh_photooutput_ismirrorsupported) | - | Checks whether mirroring is supported. |
| [Camera_ErrorCode OH_PhotoOutput_EnableMirror(Camera_PhotoOutput* photoOutput, bool enabled)](#oh_photooutput_enablemirror) | - | Enables dynamic photo capture. |
| [Camera_ErrorCode OH_PhotoOutput_GetActiveProfile(Camera_PhotoOutput* photoOutput, Camera_Profile** profile)](#oh_photooutput_getactiveprofile) | - | Obtains the profile of a PhotoOutput instance. |
| [Camera_ErrorCode OH_PhotoOutput_DeleteProfile(Camera_Profile* profile)](#oh_photooutput_deleteprofile) | - | Deletes the profile of a PhotoOutput instance. |
| [Camera_ErrorCode OH_PhotoOutput_IsMovingPhotoSupported(Camera_PhotoOutput* photoOutput, bool* isSupported)](#oh_photooutput_ismovingphotosupported) | - | Checks whether moving photos are supported. |
| [Camera_ErrorCode OH_PhotoOutput_EnableMovingPhoto(Camera_PhotoOutput* photoOutput, bool enabled)](#oh_photooutput_enablemovingphoto) | - | Enables moving photos. |
| [Camera_ErrorCode OH_PhotoOutput_IsPhotoQualityPrioritizationSupported(Camera_PhotoOutput* photoOutput, Camera_PhotoQualityPrioritization qualityPrioritization, bool* isSupported)](#oh_photooutput_isphotoqualityprioritizationsupported) | - | Checks whether the specified photo quality prioritization strategy is supported. |
| [Camera_ErrorCode OH_PhotoOutput_SetPhotoQualityPrioritization(Camera_PhotoOutput* photoOutput, Camera_PhotoQualityPrioritization qualityPrioritization)](#oh_photooutput_setphotoqualityprioritization) | - | Sets the photo quality prioritization strategy. |
| [bool OH_PhotoOutput_IsAutoExtendedGainmapDeliverySupported(const Camera_PhotoOutput* photoOutput)](#oh_photooutput_isautoextendedgainmapdeliverysupported) | - | Checks whether the delivery of an automatically extended gain map is supported. |
| [Camera_ErrorCode OH_PhotoOutput_EnableAutoExtendedGainmapDelivery(Camera_PhotoOutput* photoOutput, bool enabled)](#oh_photooutput_enableautoextendedgainmapdelivery) | - | Enables or disables the delivery of an automatically extended gain map. |
| [Camera_ErrorCode OH_PhotoOutput_CreatePhotoCaptureSettingExt(Camera_PhotoOutput* photoOutput, OH_Camera_PhotoCaptureSettingExt** setting)](#oh_photooutput_createphotocapturesettingext) | - | Creates a **PhotoCaptureSettingExt** instance. |
| [Camera_ErrorCode OH_PhotoOutput_DestroyPhotoCaptureSettingExt(OH_Camera_PhotoCaptureSettingExt* setting)](#oh_photooutput_destroyphotocapturesettingext) | - | Destroys the **PhotoCaptureSettingExt** instance. |
| [Camera_ErrorCode OH_PhotoCaptureSettingExt_SetImageRotation(OH_Camera_PhotoCaptureSettingExt* photoCaptureSettingExt, Camera_ImageRotation rotation)](#oh_photocapturesettingext_setimagerotation) | - | Sets the image rotation angle in the photo capture setting extension. |
| [Camera_ErrorCode OH_PhotoCaptureSettingExt_SetLocation(OH_Camera_PhotoCaptureSettingExt* photoCaptureSettingExt, Camera_Location location)](#oh_photocapturesettingext_setlocation) | - | Sets the image location information in the photo capture setting extension. |
| [Camera_ErrorCode OH_PhotoCaptureSettingExt_SetMirror(OH_Camera_PhotoCaptureSettingExt* photoCaptureSettingExt, bool mirror)](#oh_photocapturesettingext_setmirror) | - | Sets the mirror effect in the photo capture setting extension. |
| [Camera_ErrorCode OH_PhotoCaptureSettingExt_SetCompressionQuality(OH_Camera_PhotoCaptureSettingExt* photoCaptureSettingExt, uint8_t compressionQuality)](#oh_photocapturesettingext_setcompressionquality) | - | Sets the image compression quality in the photo capture setting extension. |
| [Camera_ErrorCode OH_PhotoOutput_Capture_WithCaptureSettingExt(Camera_PhotoOutput* photoOutput, OH_Camera_PhotoCaptureSettingExt* setting)](#oh_photooutput_capture_withcapturesettingext) | - | Use the photo capture setting extension to take photos. |
| [Camera_ErrorCode OH_PhotoOutput_IsAutoAuxiliaryPhotoDeliverySupported(const Camera_PhotoOutput* photoOutput, OH_Camera_AuxiliaryPhotoType auxPhotoType, bool* isSupported)](#oh_photooutput_isautoauxiliaryphotodeliverysupported) | - | Checks whether the device supports automatic auxiliary image output for photo capture. |
| [Camera_ErrorCode OH_PhotoOutput_SetAutoAuxiliaryPhotosDeliveryEnabled(Camera_PhotoOutput* photoOutput, const OH_Camera_AuxiliaryPhotoType* auxPhotoTypes, uint32_t size, bool enable)](#oh_photooutput_setautoauxiliaryphotosdeliveryenabled) | - | Enables or disables automatic photo return of the specified type of auxiliary image. |

#### Function Description

#### OH_PhotoOutput_OnFrameStart()

```
typedef void (*OH_PhotoOutput_OnFrameStart)(Camera_PhotoOutput* photoOutput)
```

**Description**

Defines the callback defined in the [PhotoOutput_Callbacks](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-camera-photooutput-callbacks) struct and used to report photo output frame start events.

**Since**: 11

**Parameters**

| Name | Description |
| --- | --- |
| [Camera_PhotoOutput](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-camera-camera-photooutput)* photoOutput | Pointer to the PhotoOutput instance that transfers the callback. |

#### OH_PhotoOutput_OnFrameShutter()

```
typedef void (*OH_PhotoOutput_OnFrameShutter)(Camera_PhotoOutput* photoOutput, Camera_FrameShutterInfo* info)
```

**Description**

Defines the callback defined in the [PhotoOutput_Callbacks](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-camera-photooutput-callbacks) struct and used to report frame shutter events.

**Since**: 11

**Parameters**

| Name | Description |
| --- | --- |
| [Camera_PhotoOutput](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-camera-camera-photooutput)* photoOutput | Pointer to the PhotoOutput instance that transfers the callback. |
| [Camera_FrameShutterInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-camera-camera-frameshutterinfo)* info | Pointer to the frame shutter information. |

#### OH_PhotoOutput_OnFrameEnd()

```
typedef void (*OH_PhotoOutput_OnFrameEnd)(Camera_PhotoOutput* photoOutput, int32_t frameCount)
```

**Description**

Defines the callback defined in the [PhotoOutput_Callbacks](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-camera-photooutput-callbacks) struct and used to report photo output frame end events.

**Since**: 11

**Parameters**

| Name | Description |
| --- | --- |
| [Camera_PhotoOutput](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-camera-camera-photooutput)* photoOutput | Pointer to the PhotoOutput instance that transfers the callback. |
| int32_t frameCount | Number of frames to be included in the callback. |

#### OH_PhotoOutput_OnError()

```
typedef void (*OH_PhotoOutput_OnError)(Camera_PhotoOutput* photoOutput, Camera_ErrorCode errorCode)
```

**Description**

Defines the callback defined in the [PhotoOutput_Callbacks](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-camera-photooutput-callbacks) struct and used to report photo output errors.

**Since**: 11

**Parameters**

| Name | Description |
| --- | --- |
| [Camera_PhotoOutput](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-camera-camera-photooutput)* photoOutput | Pointer to the PhotoOutput instance that transfers the callback. |
| [Camera_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-camera-h#camera_errorcode) errorCode | Error code reported during photo output. |

**See also**

[CAMERA_SERVICE_FATAL_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-camera-h#camera_errorcode)

#### OH_PhotoOutput_CaptureEnd()

```
typedef void (*OH_PhotoOutput_CaptureEnd)(Camera_PhotoOutput* photoOutput, int32_t frameCount)
```

**Description**

Defines the callback invoked when the capture ends.

**Since**: 12

**Parameters**

| Name | Description |
| --- | --- |
| [Camera_PhotoOutput](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-camera-camera-photooutput)* photoOutput | Pointer to the PhotoOutput instance that transfers the callback. |
| int32_t frameCount | Number of frames to be included in the callback. |

#### OH_PhotoOutput_CaptureStartWithInfo()

```
typedef void (*OH_PhotoOutput_CaptureStartWithInfo)(Camera_PhotoOutput* photoOutput, Camera_CaptureStartInfo* Info)
```

**Description**

Defines the callback invoked when the capture starts.

**Since**: 12

**Parameters**

| Name | Description |
| --- | --- |
| [Camera_PhotoOutput](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-camera-camera-photooutput)* photoOutput | Pointer to the PhotoOutput instance that transfers the callback. |
| [Camera_CaptureStartInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-camera-camera-capturestartinfo)* Info | Pointer to the capture start information passed by the callback. |

#### OH_PhotoOutput_OnFrameShutterEnd()

```
typedef void (*OH_PhotoOutput_OnFrameShutterEnd)(Camera_PhotoOutput* photoOutput, Camera_FrameShutterInfo* Info)
```

**Description**

Defines the callback invoked when frame shutter ends.

**Since**: 12

**Parameters**

| Name | Description |
| --- | --- |
| [Camera_PhotoOutput](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-camera-camera-photooutput)* photoOutput | Pointer to the PhotoOutput instance that transfers the callback. |
| [Camera_FrameShutterInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-camera-camera-frameshutterinfo)* Info | Pointer to the frame shutter information. |

#### OH_PhotoOutput_CaptureReady()

```
typedef void (*OH_PhotoOutput_CaptureReady)(Camera_PhotoOutput* photoOutput)
```

**Description**

Defines the callback invoked when the camera is ready to take photos. When the callback is received, the next capture can be performed.

**Since**: 12

**Parameters**

| Name | Description |
| --- | --- |
| [Camera_PhotoOutput](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-camera-camera-photooutput)* photoOutput | Pointer to the PhotoOutput instance that transfers the callback. |

#### OH_PhotoOutput_EstimatedCaptureDuration()

```
typedef void (*OH_PhotoOutput_EstimatedCaptureDuration)(Camera_PhotoOutput* photoOutput, int64_t duration)
```

**Description**

Defines the callback for the estimated capture duration.

**Since**: 12

**Parameters**

| Name | Description |
| --- | --- |
| [Camera_PhotoOutput](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-camera-camera-photooutput)* photoOutput | Pointer to the PhotoOutput instance that transfers the callback. |
| int64_t duration | Estimated capture duration passed by the callback, measured in milliseconds. |

#### OH_PhotoOutput_PhotoAvailable()

```
typedef void (*OH_PhotoOutput_PhotoAvailable)(Camera_PhotoOutput* photoOutput, OH_PhotoNative* photo)
```

**Description**

Defines the callback invoked when a high-resolution photo is available.

**Since**: 12

**Parameters**

| Name | Description |
| --- | --- |
| [Camera_PhotoOutput](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-camera-camera-photooutput)* photoOutput | Pointer to the PhotoOutput instance that transfers the callback. |
| [OH_PhotoNative](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-camera-oh-photonative)* photo | Pointer to OH_PhotoNative passed by the callback. |

#### OH_PhotoOutput_PhotoAssetAvailable()

```
typedef void (*OH_PhotoOutput_PhotoAssetAvailable)(Camera_PhotoOutput* photoOutput, OH_MediaAsset* photoAsset)
```

**Description**

Defines the callback invoked when a photo asset is available.

**Since**: 12

**Parameters**

| Name | Description |
| --- | --- |
| [Camera_PhotoOutput](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-camera-camera-photooutput)* photoOutput | Pointer to the PhotoOutput instance that transfers the callback. |
| [OH_MediaAsset](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-mediaassetmanager-oh-mediaasset)* photoAsset | Pointer to the media asset passed by the callback. |

#### OH_PhotoOutput_RegisterCallback()

```
Camera_ErrorCode OH_PhotoOutput_RegisterCallback(Camera_PhotoOutput* photoOutput, PhotoOutput_Callbacks* callback)
```

**Description**

Registers a callback to listen for photo output events.

**Since**: 11

**Parameters**

| Name | Description |
| --- | --- |
| [Camera_PhotoOutput](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-camera-camera-photooutput)* photoOutput | Pointer to the target PhotoOutput instance. |
| [PhotoOutput_Callbacks](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-camera-photooutput-callbacks)* callback | Pointer to the target callback. |

**Returns**

| Type | Description |
| --- | --- |
| [Camera_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-camera-h#camera_errorcode) | **CAMERA_OK**: The operation is successful. **CAMERA_INVALID_ARGUMENT**: A parameter is missing or the parameter type is incorrect. |

#### OH_PhotoOutput_UnregisterCallback()

```
Camera_ErrorCode OH_PhotoOutput_UnregisterCallback(Camera_PhotoOutput* photoOutput, PhotoOutput_Callbacks* callback)
```

**Description**

Unregisters the callback used to listen for photo output events.

**Since**: 11

**Parameters**

| Name | Description |
| --- | --- |
| [Camera_PhotoOutput](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-camera-camera-photooutput)* photoOutput | Pointer to the target PhotoOutput instance. |
| [PhotoOutput_Callbacks](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-camera-photooutput-callbacks)* callback | Pointer to the target callback. |

**Returns**

| Type | Description |
| --- | --- |
| [Camera_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-camera-h#camera_errorcode) | **CAMERA_OK**: The operation is successful. **CAMERA_INVALID_ARGUMENT**: A parameter is missing or the parameter type is incorrect. |

#### OH_PhotoOutput_RegisterCaptureStartWithInfoCallback()

```
Camera_ErrorCode OH_PhotoOutput_RegisterCaptureStartWithInfoCallback(Camera_PhotoOutput* photoOutput, OH_PhotoOutput_CaptureStartWithInfo callback)
```

**Description**

Registers a callback to listen for capture start events.

**Since**: 12

**Parameters**

| Name | Description |
| --- | --- |
| [Camera_PhotoOutput](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-camera-camera-photooutput)* photoOutput | Pointer to the target PhotoOutput instance. |
| [OH_PhotoOutput_CaptureStartWithInfo](#oh_photooutput_capturestartwithinfo) callback | Target callback. |

**Returns**

| Type | Description |
| --- | --- |
| [Camera_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-camera-h#camera_errorcode) | **CAMERA_OK**: The operation is successful. **CAMERA_INVALID_ARGUMENT**: A parameter is missing or the parameter type is incorrect. |

#### OH_PhotoOutput_GetPhotoRotation()

```
Camera_ErrorCode OH_PhotoOutput_GetPhotoRotation(Camera_PhotoOutput* photoOutput, int deviceDegree, Camera_ImageRotation* imageRotation)
```

**Description**

Obtains the photo rotation angle.

**Since**: 12

**Parameters**

| Name | Description |
| --- | --- |
| [Camera_PhotoOutput](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-camera-camera-photooutput)* photoOutput | Pointer to the target PhotoOutput instance. |
| int deviceDegree | Rotation angle of the device. |
| [Camera_ImageRotation](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-camera-h#camera_imagerotation)* imageRotation | Pointer to the rotation angle of the photo. |

**Returns**

| Type | Description |
| --- | --- |
| [Camera_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-camera-h#camera_errorcode) | **CAMERA_OK**: The operation is successful. **CAMERA_INVALID_ARGUMENT**: A parameter is missing or the parameter type is incorrect. **CAMERA_SERVICE_FATAL_ERROR**: The camera service is abnormal. |

#### OH_PhotoOutput_GetPhotoRotationWithoutDeviceDegree()

```
Camera_ErrorCode OH_PhotoOutput_GetPhotoRotationWithoutDeviceDegree(Camera_PhotoOutput* photoOutput, Camera_ImageRotation* imageRotation)
```

**Description**

Obtains the photo rotation angle.

**Since**: 23

**Parameters**

| Name | Description |
| --- | --- |
| [Camera_PhotoOutput](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-camera-camera-photooutput)* photoOutput | Pointer to the target PhotoOutput instance. |
| [Camera_ImageRotation](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-camera-h#camera_imagerotation)* imageRotation | Pointer to the rotation angle of the photo. |

**Returns**

| Type | Description |
| --- | --- |
| [Camera_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-camera-h#camera_errorcode) | **CAMERA_OK**: The operation is successful. **CAMERA_INVALID_ARGUMENT**: A parameter is missing or the parameter type is incorrect. **CAMERA_SERVICE_FATAL_ERROR**: The camera service is abnormal. |

#### OH_PhotoOutput_UnregisterCaptureStartWithInfoCallback()

```
Camera_ErrorCode OH_PhotoOutput_UnregisterCaptureStartWithInfoCallback(Camera_PhotoOutput* photoOutput, OH_PhotoOutput_CaptureStartWithInfo callback)
```

**Description**

Unregisters the callback used to listen for capture start events.

**Since**: 12

**Parameters**

| Name | Description |
| --- | --- |
| [Camera_PhotoOutput](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-camera-camera-photooutput)* photoOutput | Pointer to the target PhotoOutput instance. |
| [OH_PhotoOutput_CaptureStartWithInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-photo-output-h#oh_photooutput_capturestartwithinfo) callback | Target callback. |

**Returns**

| Type | Description |
| --- | --- |
| [Camera_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-camera-h#camera_errorcode) | **CAMERA_OK**: The operation is successful. **CAMERA_INVALID_ARGUMENT**: A parameter is missing or the parameter type is incorrect. |

#### OH_PhotoOutput_RegisterCaptureEndCallback()

```
Camera_ErrorCode OH_PhotoOutput_RegisterCaptureEndCallback(Camera_PhotoOutput* photoOutput, OH_PhotoOutput_CaptureEnd callback)
```

**Description**

Registers a callback to listen for capture end events.

**Since**: 12

**Parameters**

| Name | Description |
| --- | --- |
| [Camera_PhotoOutput](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-camera-camera-photooutput)* photoOutput | Pointer to the target PhotoOutput instance. |
| [OH_PhotoOutput_CaptureEnd](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-photo-output-h#oh_photooutput_captureend) callback | Target callback. |

**Returns**

| Type | Description |
| --- | --- |
| [Camera_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-camera-h#camera_errorcode) | **CAMERA_OK**: The operation is successful. **CAMERA_INVALID_ARGUMENT**: A parameter is missing or the parameter type is incorrect. |

#### OH_PhotoOutput_UnregisterCaptureEndCallback()

```
Camera_ErrorCode OH_PhotoOutput_UnregisterCaptureEndCallback(Camera_PhotoOutput* photoOutput, OH_PhotoOutput_CaptureEnd callback)
```

**Description**

Unregisters the callback used to listen for capture end events.

**Since**: 12

**Parameters**

| Name | Description |
| --- | --- |
| [Camera_PhotoOutput](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-camera-camera-photooutput)* photoOutput | Pointer to the target PhotoOutput instance. |
| [OH_PhotoOutput_CaptureEnd](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-photo-output-h#oh_photooutput_captureend) callback | Target callback. |

**Returns**

| Type | Description |
| --- | --- |
| [Camera_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-camera-h#camera_errorcode) | **CAMERA_OK**: The operation is successful. **CAMERA_INVALID_ARGUMENT**: A parameter is missing or the parameter type is incorrect. |

#### OH_PhotoOutput_RegisterFrameShutterEndCallback()

```
Camera_ErrorCode OH_PhotoOutput_RegisterFrameShutterEndCallback(Camera_PhotoOutput* photoOutput, OH_PhotoOutput_OnFrameShutterEnd callback)
```

**Description**

Registers a callback to listen for frame shutter end events.

**Since**: 12

**Parameters**

| Name | Description |
| --- | --- |
| [Camera_PhotoOutput](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-camera-camera-photooutput)* photoOutput | Pointer to the target PhotoOutput instance. |
| [OH_PhotoOutput_OnFrameShutterEnd](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-photo-output-h#oh_photooutput_onframeshutterend) callback | Target callback. |

**Returns**

| Type | Description |
| --- | --- |
| [Camera_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-camera-h#camera_errorcode) | **CAMERA_OK**: The operation is successful. **CAMERA_INVALID_ARGUMENT**: A parameter is missing or the parameter type is incorrect. |

#### OH_PhotoOutput_UnregisterFrameShutterEndCallback()

```
Camera_ErrorCode OH_PhotoOutput_UnregisterFrameShutterEndCallback(Camera_PhotoOutput* photoOutput, OH_PhotoOutput_OnFrameShutterEnd callback)
```

**Description**

Unregisters the callback used to listen for frame shutter end events.

**Since**: 12

**Parameters**

| Name | Description |
| --- | --- |
| [Camera_PhotoOutput](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-camera-camera-photooutput)* photoOutput | Pointer to the target PhotoOutput instance. |
| [OH_PhotoOutput_OnFrameShutterEnd](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-photo-output-h#oh_photooutput_onframeshutterend) callback | Target callback. |

**Returns**

| Type | Description |
| --- | --- |
| [Camera_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-camera-h#camera_errorcode) | **CAMERA_OK**: The operation is successful. **CAMERA_INVALID_ARGUMENT**: A parameter is missing or the parameter type is incorrect. |

#### OH_PhotoOutput_RegisterCaptureReadyCallback()

```
Camera_ErrorCode OH_PhotoOutput_RegisterCaptureReadyCallback(Camera_PhotoOutput* photoOutput, OH_PhotoOutput_CaptureReady callback)
```

**Description**

Registers a callback to listen for camera ready events. When the callback is received, the next capture can be performed.

**Since**: 12

**Parameters**

| Name | Description |
| --- | --- |
| [Camera_PhotoOutput](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-camera-camera-photooutput)* photoOutput | Pointer to the target PhotoOutput instance. |
| [OH_PhotoOutput_CaptureReady](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-photo-output-h#oh_photooutput_captureready) callback | Target callback. |

**Returns**

| Type | Description |
| --- | --- |
| [Camera_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-camera-h#camera_errorcode) | **CAMERA_OK**: The operation is successful. **CAMERA_INVALID_ARGUMENT**: A parameter is missing or the parameter type is incorrect. |

#### OH_PhotoOutput_UnregisterCaptureReadyCallback()

```
Camera_ErrorCode OH_PhotoOutput_UnregisterCaptureReadyCallback(Camera_PhotoOutput* photoOutput, OH_PhotoOutput_CaptureReady callback)
```

**Description**

Unregisters the callback used to listen for camera ready events.

**Since**: 12

**Parameters**

| Name | Description |
| --- | --- |
| [Camera_PhotoOutput](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-camera-camera-photooutput)* photoOutput | Pointer to the target PhotoOutput instance. |
| [OH_PhotoOutput_CaptureReady](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-photo-output-h#oh_photooutput_captureready) callback | Target callback. |

**Returns**

| Type | Description |
| --- | --- |
| [Camera_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-camera-h#camera_errorcode) | **CAMERA_OK**: The operation is successful. **CAMERA_INVALID_ARGUMENT**: A parameter is missing or the parameter type is incorrect. |

#### OH_PhotoOutput_RegisterEstimatedCaptureDurationCallback()

```
Camera_ErrorCode OH_PhotoOutput_RegisterEstimatedCaptureDurationCallback(Camera_PhotoOutput* photoOutput, OH_PhotoOutput_EstimatedCaptureDuration callback)
```

**Description**

Registers a callback to listen for estimated capture duration events.

**Since**: 12

**Parameters**

| Name | Description |
| --- | --- |
| [Camera_PhotoOutput](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-camera-camera-photooutput)* photoOutput | Pointer to the target PhotoOutput instance. |
| [OH_PhotoOutput_EstimatedCaptureDuration](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-photo-output-h#oh_photooutput_estimatedcaptureduration) callback | Target callback. |

**Returns**

| Type | Description |
| --- | --- |
| [Camera_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-camera-h#camera_errorcode) | **CAMERA_OK**: The operation is successful. **CAMERA_INVALID_ARGUMENT**: A parameter is missing or the parameter type is incorrect. |

#### OH_PhotoOutput_UnregisterEstimatedCaptureDurationCallback()

```
Camera_ErrorCode OH_PhotoOutput_UnregisterEstimatedCaptureDurationCallback(Camera_PhotoOutput* photoOutput, OH_PhotoOutput_EstimatedCaptureDuration callback)
```

**Description**

Unregisters the callback used to listen for estimated capture duration events.

**Since**: 12

**Parameters**

| Name | Description |
| --- | --- |
| [Camera_PhotoOutput](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-camera-camera-photooutput)* photoOutput | Pointer to the target PhotoOutput instance. |
| [OH_PhotoOutput_EstimatedCaptureDuration](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-photo-output-h#oh_photooutput_estimatedcaptureduration) callback | Target callback. |

**Returns**

| Type | Description |
| --- | --- |
| [Camera_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-camera-h#camera_errorcode) | **CAMERA_OK**: The operation is successful. **CAMERA_INVALID_ARGUMENT**: A parameter is missing or the parameter type is incorrect. |

#### OH_PhotoOutput_RegisterPhotoAvailableCallback()

```
Camera_ErrorCode OH_PhotoOutput_RegisterPhotoAvailableCallback(Camera_PhotoOutput* photoOutput, OH_PhotoOutput_PhotoAvailable callback)
```

**Description**

Registers a callback to listen for photo availability events.

**Since**: 12

**Parameters**

| Name | Description |
| --- | --- |
| [Camera_PhotoOutput](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-camera-camera-photooutput)* photoOutput | Pointer to the target PhotoOutput instance. |
| [OH_PhotoOutput_PhotoAvailable](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-photo-output-h#oh_photooutput_photoavailable) callback | Target callback. |

**Returns**

| Type | Description |
| --- | --- |
| [Camera_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-camera-h#camera_errorcode) | **CAMERA_OK**: The operation is successful. **CAMERA_INVALID_ARGUMENT**: A parameter is missing or the parameter type is incorrect. **CAMERA_SERVICE_FATAL_ERROR**: The camera service is abnormal. |

#### OH_PhotoOutput_UnregisterPhotoAvailableCallback()

```
Camera_ErrorCode OH_PhotoOutput_UnregisterPhotoAvailableCallback(Camera_PhotoOutput* photoOutput, OH_PhotoOutput_PhotoAvailable callback)
```

**Description**

Unregisters the callback used to listen for photo availability events.

**Since**: 12

**Parameters**

| Name | Description |
| --- | --- |
| [Camera_PhotoOutput](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-camera-camera-photooutput)* photoOutput | Pointer to the target PhotoOutput instance. |
| [OH_PhotoOutput_PhotoAvailable](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-photo-output-h#oh_photooutput_photoavailable) callback | Target callback. |

**Returns**

| Type | Description |
| --- | --- |
| [Camera_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-camera-h#camera_errorcode) | **CAMERA_OK**: The operation is successful. **CAMERA_INVALID_ARGUMENT**: A parameter is missing or the parameter type is incorrect. **CAMERA_SERVICE_FATAL_ERROR**: The camera service is abnormal. |

#### OH_PhotoOutput_RegisterPhotoAssetAvailableCallback()

```
Camera_ErrorCode OH_PhotoOutput_RegisterPhotoAssetAvailableCallback(Camera_PhotoOutput* photoOutput, OH_PhotoOutput_PhotoAssetAvailable callback)
```

**Description**

Registers a callback to listen for photo asset availability events.

**Since**: 12

**Parameters**

| Name | Description |
| --- | --- |
| [Camera_PhotoOutput](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-camera-camera-photooutput)* photoOutput | Pointer to the target PhotoOutput instance. |
| [OH_PhotoOutput_PhotoAssetAvailable](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-photo-output-h#oh_photooutput_photoassetavailable) callback | Target callback. |

**Returns**

| Type | Description |
| --- | --- |
| [Camera_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-camera-h#camera_errorcode) | **CAMERA_OK**: The operation is successful. **CAMERA_INVALID_ARGUMENT**: A parameter is missing or the parameter type is incorrect. |

#### OH_PhotoOutput_UnregisterPhotoAssetAvailableCallback()

```
Camera_ErrorCode OH_PhotoOutput_UnregisterPhotoAssetAvailableCallback(Camera_PhotoOutput* photoOutput, OH_PhotoOutput_PhotoAssetAvailable callback)
```

**Description**

Unregisters the callback used to listen for photo asset availability events.

**Since**: 12

**Parameters**

| Name | Description |
| --- | --- |
| [Camera_PhotoOutput](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-camera-camera-photooutput)* photoOutput | Pointer to the target PhotoOutput instance. |
| [OH_PhotoOutput_PhotoAssetAvailable](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-photo-output-h#oh_photooutput_photoassetavailable) callback | Target callback. |

**Returns**

| Type | Description |
| --- | --- |
| [Camera_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-camera-h#camera_errorcode) | **CAMERA_OK**: The operation is successful. **CAMERA_INVALID_ARGUMENT**: A parameter is missing or the parameter type is incorrect. |

#### OH_PhotoOutput_Capture()

```
Camera_ErrorCode OH_PhotoOutput_Capture(Camera_PhotoOutput* photoOutput)
```

**Description**

Captures a photo.

This function must be called in prior to [OH_PreviewOutput_Release](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-preview-output-h#oh_previewoutput_release). Otherwise, photo capture fails.

**Since**: 11

**Parameters**

| Name | Description |
| --- | --- |
| [Camera_PhotoOutput](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-camera-camera-photooutput)* photoOutput | Pointer to the target PhotoOutput instance. |

**Returns**

| Type | Description |
| --- | --- |
| [Camera_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-camera-h#camera_errorcode) | **CAMERA_OK**: The operation is successful. **CAMERA_INVALID_ARGUMENT**: A parameter is missing or the parameter type is incorrect. **CAMERA_SESSION_NOT_RUNNING**: The capture session is not running. **CAMERA_SERVICE_FATAL_ERROR**: The camera service is abnormal. |

#### OH_PhotoOutput_Capture_WithCaptureSetting()

```
Camera_ErrorCode OH_PhotoOutput_Capture_WithCaptureSetting(Camera_PhotoOutput* photoOutput, Camera_PhotoCaptureSetting setting)
```

**Description**

Captures a photo with photographing parameters.

**Since**: 11

**Parameters**

| Name | Description |
| --- | --- |
| [Camera_PhotoOutput](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-camera-camera-photooutput)* photoOutput | Pointer to the target PhotoOutput instance. |
| [Camera_PhotoCaptureSetting](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-camera-camera-photocapturesetting) setting | Photographing parameters, which are defined in the [Camera_PhotoCaptureSetting](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-camera-camera-photocapturesetting) struct. |

**Returns**

| Type | Description |
| --- | --- |
| [Camera_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-camera-h#camera_errorcode) | **CAMERA_OK**: The operation is successful. **CAMERA_INVALID_ARGUMENT**: A parameter is missing or the parameter type is incorrect. **CAMERA_SESSION_NOT_RUNNING**: The capture session is not running. **CAMERA_SERVICE_FATAL_ERROR**: The camera service is abnormal. |

#### OH_PhotoOutput_Release()

```
Camera_ErrorCode OH_PhotoOutput_Release(Camera_PhotoOutput* photoOutput)
```

**Description**

Releases a PhotoOutput instance.

**Since**: 11

**Parameters**

| Name | Description |
| --- | --- |
| [Camera_PhotoOutput](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-camera-camera-photooutput)* photoOutput | Pointer to the target PhotoOutput instance. |

**Returns**

| Type | Description |
| --- | --- |
| [Camera_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-camera-h#camera_errorcode) | **CAMERA_OK**: The operation is successful. **CAMERA_INVALID_ARGUMENT**: A parameter is missing or the parameter type is incorrect. **CAMERA_SERVICE_FATAL_ERROR**: The camera service is abnormal. |

#### OH_PhotoOutput_IsMirrorSupported()

```
Camera_ErrorCode OH_PhotoOutput_IsMirrorSupported(Camera_PhotoOutput* photoOutput, bool* isSupported)
```

**Description**

Checks whether mirroring is supported.

**Since**: 11

**Parameters**

| Name | Description |
| --- | --- |
| [Camera_PhotoOutput](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-camera-camera-photooutput)* photoOutput | Pointer to the target PhotoOutput instance. |
| bool* isSupported | Pointer to the check result for the support of mirroring. **true** if supported, **false** otherwise. |

**Returns**

| Type | Description |
| --- | --- |
| [Camera_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-camera-h#camera_errorcode) | **CAMERA_OK**: The operation is successful. **CAMERA_INVALID_ARGUMENT**: A parameter is missing or the parameter type is incorrect. **CAMERA_SERVICE_FATAL_ERROR**: The camera service is abnormal. |

#### OH_PhotoOutput_EnableMirror()

```
Camera_ErrorCode OH_PhotoOutput_EnableMirror(Camera_PhotoOutput* photoOutput, bool enabled)
```

**Description**

Enables dynamic photo capture.

**Since**: 13

**Parameters**

| Name | Description |
| --- | --- |
| [Camera_PhotoOutput](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-camera-camera-photooutput)* photoOutput | Pointer to the target PhotoOutput instance. |
| bool enabled | Whether to enable or disable dynamic photo capture. **true** to enable, **false** otherwise. |

**Returns**

| Type | Description |
| --- | --- |
| [Camera_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-camera-h#camera_errorcode) | **CAMERA_OK**: The operation is successful. **CAMERA_INVALID_ARGUMENT**: A parameter is missing or the parameter type is incorrect. **CAMERA_SERVICE_FATAL_ERROR**: The camera service is abnormal. |

#### OH_PhotoOutput_GetActiveProfile()

```
Camera_ErrorCode OH_PhotoOutput_GetActiveProfile(Camera_PhotoOutput* photoOutput, Camera_Profile** profile)
```

**Description**

Obtains the profile of a PhotoOutput instance.

**Since**: 12

**Parameters**

| Name | Description |
| --- | --- |
| [Camera_PhotoOutput](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-camera-camera-photooutput)* photoOutput | Pointer to the target PhotoOutput instance. |
| [Camera_Profile](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-camera-camera-profile)** profile | Double pointer to the photo output profile obtained. |

**Returns**

| Type | Description |
| --- | --- |
| [Camera_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-camera-h#camera_errorcode) | **CAMERA_OK**: The operation is successful. **CAMERA_INVALID_ARGUMENT**: A parameter is missing or the parameter type is incorrect. **CAMERA_SERVICE_FATAL_ERROR**: The camera service is abnormal. |

#### OH_PhotoOutput_DeleteProfile()

```
Camera_ErrorCode OH_PhotoOutput_DeleteProfile(Camera_Profile* profile)
```

**Description**

Deletes the profile of a PhotoOutput instance.

**Since**: 12

**Parameters**

| Name | Description |
| --- | --- |
| [Camera_Profile](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-camera-camera-profile)* profile | Pointer to the target PhotoOutput instance. |

**Returns**

| Type | Description |
| --- | --- |
| [Camera_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-camera-h#camera_errorcode) | **CAMERA_OK**: The operation is successful. **CAMERA_INVALID_ARGUMENT**: A parameter is missing or the parameter type is incorrect. |

#### OH_PhotoOutput_IsMovingPhotoSupported()

```
Camera_ErrorCode OH_PhotoOutput_IsMovingPhotoSupported(Camera_PhotoOutput* photoOutput, bool* isSupported)
```

**Description**

Checks whether moving photos are supported.

**Since**: 12

**Parameters**

| Name | Description |
| --- | --- |
| [Camera_PhotoOutput](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-camera-camera-photooutput)* photoOutput | Pointer to the target PhotoOutput instance. |
| bool* isSupported | Pointer to the check result for the support of moving photos. **true** if supported, **false** otherwise. |

**Returns**

| Type | Description |
| --- | --- |
| [Camera_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-camera-h#camera_errorcode) | **CAMERA_OK**: The operation is successful. **CAMERA_INVALID_ARGUMENT**: A parameter is missing or the parameter type is incorrect. **CAMERA_SERVICE_FATAL_ERROR**: The camera service is abnormal. |

#### OH_PhotoOutput_EnableMovingPhoto()

```
Camera_ErrorCode OH_PhotoOutput_EnableMovingPhoto(Camera_PhotoOutput* photoOutput, bool enabled)
```

**Description**

Enables or disables moving photos.

**Since**: 12

**Parameters**

| Name | Description |
| --- | --- |
| [Camera_PhotoOutput](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-camera-camera-photooutput)* photoOutput | Pointer to the target PhotoOutput instance. |
| bool enabled | Whether to enable moving photos. **true** to enable, **false** otherwise. |

**Returns**

| Type | Description |
| --- | --- |
| [Camera_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-camera-h#camera_errorcode) | **CAMERA_OK**: The operation is successful. **CAMERA_INVALID_ARGUMENT**: A parameter is missing or the parameter type is incorrect. **CAMERA_SERVICE_FATAL_ERROR**: The camera service is abnormal. |

#### OH_PhotoOutput_IsPhotoQualityPrioritizationSupported()

```
Camera_ErrorCode OH_PhotoOutput_IsPhotoQualityPrioritizationSupported(Camera_PhotoOutput* photoOutput, Camera_PhotoQualityPrioritization qualityPrioritization, bool* isSupported)
```

**Description**

Checks whether the specified photo quality prioritization strategy is supported.

**Since**: 21

**Parameters**

| Name | Description |
| --- | --- |
| [Camera_PhotoOutput](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-camera-camera-photooutput)* photoOutput | Pointer to the target PhotoOutput instance. |
| [Camera_PhotoQualityPrioritization](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-camera-h#camera_photoqualityprioritization) qualityPrioritization | Photo quality prioritization strategy. |
| bool* isSupported | Pointer to the check result for the support of the specified photo quality prioritization strategy. **true** if supported, **false** otherwise. |

**Returns**

| Type | Description |
| --- | --- |
| [Camera_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-camera-h#camera_errorcode) | **CAMERA_OK**: The operation is successful. **CAMERA_INVALID_ARGUMENT**: A parameter is missing or the parameter type is incorrect. **CAMERA_SERVICE_FATAL_ERROR**: The camera service is abnormal. |

#### OH_PhotoOutput_SetPhotoQualityPrioritization()

```
Camera_ErrorCode OH_PhotoOutput_SetPhotoQualityPrioritization(Camera_PhotoOutput* photoOutput, Camera_PhotoQualityPrioritization qualityPrioritization)
```

**Description**

Sets the photo quality prioritization strategy.

**Since**: 21

**Parameters**

| Name | Description |
| --- | --- |
| [Camera_PhotoOutput](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-camera-camera-photooutput)* photoOutput | Pointer to the target PhotoOutput instance. |
| [Camera_PhotoQualityPrioritization](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-camera-h#camera_photoqualityprioritization) qualityPrioritization | Photo quality prioritization strategy. |

**Returns**

| Type | Description |
| --- | --- |
| [Camera_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-camera-h#camera_errorcode) | **CAMERA_OK**: The operation is successful. **CAMERA_INVALID_ARGUMENT**: A parameter is missing or the parameter type is incorrect. **CAMERA_OPERATION_NOT_ALLOWED**: The operation is not allowed. **CAMERA_SERVICE_FATAL_ERROR**: The camera service is abnormal. |

#### OH_PhotoOutput_IsAutoExtendedGainmapDeliverySupported()

```
bool OH_PhotoOutput_IsAutoExtendedGainmapDeliverySupported(const Camera_PhotoOutput* photoOutput)
```

**Description**

Checks whether the delivery of an automatically extended gain map is supported.

**Since**: 26.0.0

**Parameters**

| Name | Description |
| --- | --- |
| [const Camera_PhotoOutput](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-camera-camera-photooutput)* photoOutput | **photoOutput** instance used to check whether the delivery of an automatically extended gain map is supported. |

**Returns**

| Type | Description |
| --- | --- |
| bool | Whether the delivery of an automatically extended gain map is supported. The value **true** indicates it is supported, and **false** indicates otherwise. |

#### OH_PhotoOutput_EnableAutoExtendedGainmapDelivery()

```
Camera_ErrorCode OH_PhotoOutput_EnableAutoExtendedGainmapDelivery(Camera_PhotoOutput* photoOutput, bool enabled)
```

**Description**

Enables or disables the delivery of an automatically extended gain map.

**Since**: 26.0.0

**Parameters**

| Name | Description |
| --- | --- |
| [Camera_PhotoOutput](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-camera-camera-photooutput)* photoOutput | **photoOutput** instance used to enable or disable the delivery of an automatically extended gain map. |
| bool enabled | Whether to enable the delivery of an automatically extended gain map. The value **true** indicates it is enabled, and **false** indicates it is disabled. |

**Returns**

| Type | Description |
| --- | --- |
| [Camera_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-camera-h#camera_errorcode) | **CAMERA_OK**: The operation is successful. **CAMERA_INVALID_ARGUMENT**: A parameter is missing or the parameter type is incorrect. **CAMERA_OPERATION_NOT_ALLOWED**: The operation is not allowed. **CAMERA_SESSION_NOT_CONFIG**: The session is not configured. **CAMERA_SERVICE_FATAL_ERROR**: The camera service is abnormal. |

#### OH_PhotoOutput_CreatePhotoCaptureSettingExt()

```
Camera_ErrorCode OH_PhotoOutput_CreatePhotoCaptureSettingExt(Camera_PhotoOutput* photoOutput, OH_Camera_PhotoCaptureSettingExt** setting)
```

**Description**

Creates a **PhotoCaptureSettingExt** instance.

**Since**: 26.0.0

**Parameters**

| Name | Description |
| --- | --- |
| [Camera_PhotoOutput](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-camera-camera-photooutput)* photoOutput | **photoOutput** instance. |
| [OH_Camera_PhotoCaptureSettingExt](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-camera-camera-photocapturesettingext)** setting | If the method is called successfully, **setting** is a pointer to the **OH_Camera_PhotoCaptureSettingExt** instance created. |

**Returns**

| Type | Description |
| --- | --- |
| [Camera_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-camera-h#camera_errorcode) | **CAMERA_OK**: The operation is successful. **CAMERA_INVALID_ARGUMENT**: A parameter is missing or the parameter type is incorrect. **CAMERA_SERVICE_FATAL_ERROR**: The camera service is abnormal. |

#### OH_PhotoOutput_DestroyPhotoCaptureSettingExt()

```
Camera_ErrorCode OH_PhotoOutput_DestroyPhotoCaptureSettingExt(OH_Camera_PhotoCaptureSettingExt* setting)
```

**Description**

Destroys an instance of the extended photo capture settings object.

**Since**: 26.0.0

**Parameters**

| Name | Description |
| --- | --- |
| [OH_Camera_PhotoCaptureSettingExt](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-camera-camera-photocapturesettingext)* setting | Pointer to the **PhotoCaptureSettingExt** instance. |

**Returns**

| Type | Description |
| --- | --- |
| [Camera_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-camera-h#camera_errorcode) | **CAMERA_OK**: The operation is successful. **CAMERA_INVALID_ARGUMENT**: A parameter is missing or the parameter type is incorrect. |

#### OH_PhotoCaptureSettingExt_SetImageRotation()

```
Camera_ErrorCode OH_PhotoCaptureSettingExt_SetImageRotation(OH_Camera_PhotoCaptureSettingExt* photoCaptureSettingExt, Camera_ImageRotation rotation)
```

**Description**

Sets the image rotation angle in the photo capture setting extension.

**Since**: 26.0.0

**Parameters**

| Name | Description |
| --- | --- |
| [OH_Camera_PhotoCaptureSettingExt](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-camera-camera-photocapturesettingext)* photoCaptureSettingExt | Pointer to the **PhotoCaptureSettingExt** instance. |
| [Camera_ImageRotation](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-camera-h#camera_imagerotation) rotation | Image rotation angle, which is defined in [Camera_ImageRotation](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-camera-h#camera_imagerotation). |

**Returns**

| Type | Description |
| --- | --- |
| [Camera_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-camera-h#camera_errorcode) | **CAMERA_OK**: The operation is successful. **CAMERA_INVALID_ARGUMENT**: A parameter is missing or the parameter type is incorrect. **CAMERA_OPERATION_NOT_ALLOWED**: The operation is not allowed. |

#### OH_PhotoCaptureSettingExt_SetLocation()

```
Camera_ErrorCode OH_PhotoCaptureSettingExt_SetLocation(OH_Camera_PhotoCaptureSettingExt* photoCaptureSettingExt, Camera_Location location)
```

**Description**

Sets the image location information in the photo capture setting extension.

**Since**: 26.0.0

**Parameters**

| Name | Description |
| --- | --- |
| [OH_Camera_PhotoCaptureSettingExt](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-camera-camera-photocapturesettingext)* photoCaptureSettingExt | Pointer to the **PhotoCaptureSettingExt** instance. |
| [Camera_Location](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-camera-camera-location) location | Image location, which is defined in **Camera_Location**. |

**Returns**

| Type | Description |
| --- | --- |
| [Camera_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-camera-h#camera_errorcode) | **CAMERA_OK**: The operation is successful. **CAMERA_INVALID_ARGUMENT**: A parameter is missing or the parameter type is incorrect. **CAMERA_OPERATION_NOT_ALLOWED**: The operation is not allowed. |

#### OH_PhotoCaptureSettingExt_SetMirror()

```
Camera_ErrorCode OH_PhotoCaptureSettingExt_SetMirror(OH_Camera_PhotoCaptureSettingExt* photoCaptureSettingExt, bool mirror)
```

**Description**

Sets the mirror effect in the photo capture setting extension.

**Since**: 26.0.0

**Parameters**

| Name | Description |
| --- | --- |
| [OH_Camera_PhotoCaptureSettingExt](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-camera-camera-photocapturesettingext)* photoCaptureSettingExt | Pointer to the **PhotoCaptureSettingExt** instance. |
| bool mirror | Whether to enable the mirror effect. The value **true** means it is enabled, and the value **false** means it is disabled. |

**Returns**

| Type | Description |
| --- | --- |
| [Camera_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-camera-h#camera_errorcode) | **CAMERA_OK**: The operation is successful. **CAMERA_INVALID_ARGUMENT**: A parameter is missing or the parameter type is incorrect. **CAMERA_OPERATION_NOT_ALLOWED**: The operation is not allowed. |

#### OH_PhotoCaptureSettingExt_SetCompressionQuality()

```
Camera_ErrorCode OH_PhotoCaptureSettingExt_SetCompressionQuality(OH_Camera_PhotoCaptureSettingExt* photoCaptureSettingExt, uint8_t compressionQuality)
```

**Description**

Sets the image compression quality in the photo capture setting extension.

**Since**: 26.0.0

**Parameters**

| Name | Description |
| --- | --- |
| [OH_Camera_PhotoCaptureSettingExt](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-camera-camera-photocapturesettingext)* photoCaptureSettingExt | Pointer to the **PhotoCaptureSettingExt** instance. |
| uint8_t compressionQuality | Image compression quality. The value range is (1, 100). A larger value indicates higher image quality. The value **1** indicates the lowest quality, and the value **100** indicates the highest quality. |

**Returns**

| Type | Description |
| --- | --- |
| [Camera_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-camera-h#camera_errorcode) | **CAMERA_OK**: The operation is successful. **CAMERA_INVALID_ARGUMENT**: A parameter is missing or the parameter type is incorrect. **CAMERA_OPERATION_NOT_ALLOWED**: The operation is not allowed. |

#### OH_PhotoOutput_Capture_WithCaptureSettingExt()

```
Camera_ErrorCode OH_PhotoOutput_Capture_WithCaptureSettingExt(Camera_PhotoOutput* photoOutput, OH_Camera_PhotoCaptureSettingExt* setting)
```

**Description**

Use the photo capture setting extension to take photos.

**Since**: 26.0.0

**Parameters**

| Name | Description |
| --- | --- |
| [Camera_PhotoOutput](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-camera-camera-photooutput)* photoOutput | Pointer to the target **PhotoOutput** instance. |
| [OH_Camera_PhotoCaptureSettingExt](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-camera-camera-photocapturesettingext)* setting | Pointer to the **PhotoCaptureSettingExt** instance. |

**Returns**

| Type | Description |
| --- | --- |
| [Camera_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-camera-h#camera_errorcode) | **CAMERA_OK**: The operation is successful. **CAMERA_INVALID_ARGUMENT**: A parameter is missing or the parameter type is incorrect. **CAMERA_SESSION_NOT_RUNNING**: The capture session is not running. **CAMERA_SERVICE_FATAL_ERROR**: The camera service is abnormal. |

#### OH_PhotoOutput_IsAutoAuxiliaryPhotoDeliverySupported()

```
Camera_ErrorCode OH_PhotoOutput_IsAutoAuxiliaryPhotoDeliverySupported(const Camera_PhotoOutput* photoOutput, OH_Camera_AuxiliaryPhotoType auxPhotoType, bool* isSupported)
```

**Description**

Checks whether the device supports automatic auxiliary image output for photo capture.

**Since:** 26.0.1

**Parameters**

| Name | Description |
| --- | --- |
| const [Camera_PhotoOutput](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-camera-camera-photooutput)* photoOutput | Pointer to the target **PhotoOutput** instance. |
| [OH_Camera_AuxiliaryPhotoType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-camera-h#oh_camera_auxiliaryphototype) auxPhotoType | Target auxiliary image type. |
| bool* isSupported | Pointer to the check result, indicating whether automatic auxiliary image output is supported. true indicates supported, and false indicates not supported. |

**Return**

| Type | Description |
| --- | --- |
| [Camera_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-camera-h#camera_errorcode) | **CAMERA_OK**: The operation is successful. **CAMERA_INVALID_ARGUMENT**: A parameter is missing or the parameter type is incorrect. **CAMERA_ERROR_PARAM_OUT_OF_RANGE**: A parameter is out of range. **CAMERA_SERVICE_FATAL_ERROR**: The camera service is abnormal. |

#### OH_PhotoOutput_SetAutoAuxiliaryPhotosDeliveryEnabled()

```
Camera_ErrorCode OH_PhotoOutput_SetAutoAuxiliaryPhotosDeliveryEnabled(Camera_PhotoOutput* photoOutput, const OH_Camera_AuxiliaryPhotoType* auxPhotoTypes, uint32_t size, bool enable)
```

**Description**

Enables or disables automatic photo return of the specified types of auxiliary images.

**Since:** 26.0.1

**Parameters**

| Name | Description |
| --- | --- |
| [Camera_PhotoOutput](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-camera-camera-photooutput)* photoOutput | Pointer to the target PhotoOutput instance. |
| const [OH_Camera_AuxiliaryPhotoType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-camera-h#oh_camera_auxiliaryphototype)* auxPhotoTypes | Pointer to the array of target auxiliary image types. |
| uint32_t size | Size of the auxiliary image type array (number of elements). |
| bool enable | Whether to enable automatic photo return of the specified auxiliary image types. The value **true** indicates enabled, and **false** indicates disabled. |

**Return**

| Type | Description |
| --- | --- |
| [Camera_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-camera-h#camera_errorcode) | **CAMERA_OK**: The operation is successful. **CAMERA_INVALID_ARGUMENT**: A parameter is missing or the parameter type is incorrect. **CAMERA_ERROR_PARAM_OUT_OF_RANGE**: The parameter is out of range. **CAMERA_SERVICE_FATAL_ERROR**: The camera service is abnormal. |
