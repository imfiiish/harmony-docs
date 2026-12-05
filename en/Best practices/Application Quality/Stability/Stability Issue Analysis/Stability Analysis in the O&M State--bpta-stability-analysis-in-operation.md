---
title: "Stability Analysis in the O&M State"
source: https://developer.huawei.com/consumer/en/doc/doccenter-app-quality/bpta-stability-analysis-in-operation
fileName: bpta-stability-analysis-in-operation
lang: en
section: "Best practices > Application Quality > Stability  > Stability Issue Analysis"
updated: "2026-11-23 13:53:32"
---
# Stability Analysis in the O&M State

Application Performance Management Service ([APMS](https://developer.huawei.com/consumer/en/doc/app/agc-help-apms-introduction-0000002236333914)) is an intelligent O&M platform developed by Huawei for HarmonyOS app developers. It builds a full-link quality assurance system covering fault indicators, fault alarms, fault analysis, and quality reports. This helps developers continuously monitor the stability and performance of apps after they are released, enabling quick detection, precise locating, and efficient rectification of issues.

This section focuses on the three core capabilities of the APMS platform: fault indicators, fault alarms, and fault analysis. It provides a series of practical analysis approaches, locating methods, and rectification strategies based on the three most common stability issues on the live network of HarmonyOS apps: app crashes, memory leaks, and app freeze. The capabilities are described as follows:

- Fault indicators: A unified real-time indicator dashboard is provided to display key stability and performance indicators. Drill-down analysis is supported by multiple dimensions such as system version, device model, and app version. In addition, indicator trend comparison before and after version release is supported, helping developers detect quality deterioration introduced by new versions in a timely manner and providing accurate data for quick decision-making (such as version rollback or emergency fixing).
- Fault alarm: Alarm policies can be flexibly configured for specific versions or indicator types (such as sudden increase in crash rate and memory usage exceeding the threshold). When an indicator reaches the preset threshold, the system automatically triggers an alarm and pushes the alarm to the relevant owner in real time through email, SMS, or webhook callback. This ensures that developers can intervene in a timely manner before the issue spreads, minimizing public opinion risks and business losses.
- Fault analysis: Based on the HarmonyOS app fault mode library, the system performs in-depth analysis of device-side events and log data, and automatically completes fault clustering and preliminary root cause determination. For crash and screen freezing scenarios, the system provides detailed log stacks, sampling stacks, memory snapshots, and problem analysis evidence chains. It supports the upload of symbol tables to restore the original stack and accurately locate the fault boundary. In addition, the system integrates the AI diagnosis capability of the large model to implement intelligent root cause recommendation and demarcation analysis, significantly shortening the troubleshooting period.

Based on the preceding capabilities, this section systematically sorts out the complete practice path from discovery, warning, locating, to rectification and verification for three types of typical stability issues. Each case is based on actual scenarios and considers both methodologies and operation details, aiming to provide HarmonyOS developers with a set of replicable, referable, and implementable practical guides.
