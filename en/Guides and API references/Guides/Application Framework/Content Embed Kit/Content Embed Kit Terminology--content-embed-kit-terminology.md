---
title: "Content Embed Kit Terminology"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/content-embed-kit-terminology
fileName: content-embed-kit-terminology
lang: en
section: "Guides and API references > Guides > Application Framework > Content Embed Kit"
updated: "2026-12-02 11:49:45"
---
# Content Embed Kit Terminology

This topic describes terms related to Content Embed Kit.

#### OE

OE is short for Object Editor. It refers to the object editing framework and technology provided by HarmonyOS for inter-application document embedding and collaborative editing.

#### OE Document

An embedded document implemented using OE. In a client UI, an OE document can be displayed as a thumbnail or snapshot. It can also be serialized in a standard format as a segment of binary data and stored in memory or in a file.

#### OE Format File

A data format in which object data that complies with the object linking and embedding standard format is serialized into a binary data stream and persistently stored in the file system.

#### OE Document Storage Structure

An OE document is a compound file that uses structured storage. Structured storage defines how a single file is treated as a hierarchical collection of two types of objects (storage objects and stream objects), which are represented as directories and files respectively, as shown in the following figure:

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/82/v3/cBdvp9iqRgCIdspCRNT3YA/en-us_image_0000002828669477.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T130427Z&HW-CC-Expire=31536000000&HW-CC-Sign=7D8CD833C500E5E09715CD999B4FD7155EB0478BAC544C65B4A1B19B1E6C5589)

- root storage object: A special storage object in a compound file that acts as the root node. It is not only the top-level parent object in the hierarchy of storage objects and stream objects, but also the object that must be accessed before any child storage object or stream object can be accessed.
- storage object: An object in a compound file, similar to a directory in a file system. The parent of a storage object must be another storage object or the root storage object.
- stream object: An object in a compound file, similar to a file in a file system. The parent of a stream object must be a storage object or the root storage object.

#### OEID

A system-recognizable identifier of an **OE document**. It is included in the document. The system locates and loads the OE server application that supports the OE document based on the OEID, thereby enabling editing.

#### OE Extension

An [ExtensionAbility component](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/extensionability-overview) provided by Content Embed Kit for third-party applications to implement embedding and editing capabilities for documents in specific formats.

#### OE SA

OE SA is a system service that runs in an independent process. As the core scheduling and management module of OE, it interacts with underlying system capabilities, provides support for the upper-layer framework, and provides registration and management capabilities for the corresponding OE ExtensionAbility.

#### Client OE Object

A program object used by client developers to encapsulate object embedding and editing for an OE document. It can also interact with the OE server.

#### Server OE Object

A program object used by server developers to encapsulate object embedding and editing for an OE document. It points to the same OE document as the client OE object and can interact with the client OE object.

#### AMS

AMS (Ability Manager Service): Provides internal ConnectExtensionAbility/DisconnectExtensionAbility APIs for **OE SA** to start and stop OE Extensions.

#### BMS

BMS (Bundle Manager Service): Provides **OE SA** with the capability to query OE Extension information registered by installed applications, and supports dynamic addition, modification, and deletion of OE Extension information through event notifications.
