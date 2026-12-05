---
title: "ArkUI"
source: https://developer.huawei.com/consumer/en/doc/doccenter-release-notes/js-apidiff-arkui-6112
fileName: js-apidiff-arkui-6112
lang: en
section: "Release Notes > HarmonyOS Version > More Versions > 6.1.1(24) > OS Capabilities > API Change List > APIs Introduced in 6.1.1(24) Release"
updated: "2026-09-14 03:12:09"
---
# ArkUI

| Change Type | Old Version | New Version | d.ts File |
| --- | --- | --- | --- |
| API deprecated version changed | Class Name: CrownAction; API declaration: BEGIN = 0 Difference: 24 dynamic | Class Name: CrownAction; API declaration: BEGIN = 0 Difference: 24 | component/enums.d.ts |
| API added | NA | Class Name: global; API declaration: declare interface CachedCountOptions Difference: declare interface CachedCountOptions | component/swiper.d.ts |
| API added | NA | Class Name: CachedCountOptions; API declaration: isShown?: boolean; Difference: isShown?: boolean; | component/swiper.d.ts |
| API added | NA | Class Name: CachedCountOptions; API declaration: independent?: boolean; Difference: independent?: boolean; | component/swiper.d.ts |
| Class Added Same-name Method With Parameter Type Not Subset Of Existing | Class Name: SwiperAttribute; API declaration: cachedCount(count: number, isShown: boolean): SwiperAttribute; Difference: cachedCount(count: number, isShown: boolean): SwiperAttribute; | Class Name: SwiperAttribute; API declaration: cachedCount(count: number, options: CachedCountOptions): SwiperAttribute; Difference: cachedCount(count: number, options: CachedCountOptions): SwiperAttribute; | component/swiper.d.ts |
