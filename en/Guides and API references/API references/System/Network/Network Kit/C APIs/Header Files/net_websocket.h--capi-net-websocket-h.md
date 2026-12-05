---
title: "net_websocket.h"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-net-websocket-h
fileName: capi-net-websocket-h
lang: en
section: "Guides and API references > API references > System > Network > Network Kit > C APIs > Header Files"
updated: "2026-12-02 12:02:32"
---
# net_websocket.h

#### Overview

Defines the WebSocket client module APIs.

**File to include**: <network/netstack/net_websocket.h>

**Library**: libnet_websocket.so

**System capability**: SystemCapability.Communication.NetStack

**Since**: 11

**Related module**: [netstack](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-netstack)

#### Summary

#### Functions

| Name | Description |
| --- | --- |
| [struct WebSocket *OH_WebSocketClient_Constructor(WebSocket_OnOpenCallback onOpen, WebSocket_OnMessageCallback onMessage,WebSocket_OnErrorCallback onError, WebSocket_OnCloseCallback onclose)](#oh_websocketclient_constructor) | Constructor used to create a WebSocket client. |
| [int OH_WebSocketClient_AddHeader(struct WebSocket *client, struct WebSocket_Header header)](#oh_websocketclient_addheader) | Adds the header information to the client request. |
| [int OH_WebSocketClient_Connect(struct WebSocket *client, const char *url, struct WebSocket_RequestOptions options)](#oh_websocketclient_connect) | Connects the WebSocket client to the server. |
| [int OH_WebSocketClient_Send(struct WebSocket *client, char *data, size_t length)](#oh_websocketclient_send) | Sends data from the WebSocket client to the server. |
| [int OH_WebSocketClient_Close(struct WebSocket *client, struct WebSocket_CloseOption options)](#oh_websocketclient_close) | Closes the connection on the WebSocket client. |
| [int OH_WebSocketClient_Destroy(struct WebSocket *client)](#oh_websocketclient_destroy) | Releases the WebSocket connection context and resources. |

#### Function Description

#### OH_WebSocketClient_Constructor()

```
struct WebSocket *OH_WebSocketClient_Constructor(WebSocket_OnOpenCallback onOpen, WebSocket_OnMessageCallback onMessage,WebSocket_OnErrorCallback onError, WebSocket_OnCloseCallback onclose)
```

**Description**

Constructor used to create a WebSocket client.

**System capability**: SystemCapability.Communication.NetStack

**Since**: 11

**Parameters**

| Name | Description |
| --- | --- |
| [WebSocket_OnOpenCallback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-net-websocket-type-h#websocket_onopencallback) onOpen | Callback invoked when the WebSocket client receives an **open** message. |
| [WebSocket_OnMessageCallback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-net-websocket-type-h#websocket_onmessagecallback) onMessage | Callback invoked when the WebSocket client receives a **Message** message. |
| [WebSocket_OnErrorCallback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-net-websocket-type-h#websocket_onerrorcallback) onError | Callback invoked when the WebSocket client receives an **error** message. |
| [WebSocket_OnCloseCallback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-net-websocket-type-h#websocket_onclosecallback) onclose | Callback invoked when the WebSocket client receives a **close** message. |

**Returns**

| Type | Description |
| --- | --- |
| [struct WebSocket](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-netstack-websocket) * | Pointer to the WebSocket client if the operation is successful; **NULL** otherwise. |

#### OH_WebSocketClient_AddHeader()

```
int OH_WebSocketClient_AddHeader(struct WebSocket *client, struct WebSocket_Header header)
```

**Description**

Adds the header information to the client request.

**System capability**: SystemCapability.Communication.NetStack

**Since**: 11

**Parameters**

| Name | Description |
| --- | --- |
| [struct WebSocket](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-netstack-websocket) *client | Pointer to the WebSocket client. |
| [struct WebSocket_Header](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-netstack-websocket-header) header | Header information. |

**Returns**

| Type | Description |
| --- | --- |
| int | **0** if the operation is successful; a non-0 value otherwise. For details about the return values, see **OH_Websocket_ErrCode**. |

#### OH_WebSocketClient_Connect()

```
int OH_WebSocketClient_Connect(struct WebSocket *client, const char *url, struct WebSocket_RequestOptions options)
```

**Description**

Connects the WebSocket client to the server.

**System capability**: SystemCapability.Communication.NetStack

**Required permission**: ohos.permission.INTERNET

**Since**: 11

**Parameters**

| Name | Description |
| --- | --- |
| [struct WebSocket](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-netstack-websocket) *client | Pointer to the WebSocket client. |
| const char *url | IP address for the WebSocket client to connect to the server. |
| [struct WebSocket_RequestOptions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-netstack-websocket-requestoptions) options | Optional parameters for connection establishment. |

**Returns**

| Type | Description |
| --- | --- |
| int | **0** if the operation is successful; a non-0 value otherwise. For details about the return values, see **OH_Websocket_ErrCode**. |

#### OH_WebSocketClient_Send()

```
int OH_WebSocketClient_Send(struct WebSocket *client, char *data, size_t length)
```

**Description**

Sends data from the WebSocket client to the server.

**System capability**: SystemCapability.Communication.NetStack

**Required permission**: ohos.permission.INTERNET

**Since**: 11

**Parameters**

| Name | Description |
| --- | --- |
| [struct WebSocket](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-netstack-websocket) *client | WebSocket client. |
| char *data | Data sent by the WebSocket client. |
| size_t length | Length of the data sent by the client. Unit: Byte. |

**Returns**

| Type | Description |
| --- | --- |
| int | **0** if the operation is successful; a non-0 value otherwise. For details about the return values, see **OH_Websocket_ErrCode**. |

#### OH_WebSocketClient_Close()

```
int OH_WebSocketClient_Close(struct WebSocket *client, struct WebSocket_CloseOption options)
```

**Description**

Closes the connection on the WebSocket client.

**System capability**: SystemCapability.Communication.NetStack

**Required permission**: ohos.permission.INTERNET

**Since**: 11

**Parameters**

| Name | Description |
| --- | --- |
| [struct WebSocket](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-netstack-websocket) *client | WebSocket client. |
| [struct WebSocket_CloseOption](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-netstack-websocket-closeoption) options | Optional parameters for connection closure. |

**Returns**

| Type | Description |
| --- | --- |
| int | **0** if the operation is successful; a non-0 value otherwise. For details about the return values, see **OH_Websocket_ErrCode**. |

#### OH_WebSocketClient_Destroy()

```
int OH_WebSocketClient_Destroy(struct WebSocket *client)
```

**Description**

Releases the WebSocket connection context and resources. Usage:

1. Call [WebSocket_OnCloseCallback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-net-websocket-type-h#websocket_onclosecallback) to subscribe to the WebSocket connection close event, and call the [OH_WebSocketClient_Destroy](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-net-websocket-h#oh_websocketclient_destroy) method in the callback function.
2. Call [OH_WebSocketClient_Close](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-net-websocket-h#oh_websocketclient_close) to close the WebSocket connection.

Ensure that this API is called after the [WebSocket_OnCloseCallback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-net-websocket-type-h#websocket_onclosecallback) callback is triggered. Otherwise, socket leaks may occur and the connection may not be closed after the system memory resources are released.

**System capability**: SystemCapability.Communication.NetStack

**Required permission**: ohos.permission.INTERNET

**Since**: 11

**Parameters**

| Name | Description |
| --- | --- |
| [struct WebSocket](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-netstack-websocket) *client | WebSocket client. |

**Returns**

| Type | Description |
| --- | --- |
| int | **0** if the operation is successful; a non-0 value otherwise. For details about the return values, see **OH_Websocket_ErrCode**. |
