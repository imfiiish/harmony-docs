---
title: "PDF Kit"
source: https://developer.huawei.com/consumer/en/doc/doccenter-release-notes/js-apidiff-pdfkit-510
fileName: js-apidiff-pdfkit-510
lang: en
section: "Release Notes > HarmonyOS Version > More Versions > Earlier Versions > 5.1.0(18) > OS Capabilities > API Change List"
updated: "2026-09-14 03:12:13"
---
# PDF Kit

| Change Type | Old Version | New Version | d.ts File |
| --- | --- | --- | --- |
| API added | NA | Class Name: pdfService; API declaration: export class PdfAction Difference: export class PdfAction | api/@hms.officeservice.pdfservice.d.ts |
| API added | NA | Class Name: PdfAction; API declaration: type: PdfActionType; Difference: type: PdfActionType; | api/@hms.officeservice.pdfservice.d.ts |
| API added | NA | Class Name: pdfService; API declaration: export class PdfActionGoTo Difference: export class PdfActionGoTo | api/@hms.officeservice.pdfservice.d.ts |
| API added | NA | Class Name: PdfActionGoTo; API declaration: destInfo: DestInfo; Difference: destInfo: DestInfo; | api/@hms.officeservice.pdfservice.d.ts |
| API added | NA | Class Name: pdfService; API declaration: export class PdfActionHyperlink Difference: export class PdfActionHyperlink | api/@hms.officeservice.pdfservice.d.ts |
| API added | NA | Class Name: PdfActionHyperlink; API declaration: hyperlink: string; Difference: hyperlink: string; | api/@hms.officeservice.pdfservice.d.ts |
| API added | NA | Class Name: pdfService; API declaration: export enum PdfActionType Difference: export enum PdfActionType | api/@hms.officeservice.pdfservice.d.ts |
| API added | NA | Class Name: PdfActionType; API declaration: UNKNOWN = 0 Difference: UNKNOWN = 0 | api/@hms.officeservice.pdfservice.d.ts |
| API added | NA | Class Name: PdfActionType; API declaration: GOTO = 1 Difference: GOTO = 1 | api/@hms.officeservice.pdfservice.d.ts |
| API added | NA | Class Name: PdfActionType; API declaration: HYPERLINK = 2 Difference: HYPERLINK = 2 | api/@hms.officeservice.pdfservice.d.ts |
| API added | NA | Class Name: pdfService; API declaration: export class PixelOptions Difference: export class PixelOptions | api/@hms.officeservice.pdfservice.d.ts |
| API added | NA | Class Name: PixelOptions; API declaration: isGray?: boolean; Difference: isGray?: boolean; | api/@hms.officeservice.pdfservice.d.ts |
| API added | NA | Class Name: PixelOptions; API declaration: drawAnnotations?: boolean; Difference: drawAnnotations?: boolean; | api/@hms.officeservice.pdfservice.d.ts |
| API added | NA | Class Name: PixelOptions; API declaration: isTransparent?: boolean; Difference: isTransparent?: boolean; | api/@hms.officeservice.pdfservice.d.ts |
| Class Added Optional Member | Class Name: global; API declaration: Difference: NA | Class Name: PdfAnnotationInfo; API declaration: action?: PdfAction; Difference: action?: PdfAction; | api/@hms.officeservice.pdfservice.d.ts |
| Class Added Required Property Or Non-same-name Method | Class Name: global; API declaration: Difference: NA | Class Name: PdfPage; API declaration: getAreaPixelMapWithOptions(matrix: PdfMatrix, bitmapwidth: number, bitmapHeight: number, options?: PixelOptions): image.PixelMap; Difference: getAreaPixelMapWithOptions(matrix: PdfMatrix, bitmapwidth: number, bitmapHeight: number, options?: PixelOptions): image.PixelMap; | api/@hms.officeservice.pdfservice.d.ts |
