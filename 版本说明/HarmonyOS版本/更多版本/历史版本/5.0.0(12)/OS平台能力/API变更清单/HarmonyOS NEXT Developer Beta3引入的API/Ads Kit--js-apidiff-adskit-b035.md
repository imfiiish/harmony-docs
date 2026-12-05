---
title: "Ads Kit"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-release-notes/js-apidiff-adskit-b035
fileName: js-apidiff-adskit-b035
lang: cn
section: "版本说明 > HarmonyOS版本 > 更多版本 > 历史版本 > 5.0.0(12) > OS平台能力 > API变更清单 > HarmonyOS NEXT Developer Beta3引入的API"
updated: "2026-11-30 09:44:31"
---
# Ads Kit

| 操作 | 旧版本 | 新版本 | d.ts文件 |
| --- | --- | --- | --- |
| 错误码变更 | 类名：AdLoader； API声明：loadAd(adParam: AdRequestParams, adOptions: AdOptions, listener: AdLoadListener): void; 差异内容：21800001,21800003,401 | 类名：AdLoader； API声明：loadAd(adParam: AdRequestParams, adOptions: AdOptions, listener: AdLoadListener): void; 差异内容：21800001,21800003,401,801 | api/@ohos.advertising.d.ts |
| 错误码变更 | 类名：AdLoader； API声明：loadAdWithMultiSlots(adParams: AdRequestParams[], adOptions: AdOptions, listener: MultiSlotsAdLoadListener): void; 差异内容：21800001,21800003,401 | 类名：AdLoader； API声明：loadAdWithMultiSlots(adParams: AdRequestParams[], adOptions: AdOptions, listener: MultiSlotsAdLoadListener): void; 差异内容：21800001,21800003,401,801 | api/@ohos.advertising.d.ts |
| 错误码变更 | 类名：advertising； API声明：function getAdRequestBody(adParams: AdRequestParams[], adOptions: AdOptions): Promise<string>; 差异内容：21800001,401 | 类名：advertising； API声明：function getAdRequestBody(adParams: AdRequestParams[], adOptions: AdOptions): Promise<string>; 差异内容：21800001,401,801 | api/@ohos.advertising.d.ts |
| 错误码变更 | 类名：advertising； API声明：function parseAdResponse(adResponse: string, listener: MultiSlotsAdLoadListener, context: common.UIAbilityContext): void; 差异内容：21800001,21800005,401 | 类名：advertising； API声明：function parseAdResponse(adResponse: string, listener: MultiSlotsAdLoadListener, context: common.UIAbilityContext): void; 差异内容：21800001,21800005,401,801 | api/@ohos.advertising.d.ts |
