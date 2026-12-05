---
title: "ArkWeb_ResourceHandler_"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-web-arkweb-resourcehandler
fileName: capi-web-arkweb-resourcehandler
lang: en
section: "Guides and API references > API references > Application Framework > ArkWeb > C API > Structs"
updated: "2026-12-02 11:57:09"
---
# ArkWeb_ResourceHandler_

```
typedef struct ArkWeb_ResourceHandler_ ArkWeb_ResourceHandler
```

#### Overview

The ArkWeb_ResourceHandler struct is a resource handler for processing intercepted scheme requests. After ArkWeb_SchemeHandler intercepts a request of a specified scheme, this struct can be used to return custom response data to the Web component, including the response status code, response headers, and response body. This struct is passed as a parameter in the onRequestStart callback, through which developers can implement fully custom responses to intercepted requests.

**Since**: 12

**Related module**: [Web](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-web)

**System capability**: SystemCapability.Web.Webview.Core

**Header file**: [arkweb_scheme_handler.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkweb-scheme-handler-h)
