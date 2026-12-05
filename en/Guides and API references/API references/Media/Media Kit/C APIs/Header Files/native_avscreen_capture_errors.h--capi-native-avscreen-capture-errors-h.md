---
title: "native_avscreen_capture_errors.h"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-avscreen-capture-errors-h
fileName: capi-native-avscreen-capture-errors-h
lang: en
section: "Guides and API references > API references > Media > Media Kit > C APIs > Header Files"
updated: "2026-12-02 11:54:29"
---
# native_avscreen_capture_errors.h

#### Overview

Declares the error codes for screen capture API calls, helping you identify and handle various exceptions in screen capture. This is applicable to development scenarios involving screen capture troubleshooting and error handling.

**File to include**: <multimedia/player_framework/native_avscreen_capture_errors.h>

**Library**: libnative_avscreen_capture.so

**System capability**: SystemCapability.Multimedia.Media.AVScreenCapture

**Since**: 10

**Related module**: [AVScreenCapture](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-avscreencapture)

#### Summary

#### Enums

| Name | typedef Keyword | Description |
| --- | --- | --- |
| [OH_AVSCREEN_CAPTURE_ErrCode](#oh_avscreen_capture_errcode) | OH_AVSCREEN_CAPTURE_ErrCode | Enumerates the error codes generated during screen capture. |

#### Enum Description

#### OH_AVSCREEN_CAPTURE_ErrCode

```
enum OH_AVSCREEN_CAPTURE_ErrCode
```

**Description**

Enumerates the error codes generated during screen capture.

In scenarios such as screen capture apps, online meeting screen sharing, and remote assistance, you can determine the cause of an API call error based on the returned error code and handle the error accordingly.

**System capability**: SystemCapability.Multimedia.Media.AVScreenCapture

**Since**: 10

| Enum | Description |
| --- | --- |
| AV_SCREEN_CAPTURE_ERR_BASE = 0 | Basic value of an error code. The number of other error codes increases based on this value and is used to identify different error types. |
| AV_SCREEN_CAPTURE_ERR_OK = AV_SCREEN_CAPTURE_ERR_BASE | Operation successful. |
| AV_SCREEN_CAPTURE_ERR_NO_MEMORY = AV_SCREEN_CAPTURE_ERR_BASE + 1 | Insufficient memory. Possible causes: The system memory is insufficient. Solution: Check the recording parameters or system memory status. |
| AV_SCREEN_CAPTURE_ERR_OPERATE_NOT_PERMIT = AV_SCREEN_CAPTURE_ERR_BASE + 2 | Operation not permitted. Possible Causes: 1. An error is reported when starting screen capture because the number of instances exceeds the limit. 2. An error is reported when screen capture cannot be started because the keep-capture-during-call policy is not set during a call. 3. An error is reported when screen capture cannot be started because the capture exceeds the specification limit. Solution: 1. The number of instances exceeds the specification limit. The current specification allows a maximum of two instances for each data format. It is recommended that you release the redundant instances before using a new instance. 2. Starting from API version 20, to keep screen capture during a call, you can use [OH_AVScreenCapture_StrategyForKeepCaptureDuringCall()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-avscreen-capture-h#oh_avscreencapture_strategyforkeepcaptureduringcall) to set the "keep screen capture during a cellular call" policy. 3. Check and adjust the screen capture configuration parameters to ensure that the video bitrate (videoBitrate) is within the range [1, 30000000]. |
| AV_SCREEN_CAPTURE_ERR_INVALID_VAL = AV_SCREEN_CAPTURE_ERR_BASE + 3 | Invalid parameter. Possible causes: The input parameters do not meet the API requirements or the parameter values are out of the allowed range. Solution: Check the parameter type and value range, and try again. |
| AV_SCREEN_CAPTURE_ERR_IO = AV_SCREEN_CAPTURE_ERR_BASE + 4 | Abnormal input and output streams. Possible causes: The file fails to be read or written, or a data transmission error occurs. Solution: Check the file path, permissions, and storage space, and try again. |
| AV_SCREEN_CAPTURE_ERR_TIMEOUT = AV_SCREEN_CAPTURE_ERR_BASE + 5 | Network timeout. Possible causes: The Internet connection is unstable, or the server response times out. Solution: Check the Internet connection status and try again. |
| AV_SCREEN_CAPTURE_ERR_UNKNOWN = AV_SCREEN_CAPTURE_ERR_BASE + 6 | Unknown error. Possible causes: An unexpected exception occurs. Solution: Check the log information. |
| AV_SCREEN_CAPTURE_ERR_SERVICE_DIED = AV_SCREEN_CAPTURE_ERR_BASE + 7 | Media service terminated. Possible causes: The media service process crashes or is terminated by the system. Solution: Check the system resources or restart the service. |
| AV_SCREEN_CAPTURE_ERR_INVALID_STATE = AV_SCREEN_CAPTURE_ERR_BASE + 8 | Unsupported operation in this state. Possible causes: The instance is in an error state when the interface is called. Solution: Check the current state and call the interface according to the correct process. |
| AV_SCREEN_CAPTURE_ERR_UNSUPPORT = AV_SCREEN_CAPTURE_ERR_BASE + 9 | Unsupported interface. Possible causes: The current version does not support this interface or function. Solution: Check the API version or device compatibility. |
| AV_SCREEN_CAPTURE_ERR_EXTEND_START = AV_SCREEN_CAPTURE_ERR_BASE + 100 | Unexpected error. Possible causes: An unexpected exception occurs. Solution: Check the detailed error information. |
