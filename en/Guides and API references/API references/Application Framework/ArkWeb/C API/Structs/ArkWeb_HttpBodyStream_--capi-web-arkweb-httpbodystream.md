---
title: "ArkWeb_HttpBodyStream_"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-web-arkweb-httpbodystream
fileName: capi-web-arkweb-httpbodystream
lang: en
section: "Guides and API references > API references > Application Framework > ArkWeb > C API > Structs"
updated: "2026-12-02 11:57:49"
---
# ArkWeb_HttpBodyStream_

```
typedef struct ArkWeb_HttpBodyStream_ ArkWeb_HttpBodyStream
```

#### Overview

ArkWeb_HttpBodyStream is an HTTP request body stream structure used to obtain the body data of an HTTP request in custom Scheme request interception scenarios. When an HTTP request containing a request body, such as POST, is intercepted, the raw byte stream data of the request body can be read through this structure. This structure is usually used together with ArkWeb_ResourceRequest to obtain complete request information in the callback of ArkWeb_SchemeHandler.

**Since**: 12

**Related module**: [Web](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-web)

**System capability**: SystemCapability.Web.Webview.Core

**Header file**: [arkweb_scheme_handler.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkweb-scheme-handler-h)
