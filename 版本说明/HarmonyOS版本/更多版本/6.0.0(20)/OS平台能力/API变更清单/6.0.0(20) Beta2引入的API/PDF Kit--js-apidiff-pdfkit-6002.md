---
title: "PDF Kit"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-release-notes/js-apidiff-pdfkit-6002
fileName: js-apidiff-pdfkit-6002
lang: cn
section: "版本说明 > HarmonyOS版本 > 更多版本 > 6.0.0(20) > OS平台能力 > API变更清单 > 6.0.0(20) Beta2引入的API"
updated: "2026-11-30 09:44:20"
---
# PDF Kit

| 操作 | 旧版本 | 新版本 | d.ts文件 |
| --- | --- | --- | --- |
| 新增API | NA | 类名：pdfViewManager； API声明：export enum DisplayDirection 差异内容：export enum DisplayDirection | api/@hms.officeservice.PdfView.d.ets |
| 新增API | NA | 类名：DisplayDirection； API声明：VERTICAL = 0 差异内容：VERTICAL = 0 | api/@hms.officeservice.PdfView.d.ets |
| 新增API | NA | 类名：DisplayDirection； API声明：HORIZONTAL = 1 差异内容：HORIZONTAL = 1 | api/@hms.officeservice.PdfView.d.ets |
| 类新增必选属性或非同名方法 | 类名：global； API声明： 差异内容：NA | 类名：PdfController； API声明：setDisplayDirection(displayDirection: DisplayDirection): void; 差异内容：setDisplayDirection(displayDirection: DisplayDirection): void; | api/@hms.officeservice.PdfView.d.ets |
