---
title: "滚动类组件错误码"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/errorcode-scroll
fileName: errorcode-scroll
lang: cn
section: "指南与API参考 > API参考 > 应用框架 > ArkUI（方舟UI框架） > 错误码 > UI界面"
updated: "2026-11-30 07:21:21"
---
# 滚动类组件错误码

以下仅介绍本模块特有错误码，通用错误码请参考[通用错误码说明文档](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/errorcode-universal)。

#### 100004 控制器未绑定组件

**错误信息**

Controller not bound to component.

**错误描述**

控制器未绑定组件，通过控制器调用接口时，系统会产生此错误码。该错误码为string类型。

**可能原因**

控制器未绑定组件，通过控制器调用接口。

**处理步骤**

请检查控制器是否绑定了组件，或者控制器绑定的组件是否已经被释放。
