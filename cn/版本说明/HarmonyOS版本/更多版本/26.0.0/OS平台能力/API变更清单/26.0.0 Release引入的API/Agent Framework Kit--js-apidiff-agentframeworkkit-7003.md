---
title: "Agent Framework Kit"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-release-notes/js-apidiff-agentframeworkkit-7003
fileName: js-apidiff-agentframeworkkit-7003
lang: cn
section: "版本说明 > HarmonyOS版本 > 更多版本 > 26.0.0 > OS平台能力 > API变更清单 > 26.0.0 Release引入的API"
updated: "2026-11-30 09:44:12"
---
# Agent Framework Kit

| 操作 | 旧版本 | 新版本 | d.ts文件 |
| --- | --- | --- | --- |
| 删除API | 类名：global； API声明：export enum AgentOperation 差异内容：export enum AgentOperation | NA | api/@hms.ai.A2A.d.ts |
| 删除API | 类名：AgentOperation； API声明：EXECUTE = 0 差异内容：EXECUTE = 0 | NA | api/@hms.ai.A2A.d.ts |
| 删除API | 类名：AgentOperation； API声明：CANCEL = 1 差异内容：CANCEL = 1 | NA | api/@hms.ai.A2A.d.ts |
| 删除API | 类名：AgentOperation； API声明：CLEAR_CONTEXT = 2 差异内容：CLEAR_CONTEXT = 2 | NA | api/@hms.ai.A2A.d.ts |
| 删除API | 类名：AgentOperation； API声明：PERCEPTION_SUGGEST = 3 差异内容：PERCEPTION_SUGGEST = 3 | NA | api/@hms.ai.A2A.d.ts |
| 删除API | 类名：RequestContext； API声明：getClientSessionId(): string \| undefined; 差异内容：getClientSessionId(): string \| undefined; | NA | api/@hms.ai.A2A.d.ts |
| 函数变更 | 类名：global； API声明：export type OnDataCallback = (method: AgentOperation, context: RequestContext) => void; 差异内容：method: AgentOperation | 类名：global； API声明：export type OnDataCallback = (method: string, context: RequestContext) => void; 差异内容：method: string | api/@hms.ai.A2A.d.ts |
