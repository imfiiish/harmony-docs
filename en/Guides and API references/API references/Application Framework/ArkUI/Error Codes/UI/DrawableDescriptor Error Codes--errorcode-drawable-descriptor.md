---
title: "DrawableDescriptor Error Codes"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-drawable-descriptor
fileName: errorcode-drawable-descriptor
lang: en
section: "Guides and API references > API references > Application Framework > ArkUI > Error Codes > UI"
updated: "2026-12-02 11:58:50"
---
# DrawableDescriptor Error Codes

This topic describes only module-specific error codes. For details about universal error codes, see [Universal Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal).

#### 111001 Failed to Load Resources

**Error Message**

resource loading failed.

**Description**

This error code is reported when resource loading fails.

**Possible Causes**

The path does not exist, the resource does not exist, or the file is corrupted.

**Solution**

Check whether the resource exists or whether the file is corrupted.

#### 111002 Resource Released

**Error Message**

The native memory referenced by the drawableDescriptor has been released.

**Description**

This error code is reported when the native memory referenced by **DrawableDescriptor** has been released. This error occurs when [getPixelMap](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-arkui-drawabledescriptor#getpixelmap), [getForeground](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-arkui-drawabledescriptor#getforeground), [getBackground](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-arkui-drawabledescriptor#getbackground), [getMask](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-arkui-drawabledescriptor#getmask), [loadSync](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-arkui-drawabledescriptor#loadsync21), or [load](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-arkui-drawabledescriptor#load21) is called after [release](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-arkui-drawabledescriptor#release) is called to release resources.

**Possible Causes**

After calling [release](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-arkui-drawabledescriptor#release) to release the resource of **DrawableDescriptor**, other APIs of the object are called.

**Solution**

1. Before calling APIs such as getPixelMap, use isReleased to check whether the object has been released.
2. Do not use the DrawableDescriptor object after calling release.
