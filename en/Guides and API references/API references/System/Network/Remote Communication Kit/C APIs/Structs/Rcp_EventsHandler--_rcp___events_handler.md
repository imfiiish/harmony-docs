---
title: "Rcp_EventsHandler"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___events_handler
fileName: _rcp___events_handler
lang: en
section: "Guides and API references > API references > System > Network > Remote Communication Kit > C APIs > Structs"
updated: "2026-12-02 12:02:41"
---
# Rcp_EventsHandler

#### Overview

Callback function for listening for various HTTP events.

**Since:** 5.0.0(12)

**Related module:** [RemoteCommunication](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/remote-communication-overview)

**Header file:** [rcp.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/rcp_8h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| [Rcp_OnDataReceiveCallback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___on_data_receive_callback) [onDataReceive](#ondatareceive) | Callback function triggered when a response body is returned. |
| [Rcp_OnProgressCallback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___on_progress_callback) [onUploadProgress](#onuploadprogress) | Callback function triggered upon upload. |
| [Rcp_OnProgressCallback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___on_progress_callback) [onDownloadProgress](#ondownloadprogress) | Callback function triggered upon download. |
| [Rcp_OnHeaderReceiveCallback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___on_header_receive_callback) [onHeaderReceive](#onheaderreceive) | Callback function triggered when a header is returned. |
| [Rcp_OnVoidCallback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___on_void_callback) [onDataEnd](#ondataend) | Callback function triggered when transmission ends. |
| [Rcp_OnVoidCallback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___on_void_callback) [onCanceled](#oncanceled) | Callback function triggered when a request or session is canceled. |

#### Struct Member Variable Description

#### onCanceled

```
Rcp_OnVoidCallback Rcp_EventsHandler::onCanceled
```

**Description**

Callback function triggered when a request or session is canceled.

#### onDataEnd

```
Rcp_OnVoidCallback Rcp_EventsHandler::onDataEnd
```

**Description**

Callback function triggered when transmission ends.

#### onDataReceive

```
Rcp_OnDataReceiveCallback Rcp_EventsHandler::onDataReceive
```

**Description**

Callback function triggered when a response body is returned.

#### onDownloadProgress

```
Rcp_OnProgressCallback Rcp_EventsHandler::onDownloadProgress
```

**Description**

Callback function triggered upon download.

#### onHeaderReceive

```
Rcp_OnHeaderReceiveCallback Rcp_EventsHandler::onHeaderReceive
```

**Description**

Callback function triggered when a header is returned.

#### onUploadProgress

```
Rcp_OnProgressCallback Rcp_EventsHandler::onUploadProgress
```

**Description**

Callback function triggered upon upload.
