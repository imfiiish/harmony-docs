---
title: "Agent Framework Kit"
source: https://developer.huawei.com/consumer/en/doc/doccenter-release-notes/js-apidiff-agentframeworkkit-7003
fileName: js-apidiff-agentframeworkkit-7003
lang: en
section: "Release Notes > HarmonyOS Version > Latest Version (26.0.0) > 26.0.0 > OS Capabilities > API Change List > APIs Introduced in 26.0.0 Release"
updated: "2026-09-14 03:12:04"
---
# Agent Framework Kit

| Change Type | Old Version | New Version | d.ts File |
| --- | --- | --- | --- |
| API deleted | Class Name：global； API declaration：export enum AgentOperation Difference：export enum AgentOperation | NA | api/@hms.ai.A2A.d.ts |
| API deleted | Class Name：AgentOperation； API declaration：EXECUTE = 0 Difference：EXECUTE = 0 | NA | api/@hms.ai.A2A.d.ts |
| API deleted | Class Name：AgentOperation； API declaration：CANCEL = 1 Difference：CANCEL = 1 | NA | api/@hms.ai.A2A.d.ts |
| API deleted | Class Name：AgentOperation； API declaration：CLEAR_CONTEXT = 2 Difference：CLEAR_CONTEXT = 2 | NA | api/@hms.ai.A2A.d.ts |
| API deleted | Class Name：AgentOperation； API declaration：PERCEPTION_SUGGEST = 3 Difference：PERCEPTION_SUGGEST = 3 | NA | api/@hms.ai.A2A.d.ts |
| API deleted | Class Name：RequestContext； API declaration：getClientSessionId(): string \| undefined; Difference：getClientSessionId(): string \| undefined; | NA | api/@hms.ai.A2A.d.ts |
| Function changed | Class Name：global； API declaration：export type OnDataCallback = (method: AgentOperation, context: RequestContext) => void; Difference：method: AgentOperation | Class Name：global； API declaration：export type OnDataCallback = (method: string, context: RequestContext) => void; Difference：method: string | api/@hms.ai.A2A.d.ts |
