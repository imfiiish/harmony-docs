---
title: "OH_ArkUI_CustomSpan"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-customspan
fileName: capi-arkui-nativemodule-oh-arkui-customspan
lang: cn
section: "指南与API参考 > API参考 > 应用框架 > ArkUI（方舟UI框架） > C API > 结构体"
updated: "2026-11-30 07:22:41"
---
# OH_ArkUI_CustomSpan

```
typedef struct OH_ArkUI_CustomSpan OH_ArkUI_CustomSpan
```

#### 概述

定义自定义绘制Span，用于在属性字符串中实现自定义测量和绘制能力。自定义绘制Span通过测量回调确定其占位大小，通过绘制回调在对应区域内绘制自定义内容，从而将自定义图形元素嵌入到富文本中。

调用[OH_ArkUI_CustomSpan_Create](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-styled-string-h#oh_arkui_customspan_create)接口创建自定义绘制Span对象。

对象创建后，调用[OH_ArkUI_CustomSpan_RegisterOnMeasureCallback](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-styled-string-h#oh_arkui_customspan_registeronmeasurecallback)接口注册测量回调函数。

调用[OH_ArkUI_CustomSpan_RegisterOnDrawCallback](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-styled-string-h#oh_arkui_customspan_registerondrawcallback)接口注册绘制回调函数。

调用[OH_ArkUI_CustomSpan_Destroy](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-styled-string-h#oh_arkui_customspan_destroy)接口销毁自定义绘制Span对象。

**起始版本：** 24

**相关模块：** [ArkUI_NativeModule](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-arkui-nativemodule)

**所在头文件：** [styled_string.h](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-styled-string-h)
