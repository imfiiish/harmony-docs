---
title: "ArkTS"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-release-notes/js-apidiff-arkts-6002
fileName: js-apidiff-arkts-6002
lang: cn
section: "版本说明 > HarmonyOS版本 > 更多版本 > 6.0.0(20) > OS平台能力 > API变更清单 > 6.0.0(20) Beta2引入的API"
updated: "2026-11-30 09:44:17"
---
# ArkTS

| 操作 | 旧版本 | 新版本 | d.ts文件 |
| --- | --- | --- | --- |
| 新增API | NA | 类名：xml； API声明：type AttributeWithTagCb = (tagName: string, key: string, value: string) => boolean; 差异内容：type AttributeWithTagCb = (tagName: string, key: string, value: string) => boolean; | api/@ohos.xml.d.ts |
| 接口新增可选属性 | 类名：global； API声明： 差异内容：NA | 类名：ParseOptions； API声明：attributeWithTagCallbackFunction?: AttributeWithTagCb; 差异内容：attributeWithTagCallbackFunction?: AttributeWithTagCb; | api/@ohos.xml.d.ts |
