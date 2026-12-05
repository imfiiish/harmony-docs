---
title: "PDF Kit"
source: https://developer.huawei.com/consumer/en/doc/doccenter-release-notes/js-apidiff-pdfkit-6011
fileName: js-apidiff-pdfkit-6011
lang: en
section: "Release Notes > HarmonyOS Version > More Versions > 6.0.1(21) > OS Capabilities > API Change List > APIs Introduced in 6.0.1(21) Beta1"
updated: "2026-09-14 03:12:12"
---
# PDF Kit

| Change Type | Old Version | New Version | d.ts File |
| --- | --- | --- | --- |
| API added | NA | Class Name: pdfService; API declaration: export interface SearchResultData Difference: export interface SearchResultData | api/@hms.officeservice.pdfservice.d.ts |
| API added | NA | Class Name: SearchResultData; API declaration: pageIndex: number; Difference: pageIndex: number; | api/@hms.officeservice.pdfservice.d.ts |
| API added | NA | Class Name: SearchResultData; API declaration: rects: PdfRect[]; Difference: rects: PdfRect[]; | api/@hms.officeservice.pdfservice.d.ts |
| API added | NA | Class Name: SearchResultData; API declaration: contextString: string; Difference: contextString: string; | api/@hms.officeservice.pdfservice.d.ts |
| API added | NA | Class Name: pdfService; API declaration: export interface SearchOptions Difference: export interface SearchOptions | api/@hms.officeservice.pdfservice.d.ts |
| API added | NA | Class Name: SearchOptions; API declaration: startIndex?: number; Difference: startIndex?: number; | api/@hms.officeservice.pdfservice.d.ts |
| API added | NA | Class Name: SearchOptions; API declaration: endIndex?: number; Difference: endIndex?: number; | api/@hms.officeservice.pdfservice.d.ts |
| API added | NA | Class Name: SearchOptions; API declaration: isMatchWholeWord?: boolean; Difference: isMatchWholeWord?: boolean; | api/@hms.officeservice.pdfservice.d.ts |
| API added | NA | Class Name: SearchOptions; API declaration: isMatchCase?: boolean; Difference: isMatchCase?: boolean; | api/@hms.officeservice.pdfservice.d.ts |
| API added | NA | Class Name: SearchOptions; API declaration: contextStringLength?: number; Difference: contextStringLength?: number; | api/@hms.officeservice.pdfservice.d.ts |
| API added | NA | Class Name: pdfService; API declaration: export type SearchKeyCallback = (results: SearchResultData[]) => boolean; Difference: export type SearchKeyCallback = (results: SearchResultData[]) => boolean; | api/@hms.officeservice.pdfservice.d.ts |
| Class Added Required Property Or Non-same-name Method | Class Name: global; API declaration: Difference: NA | Class Name: PdfDocument; API declaration: searchKey(text: string, listener: SearchKeyCallback, options?: SearchOptions): Promise<void>; Difference: searchKey(text: string, listener: SearchKeyCallback, options?: SearchOptions): Promise<void>; | api/@hms.officeservice.pdfservice.d.ts |
