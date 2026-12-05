---
title: "ArkWeb_ResourceRequest_"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-web-arkweb-resourcerequest
fileName: capi-web-arkweb-resourcerequest
lang: en
section: "Guides and API references > API references > Application Framework > ArkWeb > C API > Structs"
updated: "2026-12-02 11:57:40"
---
# ArkWeb_ResourceRequest_

```
typedef struct ArkWeb_ResourceRequest_ ArkWeb_ResourceRequest
```

#### Overview

ArkWeb_ResourceRequest is a struct that contains detailed information about an intercepted scheme request, including the request URL, HTTP method, request headers, and other metadata. This struct is passed as a parameter in the onRequestStart callback of ArkWeb_SchemeHandler and is applicable to scenarios such as custom protocol handling and resource interception. It helps developers implement features like cross-origin request control and local resource mapping, thereby enhancing security and performance. Developers can use it to obtain complete information about the intercepted request and decide whether to intercept it and how to construct a custom response.

**Since**: 12

**Related module**: [Web](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-web)

**System capability**: SystemCapability.Web.Webview.Core

**Header file**: [arkweb_scheme_handler.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkweb-scheme-handler-h)
