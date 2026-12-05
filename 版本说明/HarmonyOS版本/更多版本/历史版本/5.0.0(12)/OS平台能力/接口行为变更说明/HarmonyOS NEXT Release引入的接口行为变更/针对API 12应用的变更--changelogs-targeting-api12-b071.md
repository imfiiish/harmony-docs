---
title: "针对API 12应用的变更"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-release-notes/changelogs-targeting-api12-b071
fileName: changelogs-targeting-api12-b071
lang: cn
section: "版本说明 > HarmonyOS版本 > 更多版本 > 历史版本 > 5.0.0(12) > OS平台能力 > 接口行为变更说明 > HarmonyOS NEXT Release引入的接口行为变更"
updated: "2026-11-30 09:44:26"
---
# 针对API 12应用的变更

#### ArkUI

#### Navigation嵌套使用时的生命周期行为优化

**变更原因**

在嵌套使用Navigation的场景下,如果内层Navigation处于不可见的状态，不应该触发对应的onShown生命周期。

**变更影响**

此变更涉及应用适配。

变更前：在嵌套Navigation的场景下如果内层的Navigation不可见，此时如果应用对不可见的Navigation进行栈操作，会触发对应的onShown生命周期。

变更后：在嵌套Navigation的场景下如果内层的Navigation不可见，此时如果应用对不可见的Navigation进行栈操作，不会触发对应的onShown生命周期。

**起始API Level**

12

**变更的接口/组件**

onShown生命周期。

**适配指导**

默认行为变更，应注意变更后的行为是否对整体应用逻辑产生影响。
