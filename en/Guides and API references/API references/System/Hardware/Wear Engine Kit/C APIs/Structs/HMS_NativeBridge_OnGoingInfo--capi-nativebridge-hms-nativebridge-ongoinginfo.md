---
title: "HMS_NativeBridge_OnGoingInfo"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-nativebridge-hms-nativebridge-ongoinginfo
fileName: capi-nativebridge-hms-nativebridge-ongoinginfo
lang: en
section: "Guides and API references > API references > System > Hardware > Wear Engine Kit > C APIs > Structs"
updated: "2026-12-02 12:02:17"
---
# HMS_NativeBridge_OnGoingInfo

```
typedef struct {...} HMS_NativeBridge_OnGoingInfo
```

#### Overview

Information struct for controlling the display status of small icons.

**Since:** 26.0.1

**Related module:** [NativeBridge](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-nativebridge)

**Header file:** [wear_engine_slim.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-wear-engine-slim-h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| bool showStatus | Indicates whether an app running in the background is displayed as a small icon in the foreground. The value **true** indicates that the app is displayed, and the value **false** indicates that the app is hidden or not displayed. **Since:** 26.0.1 |
| const char *packName | App package name. **Since:** 26.0.1 |
| int32_t showTime | Duration for displaying the small icon in the foreground, in minutes. **Since:** 26.0.1 |
| const char *iconPath | Path of the small icon. **Since:** 26.0.1 |
| [HMS_NativeBridge_InstallerCallback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-wear-engine-slim-h#hms_nativebridge_installercallback) callBack | Callback used to notify the caller that the display duration of the small icon has expired and the small icon is about to be hidden. **Since:** 26.0.1 |
