---
title: "Detecting Address Sanitizer"
source: https://developer.huawei.com/consumer/en/doc/doccenter-app-quality/bpta-stability-runtime-address-sanitizer-detection
fileName: bpta-stability-runtime-address-sanitizer-detection
lang: en
section: "Best practices > Application Quality > Stability  > Stability Detection > Runtime-State Stability Detection"
updated: "2026-11-23 13:53:33"
---
# Detecting Address Sanitizer

#### Definition

Address sanitizer occurs when a program accesses a memory area that does not belong to it. As a result, data is modified unexpectedly, the program crashes, or unexpected behavior occurs. This error usually occurs when the memory that does not belong to the current process is read or written. It mainly involves three types of memory: global storage area (.data/.bss), heap memory, and stack memory.

#### Detection Principles and Usage

For details, see [Out-of-Bounds Access Detection](https://developer.huawei.com/consumer/en/doc/doccenter-app-quality/bpta-stability-ram-detection).

#### Subscribing to Address Sanitizer Events

After an out-of-bounds access event occurs, see [Address Sanitizer Events](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/address-sanitizer-events).
