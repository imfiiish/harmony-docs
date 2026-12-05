---
title: "ArkWeb_WebMessage*"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-web-arkweb-webmessage8h
fileName: capi-web-arkweb-webmessage8h
lang: en
section: "Guides and API references > API references > Application Framework > ArkWeb > C API > Structs"
updated: "2026-12-02 11:58:04"
---
# ArkWeb_WebMessage*

```
typedef struct ArkWeb_WebMessage* ArkWeb_WebMessagePtr
```

#### Overview

ArkWeb_WebMessage is a web message struct used for cross-context message communication. It defines the basic format and data carrying capability of messages. This struct serves as the fundamental data unit for web message communication, supporting the transfer of strings and binary data between native code and web pages.

**Usage scenario**

Used for message communication between the native side and web pages, for example:

- The native side sends control instructions or data to the web page.
- The web page sends user operation results or requested data to the native side.
- Asynchronous message passing and data synchronization across contexts.

**Since**: 12

**Related module**: [Web](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-web)

**Header file**: [arkweb_type.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkweb-type-h)
