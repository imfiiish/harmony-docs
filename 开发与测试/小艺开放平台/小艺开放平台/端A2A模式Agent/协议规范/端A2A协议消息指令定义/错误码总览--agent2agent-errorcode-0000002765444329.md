---
title: "错误码总览"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-celia/agent2agent-errorcode-0000002765444329
fileName: agent2agent-errorcode-0000002765444329
lang: cn
section: "开发与测试 > 小艺开放平台 > 小艺开放平台 > 端A2A模式Agent > 协议规范 > 端A2A协议消息指令定义"
updated: "2026-11-02 09:09:39"
---
# 错误码总览

| 错误码 | 错误码类型 | 触发方向 | 说明 |
| --- | --- | --- | --- |
| -32700 | JSON-RPC 2.0 | 双向 | JSON解析失败，收到的JSON格式非法。 |
| -32600 | JSON-RPC 2.0 | 双向 | 非法请求对象，不符合JSON-RPC规范。 |
| -32602 | JSON-RPC 2.0 | 双向 | 参数非法，类型错误或缺少必填字段。 |
| -32603 | JSON-RPC 2.0 | 双向 | 服务端内部错误。 |
| -32001 | JSON-RPC 2.0 | Agent发送至小艺 | TaskNotFoundError，task ID不存在或无权访问。 |
| -32002 | JSON-RPC 2.0 | Agent发送至小艺 | TaskNotCancelableError，task无法取消（已完成或当前阶段不支持）。 |
| -32004 | JSON-RPC 2.0 | Agent发送至小艺 | UnsupportedOperationError，操作不支持（如向已终止的task发消息）。 |
| 99911113 | HarmonyOS扩展 | 双向 | 流控失败。 |
| 99911114 | HarmonyOS扩展 | 双向 | 风控失败。 |
| 99911200 | HarmonyOS扩展 | Agent发送至小艺 | task已经失效。 |
| 99911222 | HarmonyOS扩展 | Agent发送至小艺 | contextId已失效，请重新请求。 |
