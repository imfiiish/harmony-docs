---
title: "Push Kit"
source: https://developer.huawei.com/consumer/en/doc/doccenter-release-notes/js-apidiff-pushkit-6003
fileName: js-apidiff-pushkit-6003
lang: en
section: "Release Notes > HarmonyOS Version > More Versions > 6.0.0(20) > OS Capabilities > API Change List > APIs Introduced in 6.0.0(20) Beta3"
updated: "2026-09-14 03:12:13"
---
# Push Kit

| Change Type | Old Version | New Version | d.ts File |
| --- | --- | --- | --- |
| API added | NA | Class Name: pushService; API declaration: function on(type: 'distributedMessageReceive', callee: Callee, callback: DistributedMessageCallback): void; Difference: function on(type: 'distributedMessageReceive', callee: Callee, callback: DistributedMessageCallback): void; | api/@hms.core.push.pushService.d.ts |
| API added | NA | Class Name: pushService; API declaration: function off(type: 'distributedMessageReceive', callback?: DistributedMessageCallback): void; Difference: function off(type: 'distributedMessageReceive', callback?: DistributedMessageCallback): void; | api/@hms.core.push.pushService.d.ts |
| API added | NA | Class Name: pushService; API declaration: type DistributedMessageCallback = (PushPayload: pushCommon.PushPayload) => Promise<DistributedMessageResult>; Difference: type DistributedMessageCallback = (PushPayload: pushCommon.PushPayload) => Promise<DistributedMessageResult>; | api/@hms.core.push.pushService.d.ts |
| API added | NA | Class Name: pushService; API declaration: interface DistributedMessageResult Difference: interface DistributedMessageResult | api/@hms.core.push.pushService.d.ts |
| API added | NA | Class Name: DistributedMessageResult; API declaration: resultCode: ResultCode; Difference: resultCode: ResultCode; | api/@hms.core.push.pushService.d.ts |
| API added | NA | Class Name: pushService; API declaration: enum ResultCode Difference: enum ResultCode | api/@hms.core.push.pushService.d.ts |
| API added | NA | Class Name: ResultCode; API declaration: SUCCESS = 0 Difference: SUCCESS = 0 | api/@hms.core.push.pushService.d.ts |
| API added | NA | Class Name: ResultCode; API declaration: FAILED = 1 Difference: FAILED = 1 | api/@hms.core.push.pushService.d.ts |
