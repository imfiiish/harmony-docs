---
title: "Camera_AutoDeviceSwitchStatusInfo"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-camera-camera-autodeviceswitchstatusinfo
fileName: capi-oh-camera-camera-autodeviceswitchstatusinfo
lang: en
section: "Guides and API references > API references > Media > Camera Kit > C APIs > Structs"
updated: "2026-12-02 11:54:40"
---
# Camera_AutoDeviceSwitchStatusInfo

```
typedef struct Camera_AutoDeviceSwitchStatusInfo {...} Camera_AutoDeviceSwitchStatusInfo
```

#### Overview

The struct describes the automatic device switching status information.

**Since**: 13

**Related module**: [OH_Camera](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-camera)

**Header file**: [camera.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-camera-h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| bool isDeviceSwitched | Whether the device has been switched. **true** if switched, **false** otherwise. |
| bool isDeviceCapabilityChanged | Whether the device capability has been changed. **true** if changed, **false** otherwise. |
