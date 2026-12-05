---
title: "DrawableDescriptor错误码"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/errorcode-drawable-descriptor
fileName: errorcode-drawable-descriptor
lang: cn
section: "指南与API参考 > API参考 > 应用框架 > ArkUI（方舟UI框架） > 错误码 > UI界面"
updated: "2026-11-30 07:22:24"
---
# DrawableDescriptor错误码

以下仅介绍本模块特有错误码，通用错误码请参考[通用错误码](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/errorcode-universal)。

#### 111001 资源加载失败

**错误信息**

resource loading failed.

**错误描述**

该错误码在资源加载失败时被触发。

**可能原因**

路径不存在，资源不存在或者文件已损坏。

**处理步骤**

检查资源是否存在或文件是否损坏。

#### 111002 资源已释放

**错误信息**

The native memory referenced by the drawableDescriptor has been released.

**错误描述**

该错误码在DrawableDescriptor引用的native内存已被释放时被触发。当调用[release](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-arkui-drawabledescriptor#release)方法释放资源后，再调用[getPixelMap](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-arkui-drawabledescriptor#getpixelmap)、[getForeground](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-arkui-drawabledescriptor#getforeground)、[getBackground](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-arkui-drawabledescriptor#getbackground)、[getMask](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-arkui-drawabledescriptor#getmask)、[loadSync](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-arkui-drawabledescriptor#loadsync21)、[load](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-arkui-drawabledescriptor#load21)等接口时会触发此错误。

**可能原因**

在调用[release](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-arkui-drawabledescriptor#release)释放DrawableDescriptor资源后，继续调用该对象的其他接口。

**处理步骤**

1. 在调用getPixelMap等接口前，通过isReleased检查对象是否已释放。
2. 避免在release后继续使用该DrawableDescriptor对象。
