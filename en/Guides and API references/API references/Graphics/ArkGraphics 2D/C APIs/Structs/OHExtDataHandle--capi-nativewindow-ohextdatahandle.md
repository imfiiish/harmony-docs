---
title: "OHExtDataHandle"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-nativewindow-ohextdatahandle
fileName: capi-nativewindow-ohextdatahandle
lang: en
section: "Guides and API references > API references > Graphics > ArkGraphics 2D > C APIs > Structs"
updated: "2026-12-02 11:53:47"
---
# OHExtDataHandle

```
typedef struct OHExtDataHandle {...} OHExtDataHandle
```

#### **Overview**

Describes the extended data handle.

**Since**: 9

**Deprecated**: This enum is deprecated since API version 10. No substitute is provided.

**Related module**: [NativeWindow](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-nativewindow)

**Header file**: [external_window.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-external-window-h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| int32_t fd | File descriptor handle. The value **-1** indicates that the handle is not supported. |
| uint32_t reserveInts | Number of reserved arrays. |
| int32_t reserve[0] | Reserved array. |
