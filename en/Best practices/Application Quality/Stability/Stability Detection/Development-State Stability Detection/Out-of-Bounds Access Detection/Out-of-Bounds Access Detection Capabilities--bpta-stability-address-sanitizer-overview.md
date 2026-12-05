---
title: "Out-of-Bounds Access Detection Capabilities"
source: https://developer.huawei.com/consumer/en/doc/doccenter-app-quality/bpta-stability-address-sanitizer-overview
fileName: bpta-stability-address-sanitizer-overview
lang: en
section: "Best practices > Application Quality > Stability  > Stability Detection > Development-State Stability Detection > Out-of-Bounds Access Detection"
updated: "2026-11-23 13:53:40"
---
# Out-of-Bounds Access Detection Capabilities

The out-of-bounds access detection feature helps you detect invalid memory access issues during debugging and stress testing, such as out-of-bounds read/write, Use-After-Free, and Double-Free. It is often difficult to directly determine the root cause of these issues based on crash logs. To address this, DevEco Studio provides multiple detection tools, such as AddressSanitizer (ASan), Hardware-assisted AddressSanitizer (HWASan), Memory Debug (MemDebug), and GWP-ASan, to monitor memory access behavior during runtime, promptly capture and report potential out-of-bounds access issues, and improve the efficiency of issue detection and the accuracy of issue locating. These tools differ in terms of detection accuracy, performance overhead, and use scenarios, and are suitable for different phases of development, debugging, and commercial release.

| Key Competency | ASan | HWASan | MemDebug | GWP-ASan |
| --- | --- | --- | --- | --- |
| **Overview** | Detects out-of-bounds issues based on the shadow memory and red zone mechanisms. | Detects out-of-bounds issues based on the pointer tag and shadow memory mechanisms by implementing tag verification through hardware support. | Uses an isolation area combined with a poisoning padding mechanism and reuses HWASan's tag verification to detect some issues. | Intercepts some heap allocations through sampling instrumentation to detect typical memory errors such as use-after-free and heap overflow. |
| **Advantage** | Strong detection capability, covering a wide range of types. | Compared with ASan, HWASan does not require a red zone to detect buffer overflows. This not only significantly reduces memory consumption but also avoids the issue of undetected overflows that can occur with ASan.HWASan does not require an isolation area for use-after-free detection, avoiding missed detections that ASan may encounter.For the scenario of double-free, HWASan can detect the issue without requiring code instrumentation.HWASan can also detect the stack usage after the return. | No app adaptation required. | No app adaptation required.< 5% performance impact, which is very lightweight. |
| **Disadvantage** | App adaptation and instrumentation required.2x CPU and memory overhead. | App adaptation and instrumentation required.2x CPU overhead and 10% to 35% memory impact. | Limited detection capability.10% to 20% performance and memory impact. | Limited detection capability. |
| **Application Scenario** | Development state (debugging and pressure testing). | Development state (debugging and pressure testing). | Development state (debugging and pressure testing). | Runtime state (commercial use). |

1. ASan, HWASan, and MemDebug affect app performance and are applicable only to the development, debugging, and pressure testing phases. Before releasing an app, ensure that these features are disabled. (Method: decompress the HAP package and check whether the module.json file contains the asanEnable or hwasanEnable field and whether the field values are true.)
2. ASan consumes more resources than HWASan. Therefore, you are advised to use HWASan first.
