---
title: "Enums"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-camera-e
fileName: arkts-apis-camera-e
lang: en
section: "Guides and API references > API references > Media > Camera Kit > ArkTS APIs > @ohos.multimedia.camera (Camera Management)"
updated: "2026-12-02 11:54:44"
---
# Enums

The initial APIs of this module are supported since API version 10. Newly added APIs will be marked with a superscript to indicate their earliest API version.

#### CameraPosition

Enumerates the camera positions.

**Atomic service API**: This API can be used in atomic services since API version 12.

**System capability**: SystemCapability.Multimedia.Camera.Core

| Name | Value | Description |
| --- | --- | --- |
| CAMERA_POSITION_UNSPECIFIED | 0 | A camera that does not have a fixed orientation relative to the device screen. |
| CAMERA_POSITION_BACK | 1 | Rear camera. |
| CAMERA_POSITION_FRONT | 2 | Front camera. |
| CAMERA_POSITION_FOLD_INNER(deprecated) | 3 | Folded camera. This API is supported since API version 11 and deprecated since API version 12. |

#### CameraType

Enumerates the camera types.

**Atomic service API**: This API can be used in atomic services since API version 19.

**System capability**: SystemCapability.Multimedia.Camera.Core

| Name | Value | Description |
| --- | --- | --- |
| CAMERA_TYPE_DEFAULT | 0 | Default camera type. |
| CAMERA_TYPE_WIDE_ANGLE | 1 | Wide camera. |
| CAMERA_TYPE_ULTRA_WIDE | 2 | Ultra-wide camera. |
| CAMERA_TYPE_TELEPHOTO | 3 | Telephoto camera. |
| CAMERA_TYPE_TRUE_DEPTH | 4 | Camera with depth of field information. |

#### ConnectionType

Enumerates the camera connection types.

**Atomic service API**: This API can be used in atomic services since API version 19.

**System capability**: SystemCapability.Multimedia.Camera.Core

| Name | Value | Description |
| --- | --- | --- |
| CAMERA_CONNECTION_BUILT_IN | 0 | Built-in camera. |
| CAMERA_CONNECTION_USB_PLUGIN | 1 | Camera connected using USB. |
| CAMERA_CONNECTION_REMOTE | 2 | Remote camera. |

#### HostDeviceType15+

Enumerates the remote camera types.

**System capability**: SystemCapability.Multimedia.Camera.Core

| Name | Value | Description |
| --- | --- | --- |
| UNKNOWN_TYPE | 0 | Unknown device type. **Atomic service API**: This API can be used in atomic services since API version 19. |
| PHONE | 0x0E | Phone device. **Atomic service API**: This API can be used in atomic services since API version 19. |
| TABLET | 0x11 | Tablet device. **Atomic service API**: This API can be used in atomic services since API version 19. |
| GLASSES | 0xA31 | Glasses device. **Since:** 26.0.1 **Model restriction:** This API can be used only in the stage model. **Atomic service API**: This API can be used in atomic services since API version 26.0.1. |

#### CameraStatus

Enumerates the camera statuses.

**Atomic service API**: This API can be used in atomic services since API version 19.

**System capability**: SystemCapability.Multimedia.Camera.Core

| Name | Value | Description |
| --- | --- | --- |
| CAMERA_STATUS_APPEAR | 0 | A camera appears. |
| CAMERA_STATUS_DISAPPEAR | 1 | The camera disappears. |
| CAMERA_STATUS_AVAILABLE | 2 | The camera is available. |
| CAMERA_STATUS_UNAVAILABLE | 3 | The camera is unavailable. |

#### FoldStatus12+

Enumerates the fold states available for a foldable device.

**Atomic service API**: This API can be used in atomic services since API version 19.

**System capability**: SystemCapability.Multimedia.Camera.Core

| Name | Value | Description |
| --- | --- | --- |
| NON_FOLDABLE | 0 | The device is not foldable. |
| EXPANDED | 1 | The device is fully unfolded. |
| FOLDED | 2 | The device is folded. |

#### SceneMode11+

Enumerates the camera scene modes.

**Atomic service API**: This API can be used in atomic services since API version 19.

**System capability**: SystemCapability.Multimedia.Camera.Core

| Name | Value | Description |
| --- | --- | --- |
| NORMAL_PHOTO | 1 | Normal photo mode. For details, see [PhotoSession](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-camera-photosession). |
| NORMAL_VIDEO | 2 | Normal record mode. For details, see [VideoSession](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-camera-videosession). |
| SECURE_PHOTO12+ | 12 | Secure mode. For details, see [SecureSession](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-camera-securesession). |

#### CameraErrorCode

Enumerates the camera error codes,

which are returned when an API call is incorrect or the **on()** API is used to listen for the error status.

**System capability**: SystemCapability.Multimedia.Camera.Core

| Name | Value | Description |
| --- | --- | --- |
| INVALID_ARGUMENT | 7400101 | A parameter is missing or the parameter type is incorrect. **Atomic service API**: This API can be used in atomic services since API version 19. |
| OPERATION_NOT_ALLOWED | 7400102 | The operation is not allowed. **Atomic service API**: This API can be used in atomic services since API version 19. |
| SESSION_NOT_CONFIG | 7400103 | The session is not configured. **Atomic service API**: This API can be used in atomic services since API version 19. |
| SESSION_NOT_RUNNING | 7400104 | The session is not running. **Atomic service API**: This API can be used in atomic services since API version 19. |
| SESSION_CONFIG_LOCKED | 7400105 | The session configuration is locked. **Atomic service API**: This API can be used in atomic services since API version 19. |
| DEVICE_SETTING_LOCKED | 7400106 | The device setting is locked. **Atomic service API**: This API can be used in atomic services since API version 19. |
| CONFLICT_CAMERA | 7400107 | The device is already started. **Atomic service API**: This API can be used in atomic services since API version 19. |
| DEVICE_DISABLED | 7400108 | The camera is disabled for security reasons. **Atomic service API**: This API can be used in atomic services since API version 19. |
| DEVICE_PREEMPTED | 7400109 | The camera is preempted. **Atomic service API**: This API can be used in atomic services since API version 19. |
| UNRESOLVED_CONFLICTS_WITH_CURRENT_CONFIGURATIONS12+ | 7400110 | The configuration conflicts with the current configuration. **Atomic service API**: This API can be used in atomic services since API version 19. |
| UNSUPPORTED_MULTI_CAMERA_COMBINATION | 7400113 | Unsupported multi-camera combination. **Since:** 26.0.1 **Model restriction:** This API can be used only in the stage model. **Atomic service API:** This API can be used in atomic services since API version 26.0.1. |
| PARAM_OUT_OF_RANGE | 7400115 | Parameter out of range. **Since:** 26.0.1 **Model restriction:** This API can be used only in the stage model. **Atomic service API:** This API can be used in atomic services since API version 26.0.1. |
| SERVICE_FATAL_ERROR | 7400201 | The camera service is abnormal. **Atomic service API**: This API can be used in atomic services since API version 19. |

#### TorchMode11+

Enumerates the flashlight modes.

**Atomic service API**: This API can be used in atomic services since API version 19.

**System capability**: SystemCapability.Multimedia.Camera.Core

| Name | Value | Description |
| --- | --- | --- |
| OFF | 0 | The flashlight is off. |
| ON | 1 | The flashlight is on. |
| AUTO | 2 | The system automatically adjusts the flashlight brightness according to the environment. |

#### CameraFormat

Enumerates the camera output formats.

**System capability**: SystemCapability.Multimedia.Camera.Core

| Name | Value | Description |
| --- | --- | --- |
| CAMERA_FORMAT_RGBA_8888 | 3 | RGBA_8888 image. **Atomic service API**: This API can be used in atomic services since API version 19. |
| CAMERA_FORMAT_YUV_420_SP | 1003 | YUV_420_SP image, which corresponds to the NV21 image. **Atomic service API**: This API can be used in atomic services since API version 19. |
| CAMERA_FORMAT_JPEG | 2000 | JPEG image. **Atomic service API**: This API can be used in atomic services since API version 19. |
| CAMERA_FORMAT_YCBCR_P01011+ | 2001 | YCBCR_P010 image. **Atomic service API**: This API can be used in atomic services since API version 19. |
| CAMERA_FORMAT_YCRCB_P01011+ | 2002 | YCRCB_P010 image. **Atomic service API**: This API can be used in atomic services since API version 19. |
| CAMERA_FORMAT_HEIC13+ | 2003 | HEIF image. **Atomic service API**: This API can be used in atomic services since API version 19. |
| CAMERA_FORMAT_DNG24+ | 4 | Digital Negative (DNG) image. **Atomic service API**: This API can be used in atomic services since API version 24. |
| CAMERA_FORMAT_DNG_XDRAW | 5 | Enhanced image in DNG format. **Since**: 26.0.0 **Atomic service API**: This API can be used in atomic services since API version 26.0.0. |

#### VideoCodecType13+

Enumerates the video codec types.

**Atomic service API**: This API can be used in atomic services since API version 19.

**System capability**: SystemCapability.Multimedia.Camera.Core

| Name | Value | Description |
| --- | --- | --- |
| AVC | 0 | AVC. |
| HEVC | 1 | HEVC. |

#### CameraConcurrentType18+

Enumerates the camera concurrency types.

**Atomic service API**: This API can be used in atomic services since API version 19.

**System capability**: SystemCapability.Multimedia.Camera.Core

| Name | Value | Description |
| --- | --- | --- |
| CAMERA_LIMITED_CAPABILITY | 0 | Limited camera concurrency. |
| CAMERA_FULL_CAPABILITY | 1 | Full camera concurrency. |

#### ImageRotation

Enumerates the image rotation angles.

**Atomic service API**: This API can be used in atomic services since API version 19.

**System capability**: SystemCapability.Multimedia.Camera.Core

| Name | Value | Description |
| --- | --- | --- |
| ROTATION_0 | 0 | The image rotates 0 degrees. |
| ROTATION_90 | 90 | The image rotates 90 degrees. |
| ROTATION_180 | 180 | The image rotates 180 degrees. |
| ROTATION_270 | 270 | The image rotates 270 degrees. |

#### QualityLevel

Enumerates the image quality levels.

**Atomic service API**: This API can be used in atomic services since API version 19.

**System capability**: SystemCapability.Multimedia.Camera.Core

| Name | Value | Description |
| --- | --- | --- |
| QUALITY_LEVEL_HIGH | 0 | High image quality. |
| QUALITY_LEVEL_MEDIUM | 1 | Medium image quality. |
| QUALITY_LEVEL_LOW | 2 | Low image quality. |

#### MetadataObjectType

Enumerates the types of metadata objects used for camera detection.

**System capability**: SystemCapability.Multimedia.Camera.Core

| Name | Value | Description |
| --- | --- | --- |
| FACE_DETECTION | 0 | Metadata object used for face detection. **Atomic service API**: This API can be used in atomic services since API version 19. |
| HUMAN_BODY23+ | 1 | Metadata object used for body detection. **Atomic service API**: This API can be used in atomic services since API version 23. |
| CAT_FACE | 2 | Metadata object used for cat face detection. **Since**: 26.0.0 **Atomic service API**: This API can be used in atomic services since API version 26.0.0. |
| CAT_BODY | 3 | Metadata object used for cat body detection. **Since**: 26.0.0 **Atomic service API**: This API can be used in atomic services since API version 26.0.0. |
| DOG_FACE | 4 | Metadata object used for dog face detection. **Since**: 26.0.0 **Atomic service API**: This API can be used in atomic services since API version 26.0.0. |
| DOG_BODY | 5 | Metadata object used for dog body detection. **Since**: 26.0.0 **Atomic service API**: This API can be used in atomic services since API version 26.0.0. |
| SALIENT_DETECTION | 6 | Metadata object used for salient detection. **Since**: 26.0.0 **Atomic service API**: This API can be used in atomic services since API version 26.0.0. |
| BAR_CODE_DETECTION | 7 | Metadata object used for QR code detection. **Since**: 26.0.0 **Atomic service API**: This API can be used in atomic services since API version 26.0.0. |
| BASIC_FACE_DETECTION | 8 | Metadata object for basic face detection. **Since**: 26.0.0 **Atomic service API**: This API can be used in atomic services since API version 26.0.0. |

#### Emotion

Enumerates the types of emotions in the detected human face information.

**Since**: 26.0.0

**Atomic service API**: This API can be used in atomic services since API version 26.0.0.

**System capability**: SystemCapability.Multimedia.Camera.Core

| Name | Value | Description |
| --- | --- | --- |
| NEUTRAL | 0 | Neutral. |
| SADNESS | 1 | Sad. |
| SMILE | 2 | Smile. |
| SURPRISE | 3 | Surprise. |

#### FlashMode

Enumerates the flash modes.

**Atomic service API**: This API can be used in atomic services since API version 19.

**System capability**: SystemCapability.Multimedia.Camera.Core

| Name | Value | Description |
| --- | --- | --- |
| FLASH_MODE_CLOSE | 0 | The flash is off. |
| FLASH_MODE_OPEN | 1 | The flash is on. |
| FLASH_MODE_AUTO | 2 | The flash mode is auto, indicating that the flash fires automatically depending on the photo capture conditions. |
| FLASH_MODE_ALWAYS_OPEN | 3 | The flash is steady on. |

#### ExposureMode

Enumerates the exposure modes.

**System capability**: SystemCapability.Multimedia.Camera.Core

| Name | Value | Description |
| --- | --- | --- |
| EXPOSURE_MODE_UNSPECIFIED24+ | -1 | Unspecified exposure. **Model restriction**: This API can be used only in the stage model. **Atomic service API**: This API can be used in atomic services since API version 24. |
| EXPOSURE_MODE_LOCKED | 0 | Exposure locked. The metering point cannot be set. After this mode is used, the exposure will be locked by default for each photo capture. **Atomic service API**: This API can be used in atomic services since API version 19. |
| EXPOSURE_MODE_AUTO | 1 | Auto exposure. The metering point can be set by calling [AutoExposure.setMeteringPoint](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-camera-autoexposure#setmeteringpoint11). After this mode is used, it takes effect only for the first photo capture. **Atomic service API**: This API can be used in atomic services since API version 19. |
| EXPOSURE_MODE_CONTINUOUS_AUTO | 2 | Continuous auto exposure. The metering point cannot be set. After this mode is used, the camera system automatically adjusts the exposure based on the environment changes each time. **Atomic service API**: This API can be used in atomic services since API version 19. |
| EXPOSURE_MODE_MANUAL24+ | 3 | Manual exposure. The exposure duration can be set. In this mode, you can set the exposure duration by calling [ManualExposure.setExposureDuration](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-camera-manualexposure#setexposureduration24). **Atomic service API**: This API can be used in atomic services since API version 24. |

#### FocusMode

Enumerates the focus modes.

**Atomic service API**: This API can be used in atomic services since API version 19.

**System capability**: SystemCapability.Multimedia.Camera.Core

| Name | Value | Description |
| --- | --- | --- |
| FOCUS_MODE_MANUAL | 0 | Manual focus. The focal length of the camera can be manually set to change the focus position. However, the focal point cannot be set. |
| FOCUS_MODE_CONTINUOUS_AUTO | 1 | Continuous auto focus. The focal point cannot be set. |
| FOCUS_MODE_AUTO | 2 | Auto focus. The focal point can be set by calling [Focus.setFocusPoint](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-camera-focus#setfocuspoint11), and auto focus is performed once based on the focal point. |
| FOCUS_MODE_LOCKED | 3 | Focus locked. The focal point cannot be set. |

#### FocusState

Enumerates the focus states.

**Atomic service API**: This API can be used in atomic services since API version 19.

**System capability**: SystemCapability.Multimedia.Camera.Core

| Name | Value | Description |
| --- | --- | --- |
| FOCUS_STATE_SCAN | 0 | Focusing. |
| FOCUS_STATE_FOCUSED | 1 | Focused. |
| FOCUS_STATE_UNFOCUSED | 2 | Unfocused. |

#### VideoStabilizationMode

Enumerates the video stabilization modes.

**Atomic service API**: This API can be used in atomic services since API version 19.

**System capability**: SystemCapability.Multimedia.Camera.Core

| Name | Value | Description |
| --- | --- | --- |
| OFF | 0 | Video stabilization is disabled. |
| LOW | 1 | The basic video stabilization algorithm is used. |
| MIDDLE | 2 | A video stabilization algorithm with a stabilization effect better than that of the **LOW** type is used. |
| HIGH | 3 | A video stabilization algorithm with a stabilization effect better than that of the **MIDDLE** type is used. |
| AUTO | 4 | The system automatically selects a video stabilization algorithm. |

#### SmoothZoomMode11+

Enumerates the smooth zoom modes.

**Atomic service API**: This API can be used in atomic services since API version 19.

**System capability**: SystemCapability.Multimedia.Camera.Core

| Name | Value | Description |
| --- | --- | --- |
| NORMAL | 0 | Bessel curve mode. |

#### PreconfigType12+

Enumerates the preconfigured resolution types.

**System capability**: SystemCapability.Multimedia.Camera.Core

| Name | Value | Description |
| --- | --- | --- |
| PRECONFIG_720P | 0 | 720p resolution. **Atomic service API**: This API can be used in atomic services since API version 19. |
| PRECONFIG_1080P | 1 | 1080p resolution. **Atomic service API**: This API can be used in atomic services since API version 19. |
| PRECONFIG_4K | 2 | 4K resolution. **Atomic service API**: This API can be used in atomic services since API version 19. |
| PRECONFIG_HIGH_QUALITY | 3 | High-quality resolution. **Atomic service API**: This API can be used in atomic services since API version 19. |
| PRECONFIG_HIGH_QUALITY_PHOTOSESSION_BT202023+ | 4 | Resolution that supports HDR preview and GIF photography. **Model restriction**: This API can be used only in the stage model. **Atomic service API**: This API can be used in atomic services since API version 23. |

#### PreconfigRatio12+

Enumerates the preconfigured aspect ratios.

**Atomic service API**: This API can be used in atomic services since API version 19.

**System capability**: SystemCapability.Multimedia.Camera.Core

| Name | Value | Description |
| --- | --- | --- |
| PRECONFIG_RATIO_1_1 | 0 | 1:1 aspect ratio. |
| PRECONFIG_RATIO_4_3 | 1 | 4:3 aspect ratio. |
| PRECONFIG_RATIO_16_9 | 2 | 16:9 aspect ratio. |

#### QualityPrioritization14+

Enumerates the priority levels for video recording quality.

**Atomic service API**: This API can be used in atomic services since API version 19.

**System capability**: SystemCapability.Multimedia.Camera.Core

| Name | Value | Description |
| --- | --- | --- |
| HIGH_QUALITY | 0 | Prioritizes high-quality video recording. |
| POWER_BALANCE | 1 | Prioritizes video recording quality while balancing power consumption. |

#### WhiteBalanceMode20+

Enumerates the white balance modes.

**Atomic service API**: This API can be used in atomic services since API version 20.

**System capability**: SystemCapability.Multimedia.Camera.Core

| Name | Value | Description |
| --- | --- | --- |
| AUTO | 0 | Automatic. |
| CLOUDY | 1 | Cloudy. |
| INCANDESCENT | 2 | Incandescent light. |
| FLUORESCENT | 3 | Fluorescence light. |
| DAYLIGHT | 4 | Daylight. |
| MANUAL | 5 | Manual. |
| LOCKED | 6 | Locked. |

#### SystemPressureLevel20+

Enumerates the system pressure levels.

**Atomic service API**: This API can be used in atomic services since API version 20.

**System capability**: SystemCapability.Multimedia.Camera.Core

| Name | Value | Description |
| --- | --- | --- |
| SYSTEM_PRESSURE_NORMAL | 0 | The system pressure is normal. |
| SYSTEM_PRESSURE_MILD | 1 | The system pressure is elevated but not actively managed by the system. |
| SYSTEM_PRESSURE_SEVERE | 2 | The system pressure may affect the overall image quality and performance. |
| SYSTEM_PRESSURE_CRITICAL | 3 | The system pressure has a significant impact on the image quality and performance. |
| SYSTEM_PRESSURE_SHUTDOWN | 4 | The system pressure is too high, causing the system to shut down. |

#### ControlCenterEffectType20+

Enumerates the effect types supported by the camera controller.

**System capability**: SystemCapability.Multimedia.Camera.Core

| Name | Value | Description |
| --- | --- | --- |
| BEAUTY | 0 | Beauty effect. **Atomic service API**: This API can be used in atomic services since API version 20. |
| PORTRAIT | 1 | Portrait blur effect. **Atomic service API**: This API can be used in atomic services since API version 20. |
| AUTO_FRAMING24+ | 2 | Auto focus. **Atomic service API**: This API can be used in atomic services since API version 24. |
| COLOR_EFFECT | 3 | Color effect **Since**: 26.0.0 **Model restriction**: This API can be used only in the stage model. **Atomic service API**: This API can be used in atomic services since API version 26.0.0. |

#### PhotoQualityPrioritization21+

Enumerates the photo quality prioritization strategies.

**Atomic service API**: This API can be used in atomic services since API version 21.

**System capability**: SystemCapability.Multimedia.Camera.Core

| Name | Value | Description |
| --- | --- | --- |
| HIGH_QUALITY | 0 | Focuses on image quality, which may increase the time required for capturing photos to ensure high-quality output. |
| SPEED | 1 | Focuses on performance, trading off image quality for faster capture times. |

#### SensorColorFilterArrangement24+

Enumerates the arrangement modes of the sensor color filter.

**Model restriction**: This API can be used only in the stage model.

**Atomic service API**: This API can be used in atomic services since API version 24.

**System capability**: SystemCapability.Multimedia.Camera.Core

| Name | Value | Description |
| --- | --- | --- |
| BGGR | 0 | Blue-green-green-red filter arrangement. |
| GBRG | 1 | Green-blue-red-green filter arrangement. |
| GRBG | 2 | Green-red-blue-green arrangement mode. |
| RGGB | 3 | Red-green-green-blue arrangement mode. |

#### FlashState24+

Enumerates the flash states.

**Model restriction**: This API can be used only in the stage model.

**Atomic service API**: This API can be used in atomic services since API version 24.

**System capability**: SystemCapability.Multimedia.Camera.Core

| Name | Value | Description |
| --- | --- | --- |
| FLASH_STATE_UNAVAILABLE | 0 | The flash is unavailable. This is the default value. |
| FLASH_STATE_READY | 1 | The flash is available. |
| FLASH_STATE_FLASHING | 2 | The flash is turned on. |

#### ExposureMeteringMode24+

Enumerates the exposure metering modes.

**Atomic service API**: This API can be used in atomic services since API version 24.

**System capability**: SystemCapability.Multimedia.Camera.Core

| Name | Value | Description |
| --- | --- | --- |
| MATRIX | 0 | Matrix metering mode. A wide area of the screen is selected, which is ideal for shooting natural landscapes. |
| CENTER | 1 | Center-weighted metering mode. Metering is performed on the entire image, with the center allocated with the maximum weight, which is ideal for shooting portraits. |
| SPOT | 2 | Spot metering mode. Metering is performed around 2.5% of the metering points, focusing on the light in a specific small area, such as the eyes of the subject. |

#### OISMode24+

Enumerates the optical image stabilization (OIS) mode.

**Model restriction**: This API can be used only in the stage model.

**Atomic service API**: This API can be used in atomic services since API version 24.

**System capability**: SystemCapability.Multimedia.Camera.Core

| Name | Value | Description |
| --- | --- | --- |
| OFF | 0 | OIS is disabled. |
| AUTO | 1 | OIS is automatically controlled. |
| CUSTOM | 2 | OIS is controlled by the application. |

#### OISAxes24+

Enumerates the OIS axes.

**Model restriction**: This API can be used only in the stage model.

**Atomic service API**: This API can be used in atomic services since API version 24.

**System capability**: SystemCapability.Multimedia.Camera.Core

| Name | Value | Description |
| --- | --- | --- |
| PITCH | 0 | Pitch axis. It controls the up-down rotation of the camera body, that is, the camera body rotates around the axis horizontal to the lens. |
| YAW | 1 | Yaw axis. It controls the left-right rotation of the camera body, that is, the camera body rotates around the axis perpendicular to the lens. |

#### ExposureState

Enumerates the exposure states.

**Since**: 26.0.0

**Model restriction**: This API can be used only in the stage model.

**Atomic service API**: This API can be used in atomic services since API version 26.0.0.

**System capability**: SystemCapability.Multimedia.Camera.Core

| Name | Value | Description |
| --- | --- | --- |
| EXPOSURE_STATE_SCAN | 0 | Focusing. |
| EXPOSURE_STATE_CONVERGED | 1 | Exposure converged. |

#### AutomotiveCameraPosition

Enumerates the camera positions on a car.

**Since**: 26.0.0

**Model restriction:** This API can be used only in the stage model.

**Atomic service API**: This API can be used in atomic services since API version 26.0.0.

**System capability**: SystemCapability.Multimedia.Camera.Core

| Name | Value | Description |
| --- | --- | --- |
| AUTOMOTIVE_CAMERA_POSITION_EXTERIOR_OTHER | 0 | Camera at another position outside the car. |
| AUTOMOTIVE_CAMERA_POSITION_EXTERIOR_FRONT | 1 | Front camera outside the car. |
| AUTOMOTIVE_CAMERA_POSITION_EXTERIOR_REAR | 2 | Rear camera outside the car. |
| AUTOMOTIVE_CAMERA_POSITION_EXTERIOR_LEFT | 3 | Left camera outside the car. |
| AUTOMOTIVE_CAMERA_POSITION_EXTERIOR_RIGHT | 4 | Right camera outside the car. |
| AUTOMOTIVE_CAMERA_POSITION_INTERIOR_OTHER | 5 | Camera at another position inside the car. |
| AUTOMOTIVE_CAMERA_POSITION_INTERIOR_ROW_1_LEFT | 6 | Left camera in the first row inside the car. |
| AUTOMOTIVE_CAMERA_POSITION_INTERIOR_ROW_1_CENTER | 7 | Central camera in the first row inside the car. |
| AUTOMOTIVE_CAMERA_POSITION_INTERIOR_ROW_1_RIGHT | 8 | Right camera in the first row inside the car. |
| AUTOMOTIVE_CAMERA_POSITION_INTERIOR_ROW_2_LEFT | 9 | Left camera in the second row inside the car. |
| AUTOMOTIVE_CAMERA_POSITION_INTERIOR_ROW_2_CENTER | 10 | Central camera in the second row inside the car. |
| AUTOMOTIVE_CAMERA_POSITION_INTERIOR_ROW_2_RIGHT | 11 | Right camera in the third row inside the car. |
| AUTOMOTIVE_CAMERA_POSITION_INTERIOR_ROW_3_LEFT | 12 | Left camera in the third row inside the car. |
| AUTOMOTIVE_CAMERA_POSITION_INTERIOR_ROW_3_CENTER | 13 | Central camera in the third row inside the car. |
| AUTOMOTIVE_CAMERA_POSITION_INTERIOR_ROW_3_RIGHT | 14 | Right camera in the third row inside the car. |

#### CameraAuxiliaryPhotoType

Enumerates the auxiliary photo types.

**Since:** 26.0.1

**Model restriction:** This API can be used only in the stage model.

**Atomic service API**: This API can be used in atomic services since API version 26.0.1.

**System capability**: SystemCapability.Multimedia.Camera.Core

| Name | Value | Description |
| --- | --- | --- |
| OXYGEN | 0 | Blood oxygen image. |
| PIGMENTATION | 1 | Pigmentation image. |
