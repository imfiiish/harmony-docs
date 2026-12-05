---
title: "PDF Kit"
source: https://developer.huawei.com/consumer/en/doc/doccenter-release-notes/js-apidiff-pdfkit-6002
fileName: js-apidiff-pdfkit-6002
lang: en
section: "Release Notes > HarmonyOS Version > More Versions > 6.0.0(20) > OS Capabilities > API Change List > APIs Introduced in 6.0.0(20) Beta2"
updated: "2026-09-14 03:12:12"
---
# PDF Kit

| Change Type | Old Version | New Version | d.ts File |
| --- | --- | --- | --- |
| API added | NA | Class Name: pdfViewManager; API declaration: export enum DisplayDirection Difference: export enum DisplayDirection | api/@hms.officeservice.PdfView.d.ets |
| API added | NA | Class Name: DisplayDirection; API declaration: VERTICAL = 0 Difference: VERTICAL = 0 | api/@hms.officeservice.PdfView.d.ets |
| API added | NA | Class Name: DisplayDirection; API declaration: HORIZONTAL = 1 Difference: HORIZONTAL = 1 | api/@hms.officeservice.PdfView.d.ets |
| Class Added Required Property Or Non-same-name Method | Class Name: global; API declaration: Difference: NA | Class Name: PdfController; API declaration: setDisplayDirection(displayDirection: DisplayDirection): void; Difference: setDisplayDirection(displayDirection: DisplayDirection): void; | api/@hms.officeservice.PdfView.d.ets |
