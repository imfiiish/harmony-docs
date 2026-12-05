---
title: "WebSocket"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-games/games-api-quickgame-runtime-websocket-0000002399796741
fileName: games-api-quickgame-runtime-websocket-0000002399796741
lang: cn
section: "开发与测试 > 游戏开发 > 游戏API参考 > 小游戏 > 快游戏 > 网络"
updated: "2026-10-26 08:59:39"
---
# WebSocket

WebSocket和标准H5接口相同。

#### 接口定义

| 接口 | 描述 |
| --- | --- |
| [var webSocket = new WebSocket(url, [protocol] );](#section1710761852316) | 创建WebSocket对象。 |
| [close(code, reason)](#section289314716310) | 关闭WebSocket连接。 |
| [send(data)](#section14781032321) | 发送数据。 |
| [webSocket.binaryType](#section19692155993217) | 显式指定收到的二进制数据类型。有效值为blob和arraybuffer。 |
| [webSocket.bufferedAmount](#section104112311339) | 获取还有多少字节的二进制数据没有发送出去。 |
| [webSocket.extensions](#section8364174911338) | 服务器所接受的扩展。 |
| [webSocket.onclose = callback](#section5239103210342) | 监听WebSocket连接关闭事件。 |
| [webSocket.onopen = callback](#section7220202433511) | 监听WebSocket连接打开事件。 |
| [webSocket.onmessage = callback](#section20765520183610) | 监听WebSocket接受到服务器的消息事件。 |
| [webSocket.onerror = callback(errMsg)](#section147711910389) | 监听WebSocket错误事件。 |
| [webSocket.protocol](#section1636113644018) | 返回实例对象使用的协议。 |
| [webSocket.readyState](#section393361013415) | 返回实例对象的当前状态。 |
| [webSocket.url](#section728142794114) | 连接的URL。 |

#### var webSocket = new WebSocket(url, [protocol] );

- 描述
  创建WebSocket对象。

- 参数
  | 参数 | 类型 | 必填(M)/选填(O) | 说明 |
  | --- | --- | --- | --- |
  | url | string | M | 指定连接的URL。 |
  | protocol | array | O | 指定可接受的子协议。 |

- 示例代码
  ```
  createWebSocket(item, url, request, response, protocol, cert) {
          let ws = new WebSocket(url, protocol, cert);
          ws.onopen = function () {
              item.addEvent("open");
              request(ws);
          };
          ws.onmessage = function (evt) {
              item.addEvent("message");
              response(evt.data);
          };
          ws.onerror = function (evt) {
              item.addEvent("error");
              item.setState(TEST_STATE.ERROR);
          };
          ws.onclose = function () {
              item.addEvent("close");
          };
          item.setState(TEST_STATE.RUNNING);
          return ws;
      }
  ```

#### close(code, reason)

- 描述
  关闭WebSocket连接。

- 参数
  | 参数 | 类型 | 必填(M)/选填(O) | 说明 |
  | --- | --- | --- | --- |
  | code | number | O | 一个数字值，表示关闭连接的状态号。 |
  | reason | string | O | 一个可读的字符串，表示连接被关闭的原因。 |

#### send(data)

- 描述
  发送数据。

- 参数
  | 参数 | 类型 | 必填(M)/选填(O) | 说明 |
  | --- | --- | --- | --- |
  | data | string/arraybuffer | M | 需要发送的内容。 |

#### webSocket.binaryType

- 描述
  显式指定收到的二进制数据类型。有效值为blob和arraybuffer。

#### webSocket.bufferedAmount

- 描述
  获取还有多少字节的二进制数据没有发送出去。

#### webSocket.extensions

- 描述
  服务器所接受的扩展。

#### webSocket.onclose = callback

- 描述
  监听WebSocket连接关闭事件。

- 参数
  | 参数 | 类型 | 必填(M)/选填(O) | 说明 |
  | --- | --- | --- | --- |
  | callback | function | M | WebSocket连接关闭事件的回调函数。 |

#### webSocket.onopen = callback

- 描述
  监听WebSocket连接打开事件。

- 参数
  | 参数 | 类型 | 必填(M)/选填(O) | 说明 |
  | --- | --- | --- | --- |
  | callback | function | M | WebSocket连接打开事件的回调函数。 |

#### webSocket.onmessage = callback

- 描述
  监听WebSocket接受到服务器的消息事件。

- 参数
  | 参数 | 类型 | 必填(M)/选填(O) | 说明 |
  | --- | --- | --- | --- |
  | callback | function | M | 当WebSocket接受到服务器发来的消息时触发的事件。 |
  - callback回调函数参数
    | 参数 | 类型 | 说明 |
    | --- | --- | --- |
    | data | string/arraybuffer | 服务器返回的消息。 |

#### webSocket.onerror = callback(errMsg)

- 描述
  监听WebSocket错误事件。

- 参数
  | 参数 | 类型 | 必填(M)/选填(O) | 说明 |
  | --- | --- | --- | --- |
  | callback | function | M | WebSocket错误事件的回调函数。 |
  - callback回调函数参数
    | 参数 | 类型 | 说明 |
    | --- | --- | --- |
    | errMsg | string | 错误信息。 |

#### webSocket.protocol

- 描述
  返回实例对象使用的协议。

#### webSocket.readyState

- 描述
  返回实例对象的当前状态的状态码。
- 状态码
  | 状态码 | 值 | 意义 |
  | --- | --- | --- |
  | CONNECTING | 0 | 正在连接。 |
  | OPEN | 1 | 连接成功，可以通信。 |
  | CLOSING | 2 | 连接正在关闭。 |
  | CLOSED | 3 | 连接已经关闭，或者打开连接失败。 |

#### webSocket.url

- 描述
  连接的URL。
