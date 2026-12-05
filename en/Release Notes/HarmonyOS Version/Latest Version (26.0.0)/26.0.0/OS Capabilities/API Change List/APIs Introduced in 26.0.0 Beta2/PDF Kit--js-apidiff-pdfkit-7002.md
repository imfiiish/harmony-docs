---
title: "PDF Kit"
source: https://developer.huawei.com/consumer/en/doc/doccenter-release-notes/js-apidiff-pdfkit-7002
fileName: js-apidiff-pdfkit-7002
lang: en
section: "Release Notes > HarmonyOS Version > Latest Version (26.0.0) > 26.0.0 > OS Capabilities > API Change List > APIs Introduced in 26.0.0 Beta2"
updated: "2026-09-14 03:12:06"
---
# PDF Kit

| Change Type | Old Version | New Version | d.ts File |
| --- | --- | --- | --- |
| API added | NA | Class Name：pdfViewManager； API declaration：export enum PresetRenderMode Difference：export enum PresetRenderMode | api/@hms.officeservice.PdfView.d.ets |
| API added | NA | Class Name：PresetRenderMode； API declaration：DEFAULT = 0 Difference：DEFAULT = 0 | api/@hms.officeservice.PdfView.d.ets |
| API added | NA | Class Name：PresetRenderMode； API declaration：DARKMODE = 1 Difference：DARKMODE = 1 | api/@hms.officeservice.PdfView.d.ets |
| API added | NA | Class Name：pdfViewManager； API declaration：export interface Point Difference：export interface Point | api/@hms.officeservice.PdfView.d.ets |
| API added | NA | Class Name：Point； API declaration：x: number; Difference：x: number; | api/@hms.officeservice.PdfView.d.ets |
| API added | NA | Class Name：Point； API declaration：y: number; Difference：y: number; | api/@hms.officeservice.PdfView.d.ets |
| API added | NA | Class Name：pdfViewManager； API declaration：export interface ViewRect Difference：export interface ViewRect | api/@hms.officeservice.PdfView.d.ets |
| API added | NA | Class Name：ViewRect； API declaration：left: number; Difference：left: number; | api/@hms.officeservice.PdfView.d.ets |
| API added | NA | Class Name：ViewRect； API declaration：top: number; Difference：top: number; | api/@hms.officeservice.PdfView.d.ets |
| API added | NA | Class Name：ViewRect； API declaration：right: number; Difference：right: number; | api/@hms.officeservice.PdfView.d.ets |
| API added | NA | Class Name：ViewRect； API declaration：bottom: number; Difference：bottom: number; | api/@hms.officeservice.PdfView.d.ets |
| API added | NA | Class Name：PdfController； API declaration：getPageIndexFromViewPoint(viewPoint: Point): number; Difference：getPageIndexFromViewPoint(viewPoint: Point): number; | api/@hms.officeservice.PdfView.d.ets |
| API added | NA | Class Name：PdfController； API declaration：viewRectToPDFRect(pageIndex: number, viewRect: ViewRect): pdfService.PdfRect; Difference：viewRectToPDFRect(pageIndex: number, viewRect: ViewRect): pdfService.PdfRect; | api/@hms.officeservice.PdfView.d.ets |
| API added | NA | Class Name：PdfController； API declaration：viewPointToPDFPoint(pageIndex: number, viewPoint: Point): pdfService.PdfPoint; Difference：viewPointToPDFPoint(pageIndex: number, viewPoint: Point): pdfService.PdfPoint; | api/@hms.officeservice.PdfView.d.ets |
| API added | NA | Class Name：PdfController； API declaration：pdfRectToViewRect(pageIndex: number, pdfRect: pdfService.PdfRect): ViewRect; Difference：pdfRectToViewRect(pageIndex: number, pdfRect: pdfService.PdfRect): ViewRect; | api/@hms.officeservice.PdfView.d.ets |
| API added | NA | Class Name：PdfController； API declaration：pdfPointToViewPoint(pageIndex: number, pdfPoint: pdfService.PdfPoint): Point; Difference：pdfPointToViewPoint(pageIndex: number, pdfPoint: pdfService.PdfPoint): Point; | api/@hms.officeservice.PdfView.d.ets |
| API added | NA | Class Name：PdfController； API declaration：setRenderMode(renderMode: PresetRenderMode): void; Difference：setRenderMode(renderMode: PresetRenderMode): void; | api/@hms.officeservice.PdfView.d.ets |
| API added | NA | Class Name：PdfController； API declaration：loadDocumentFromMemory(data: ArrayBuffer, password?: string, initPageIndex?: number, onProgress?: Callback<number>): Promise<pdfService.ParseResult>; Difference：loadDocumentFromMemory(data: ArrayBuffer, password?: string, initPageIndex?: number, onProgress?: Callback<number>): Promise<pdfService.ParseResult>; | api/@hms.officeservice.PdfView.d.ets |
