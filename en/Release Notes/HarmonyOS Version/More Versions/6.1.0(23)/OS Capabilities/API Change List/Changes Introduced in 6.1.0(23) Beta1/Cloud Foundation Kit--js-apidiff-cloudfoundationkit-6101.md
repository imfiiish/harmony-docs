---
title: "Cloud Foundation Kit"
source: https://developer.huawei.com/consumer/en/doc/doccenter-release-notes/js-apidiff-cloudfoundationkit-6101
fileName: js-apidiff-cloudfoundationkit-6101
lang: en
section: "Release Notes > HarmonyOS Version > More Versions > 6.1.0(23) > OS Capabilities > API Change List > Changes Introduced in 6.1.0(23) Beta1"
updated: "2026-09-14 03:12:11"
---
# Cloud Foundation Kit

| Change Type | Old Version | New Version | d.ts File |
| --- | --- | --- | --- |
| Function changed | Class Name: cloudResPrefetch; API declaration: function getPrefetchResult(mode: PrefetchMode): Promise<PrefetchResult>; Difference: NA | Class Name: cloudResPrefetch; API declaration: function getPrefetchResult(mode: PrefetchMode, params?: PrefetchParams): Promise<PrefetchResult>; Difference: params?: PrefetchParams | api/@hms.core.deviceCloudGateway.cloudResPrefetch.d.ts |
| Function changed | Class Name: cloudResPrefetch; API declaration: function getPrefetchResult(mode: PrefetchMode, callback: AsyncCallback<PrefetchResult>): void; Difference: NA | Class Name: cloudResPrefetch; API declaration: function getPrefetchResult(mode: PrefetchMode, callback: AsyncCallback<PrefetchResult>, params?: PrefetchParams): void; Difference: params?: PrefetchParams | api/@hms.core.deviceCloudGateway.cloudResPrefetch.d.ts |
| API added | NA | Class Name: PrefetchMode; API declaration: LINK_PREFETCH = 3 Difference: LINK_PREFETCH = 3 | api/@hms.core.deviceCloudGateway.cloudResPrefetch.d.ts |
| API added | NA | Class Name: cloudResPrefetch; API declaration: interface PrefetchParams Difference: interface PrefetchParams | api/@hms.core.deviceCloudGateway.cloudResPrefetch.d.ts |
| API added | NA | Class Name: PrefetchParams; API declaration: link?: string; Difference: link?: string; | api/@hms.core.deviceCloudGateway.cloudResPrefetch.d.ts |
