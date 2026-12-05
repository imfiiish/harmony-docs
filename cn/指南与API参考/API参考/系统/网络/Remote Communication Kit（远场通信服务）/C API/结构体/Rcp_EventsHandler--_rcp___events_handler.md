---
title: "Rcp_EventsHandler"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/_rcp___events_handler
fileName: _rcp___events_handler
lang: cn
section: "指南与API参考 > API参考 > 系统 > 网络 > Remote Communication Kit（远场通信服务） > C API > 结构体"
updated: "2026-11-30 07:26:36"
---
# Rcp_EventsHandler

#### 概述

监听不同HTTP事件的回调函数。

**起始版本：** 5.0.0(12)

**相关模块：** [RemoteCommunication](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/remote-communication-overview)

**所在头文件：** [rcp.h](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/rcp_8h)

#### 汇总

#### 成员变量

| 名称 | 描述 |
| --- | --- |
| [Rcp_OnDataReceiveCallback](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/_rcp___on_data_receive_callback) [onDataReceive](#ondatareceive) | 收到响应体时的回调函数。 |
| [Rcp_OnProgressCallback](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/_rcp___on_progress_callback) [onUploadProgress](#onuploadprogress) | 上传时调用的回调函数。 |
| [Rcp_OnProgressCallback](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/_rcp___on_progress_callback) [onDownloadProgress](#ondownloadprogress) | 下载时调用的回调函数。 |
| [Rcp_OnHeaderReceiveCallback](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/_rcp___on_header_receive_callback) [onHeaderReceive](#onheaderreceive) | 收到header时的回调函数。 |
| [Rcp_OnVoidCallback](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/_rcp___on_void_callback) [onDataEnd](#ondataend) | 传输结束时的回调函数。 |
| [Rcp_OnVoidCallback](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/_rcp___on_void_callback) [onCanceled](#oncanceled) | 请求或会话被取消时的回调函数。 |

#### 结构体成员变量说明

#### onCanceled

```
Rcp_OnVoidCallback Rcp_EventsHandler::onCanceled
```

**描述**

请求或会话被取消时的回调函数。

#### onDataEnd

```
Rcp_OnVoidCallback Rcp_EventsHandler::onDataEnd
```

**描述**

传输结束时的回调函数。

#### onDataReceive

```
Rcp_OnDataReceiveCallback Rcp_EventsHandler::onDataReceive
```

**描述**

收到响应体时的回调函数。

#### onDownloadProgress

```
Rcp_OnProgressCallback Rcp_EventsHandler::onDownloadProgress
```

**描述**

下载时调用的回调函数。

#### onHeaderReceive

```
Rcp_OnHeaderReceiveCallback Rcp_EventsHandler::onHeaderReceive
```

**描述**

收到header时的回调函数。

#### onUploadProgress

```
Rcp_OnProgressCallback Rcp_EventsHandler::onUploadProgress
```

**描述**

上传时调用的回调函数。
