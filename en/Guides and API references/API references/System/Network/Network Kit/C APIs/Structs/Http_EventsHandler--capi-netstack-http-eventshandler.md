---
title: "Http_EventsHandler"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-netstack-http-eventshandler
fileName: capi-netstack-http-eventshandler
lang: en
section: "Guides and API references > API references > System > Network > Network Kit > C APIs > Structs"
updated: "2026-12-02 12:02:42"
---
# Http_EventsHandler

```
typedef struct Http_EventsHandler {...} Http_EventsHandler
```

#### Overview

Defines the callback for various HTTP events.

**Since**: 20

**Related module**: [netstack](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-netstack)

**Header file**: [net_http_type.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-net-http-type-h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| [Http_OnDataReceiveCallback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-net-http-type-h#http_ondatareceivecallback) onDataReceive | Callback invoked when a response body is received. For details, see [Http_OnDataReceiveCallback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-net-http-type-h#http_ondatareceivecallback). |
| [Http_OnProgressCallback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-net-http-type-h#http_onprogresscallback) onUploadProgress | Callback invoked when an upload is triggered. For details, see [Http_OnProgressCallback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-net-http-type-h#http_onprogresscallback). |
| [Http_OnProgressCallback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-net-http-type-h#http_onprogresscallback) onDownloadProgress | Callback invoked when a download is triggered. For details, see [Http_OnProgressCallback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-net-http-type-h#http_onprogresscallback). |
| [Http_OnHeaderReceiveCallback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-net-http-type-h#http_onheaderreceivecallback) onHeadersReceive | Callback invoked when a header is received. For details, see [Http_OnHeaderReceiveCallback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-net-http-type-h#http_onheaderreceivecallback). |
| [Http_OnVoidCallback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-net-http-type-h#http_onvoidcallback) onDataEnd | Callback invoked when the transmission is complete. For details, see [Http_OnVoidCallback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-net-http-type-h#http_onvoidcallback). |
| [Http_OnVoidCallback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-net-http-type-h#http_onvoidcallback) onCanceled | Callback invoked when the request is canceled. For details, see [Http_OnVoidCallback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-net-http-type-h#http_onvoidcallback). |
