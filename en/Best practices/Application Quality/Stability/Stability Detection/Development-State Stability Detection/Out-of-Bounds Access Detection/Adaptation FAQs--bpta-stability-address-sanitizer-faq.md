---
title: "Adaptation FAQs"
source: https://developer.huawei.com/consumer/en/doc/doccenter-app-quality/bpta-stability-address-sanitizer-faq
fileName: bpta-stability-address-sanitizer-faq
lang: en
section: "Best practices > Application Quality > Stability  > Stability Detection > Development-State Stability Detection > Out-of-Bounds Access Detection"
updated: "2026-11-23 13:54:04"
---
# Adaptation FAQs

#### Why Precision Loss Occurs During napi int64 Conversion of HWASan

Due to the syntax restrictions of ArkTS/JS, numbers of the **Number** type are represented by double-precision floating-point numbers. Only numbers in the range of [-(2^53 - 1), (2^53 - 1)] can be accurately represented, that is, 54-bit binary numbers. For a 64-bit address, only the lower 40 bits are valid for addressing. When HWASan is disabled, the upper 24 bits of the address are 0. Therefore, the **Number** type can be used to represent the exact address. After HWASan is enabled, a random tag is added to the upper 8 bits of the address. The final address is a 64-bit number with the upper 8 bits as the tag and the lower 40 bits as the actual address. In this case, if the 64-bit address is stored using double precision, precision loss occurs, causing the actual address in the lower 40 bits to be offset. As a result, HWASan detects an out-of-bounds address access.

In Node-API, **napi_create_int64** is used to convert a 64-bit number into a **Number** type in TypeScript, where precision loss occurs. When the third-party library aki is used for implicit conversion, the underlying layer also calls this API, which may also cause precision loss.

To avoid this issue, use **bigint** in ArkTS/JS to store addresses that exceed the precision of the **Number** type. Replace the Node-APIs with [napi_create_bigint_int64](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/use-napi-about-bigint#napi_create_bigint_int64) and [napi_get_value_bigint_int64](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/use-napi-about-bigint#napi_get_value_bigint_int64).

#### The App Implements a Memory Check Mechanism Similar to HWASan or Uses Tags As Type Markers to Implement the Name Box Mechanism, Which Conflicts with HWASan. Why?

HWASan uses the upper 8 bits of an address to store tags for detecting memory corruption issues. The check mechanism implemented by the app also marks and checks the upper 8 bits of the address. As a result, the two methods conflict with each other. The app needs to select a solution that adapts to itself or disable HWASan.

#### What Should I Do If HWASan Reports Heap-Buffer-Overflow and Finds the Stack Is Difficult to Locate and the Out-of-Bounds Size is Too Large?

When HWASan reports heap-buffer-overflow, analyze the overflow stack. If the probability of memory corruption is low, the size is usually too large. Analyze the threads corresponding to **free** and **use** based on logs and services, and check the **ringbuffer** print of the thread. Check the thread whose main thread is **use**. In the log, **rb:(102300/102300)** indicates that **ringbuffer** is set to **102300** and is full.

```
// T0: thread ID; stack: stack memory range; sz: stack size; tls: thread local storage range; rb: ringbuffer status; records: number of records; tid: system thread ID
Thread: T0 0x005a00002000 stack: [0x007ed30ba000,0x007ed38b9000) sz: 8384512 tls: [0x0059d8b7df20,0x0059d8b7e738) rb:(102300/102300) records(2033100/o:0) tid: 668
```

In this case, you can adjust the HWASan parameters. For details about how to adjust the parameters, see [Configuring Parameters](https://developer.huawei.com/consumer/en/doc/doccenter-app-quality/bpta-stability-hwasan-detection#section1496994494018). Set **heap_history_size_main_thread** to a value greater than the current value (for example, **102300**).
