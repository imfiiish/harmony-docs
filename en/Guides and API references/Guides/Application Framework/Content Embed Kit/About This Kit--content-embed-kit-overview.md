---
title: "About This Kit"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/content-embed-kit-overview
fileName: content-embed-kit-overview
lang: en
section: "Guides and API references > Guides > Application Framework > Content Embed Kit"
updated: "2026-12-02 11:49:42"
---
# About This Kit

Starting from API version 24, Content Embed Kit provides inter-application document embedding and collaborative editing capabilities. It helps users embed documents in other formats into the current application's document and enables cross-application document editing, enriching the application editing experience.

In Content Embed Kit, applications are classified by the responsibilities they assume as follows:

- Client application: An end-user application that embeds documents from other applications. This application implements service logic by calling OE framework APIs, such as embedding external documents, displaying document snapshots, and starting an OE server application on demand to trigger document editing operations. For details, see Client Application Development.
- Server application: An end-user application that provides client applications with embedding capabilities for documents in specific formats. This application must register OE Extension information with the system. At runtime, the system dynamically starts the application based on requests from OE client applications to respond to document embedding and editing operations. For details, see Server Application Development.

#### Use Cases

- Document embedding: Embeds a document from one application into a document of another application. For example, an Excel spreadsheet can be embedded into a CAD document, and documents in various formats such as images and tables can be embedded into a document editor.
- Cross-application editing: Starts the source application of an embedded document for editing after the document is embedded. For example, in a CAD document, users can click an embedded spreadsheet to start Excel and edit the spreadsheet.

#### Capabilities

- Allows applications to register their document embedding capabilities with the system and declare supported document types.
- Allows an application to serve as an OE client application and embed other types of documents into its own documents. Embedded documents can be displayed as the corresponding application icon or document snapshot. The OE server application can be started with one click for editing, and the edited result can be updated to the OE client application document.
- Allows applications to embed documents from other applications in embedded or linked mode. For details, see How to Choose Between Linked and Embedded Modes When Creating an OE Document.
- System-provided document embedding capability: If a document type has not been registered by an OE server application, documents of this type are embedded or linked to an OE client application document as application icons (snapshot preview is not supported yet). The corresponding application can be started for editing, and the edited result can be updated to the OE client application document.
- Compatible with documents generated on Windows that contain OLE data. After such documents are edited on HarmonyOS and transferred back to Windows, the documents remain unaffected.

#### Highlights

Cross-application collaboration: Breaks down barriers between applications and enables seamless embedding and editing of different types of documents.

#### Emulator Support

Currently, this kit is not supported on the Emulator.

#### Relationship with Related Kits

[Ability Kit](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/abilitykit-overview): Content Embed Kit internally depends on the Extension base capabilities provided by Ability Kit and interacts with Ability Kit for lifecycle scheduling.
