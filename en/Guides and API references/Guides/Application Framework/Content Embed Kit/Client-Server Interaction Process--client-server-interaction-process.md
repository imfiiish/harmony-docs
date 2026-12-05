---
title: "Client-Server Interaction Process"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/client-server-interaction-process
fileName: client-server-interaction-process
lang: en
section: "Guides and API references > Guides > Application Framework > Content Embed Kit"
updated: "2026-12-02 11:49:43"
---
# Client-Server Interaction Process

The [OE](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/content-embed-kit-terminology#oe) framework uses the ExtensionAbility mechanism for extension. Its main architecture elements include [OE Extension](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/content-embed-kit-terminology#oe-extension) and [OE SA](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/content-embed-kit-terminology#oe-sa). External dependency elements include [AMS](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/content-embed-kit-terminology#ams) and [BMS](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/content-embed-kit-terminology#bms).

The following describes the interaction process between an OE client and server. The client relies on the server's OE Extension to perform document embedding and editing operations, while the server is responsible for unified registration and management of OE Extensions. At runtime, the server **dynamically starts** the corresponding OE Extension instance based on the client request to respond to document processing requirements.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c/v3/WohU7usZRhSfdUelY45xNQ/en-us_image_0000002800109656.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T130427Z&HW-CC-Expire=31536000000&HW-CC-Sign=5DD364BD57743DDF83EF0D683AAAC7ABC5B20D92FBEE894226FA65F3E4CE9AB4)

The following figure shows the development sequence diagram for inter-application content embedding and collaborative editing.

For details about client and server development steps, see [Client Application Development](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/content-embed-client-guidelines) and [Server Application Development](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/content-embed-server-guidelines).

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2d/v3/Z6wXj1VcQmi37ZdqWjvmUQ/en-us_image_0000002828549549.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T130427Z&HW-CC-Expire=31536000000&HW-CC-Sign=AE3128339B61A23ABFA40F17B454122014EAEF34C3CAF3D54B38AF7E82605B54)

1. Create an OE document: A client can create an OE document in three ways: based on an OEID, based on a file, or by loading an OE format file.
2. Create a client OE object: The client creates a client OE object based on the OE document, associates the OE document with the client OE object, and uses the object to communicate with the server. After the client OE object is created, the client must register callbacks for the object to respond to notifications from the OE server.
3. Start the OE Extension: When embedding or editing an OE document, the OE client application must call OE framework APIs to notify the OE server to start the OE Extension component.
4. Register OE Extension callbacks: After the OE Extension component of the OE server application starts, OE Extension callbacks must be registered in the entry function of the OE Extension component to respond to client requests.
5. Register server OE object callbacks: After the OE Extension component of the OE server application starts, the client OE object is bound to the server OE object. At this point, callback functions must be registered for the server OE object to respond to OE client requests.
6. Obtain the OE document snapshot: When the OE client embeds an OE document, the document can be displayed as a document snapshot in the OE client UI. After the OE Extension starts, the OE client obtains the document snapshot from the server.
7. Edit the OE document: After the OE Extension starts, the OE client notifies the OE server to edit the OE document. The OE server application must then start the corresponding UIAbility to edit the document.
