---
title: "AVSession_OutputDeviceInfo"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ohavsession-avsession-outputdeviceinfo
fileName: capi-ohavsession-avsession-outputdeviceinfo
lang: en
section: "Guides and API references > API references > Media > AVSession Kit > C APIs > Structs"
updated: "2026-12-02 11:54:22"
---
# AVSession_OutputDeviceInfo

```
typedef struct AVSession_OutputDeviceInfo {...} AVSession_OutputDeviceInfo
```

#### Overview

Defines information about the output device.

**Since:** 23

**Related module:** [OHAVSession](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ohavsession)

**Header file:** [native_deviceinfo.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-deviceinfo-h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| uint32_t size | Size of the device information array, indicating the number of elements in the **deviceInfos** array. |
| [AVSession_DeviceInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ohavsession-avsession-deviceinfo) **deviceInfos | Pointer to the device information array. The array length is specified by the **size** field. |
