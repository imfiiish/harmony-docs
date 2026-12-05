---
title: "C/C++ Memory Error Detection"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/debug-asan
fileName: debug-asan
lang: en
section: "Guides and API references > Guides > NDK Development > Debugging and Profiling"
updated: "2026-12-02 11:46:53"
---
# C/C++ Memory Error Detection

To achieve better performance of C/C++, the compiler and OS (Windows, Linux, and macOS) runtime framework do not perform security detection on memory operations. This is where AddressSanitizer (ASan) comes into the picture. ASan is integrated in DevEco Studio to detect C/C++ out-of-bounds addresses, and display error stack details and problematic code lines through FaultLog.

For details about how to use ASan, see [C/C++ memory error detection](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-asan).
