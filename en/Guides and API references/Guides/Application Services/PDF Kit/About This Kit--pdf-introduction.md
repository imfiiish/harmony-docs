---
title: "About This Kit"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/pdf-introduction
fileName: pdf-introduction
lang: en
section: "Guides and API references > Guides > Application Services > PDF Kit"
updated: "2026-12-02 11:48:10"
---
# About This Kit

PDF Kit (PDFService) contains pdfService and the PdfView component.

pdfService provides functions such as loading and saving PDF documents, adding text content, images, annotations, headers and footers, watermarks, background images, and bookmarks to PDF pages, determining whether PDF documents are encrypted, and removing document security lock, so that users can perform more operations on PDF documents.

The PdfView component provides functions related to document preview, such as PDF document preview, highlighting, keyword search, and commenting.

For more sample code of PDF Kit, see [CodeLab](https://developer.huawei.com/consumer/en/codelabsPortal/carddetails/tutorials_PDFKit-Codelab-Clientdemo-ArkTS) and [SampleCode](https://gitcode.com/harmonyos_samples/pdfkit_-sample-code_-arkts).

#### Comparison Between pdfService and PdfView

| PDF Kit Capability | Supported by pdfService or Not | Supported by PdfView or Not |
| --- | --- | --- |
| Opening and saving a document | Yes | Yes |
| Releasing a document | Yes | Yes |
| Converting a PDF document to an image | Yes | Yes |
| Adding and deleting an annotation | Yes | Yes |
| Managing bookmarks | Yes | No |
| Adding, editing, and deleting PDF pages | Yes | No |
| Adding and deleting text content | Yes | No |
| Adding and deleting image content | Yes | No |
| Editing the header, footer, watermark, and background | Yes | No |
| Checking whether a PDF document is encrypted | Yes | No |
| Removing document security lock | Yes | No |
| Previewing a PDF document | No | Yes |
| Searching for keywords | No | Yes |
| Listening to PDF document callback | No | Yes |

#### Constraints

#### Supported Countries and Regions

Currently, PDF Kit is available only in the Chinese mainland.

#### Supported Devices

PDF Kit can run on phones, tablets, and PCs/2-in-1 devices.

#### Emulator Support

This kit supports the Emulator, but there are some differences in feature support between real devices and the Emulator:

- General differences: For details, please refer to [Differences Between the Emulator and the Real Device](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-emulator-specification#section1227613205203).
- The ARM-based Emulator is supported, but the x86-based Emulator is not supported.
