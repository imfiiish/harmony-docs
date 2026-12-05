---
title: "注册节点渲染状态监听错误码"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/errorcode-node-render-monitor
fileName: errorcode-node-render-monitor
lang: cn
section: "指南与API参考 > API参考 > 应用框架 > ArkUI（方舟UI框架） > 错误码 > UI界面"
updated: "2026-11-30 07:21:51"
---
# 注册节点渲染状态监听错误码

以下仅介绍本模块特有错误码，通用错误码请参考[通用错误码](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/errorcode-universal)。

#### 161001 监听渲染状态的节点数超过限制

**错误信息**

The count of nodes monitoring render state is over the limitation.

**错误描述**

监听渲染状态的节点数超过限制。

**可能原因**

调用[on('nodeRenderState')](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/arkts-apis-uicontext-uiobserver#onnoderenderstate20)接口注册节点渲染状态监听时，单个UI实例中注册的监听节点数超过限制。

**处理步骤**

请确保单个UI实例中注册监听渲染状态的节点不超过64个。
