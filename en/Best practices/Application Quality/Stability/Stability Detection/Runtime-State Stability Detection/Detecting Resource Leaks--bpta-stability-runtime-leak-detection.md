---
title: "Detecting Resource Leaks"
source: https://developer.huawei.com/consumer/en/doc/doccenter-app-quality/bpta-stability-runtime-leak-detection
fileName: bpta-stability-runtime-leak-detection
lang: en
section: "Best practices > Application Quality > Stability  > Stability Detection > Runtime-State Stability Detection"
updated: "2026-11-23 13:53:34"
---
# Detecting Resource Leaks

#### Overview

For details about the basic concepts of resource leaks, see [Resource Leak Detection](https://developer.huawei.com/consumer/en/doc/doccenter-app-quality/bpta-stability-leak-detection). This document describes the differences between runtime detection and development detection.

#### How to Implement

The runtime detection principle of resource leaks is similar to the development detection principle. The difference is that the runtime detection provides fewer maintenance and debugging logs because obtaining some maintenance and debugging logs is resource-consuming and may cause stuttering in user experience. Therefore, the maintenance and debugging logs provided online are lightweight.

#### Constraints

1. In the VM memory leak scenario, currently, apps can only obtain the snapshot file generated after out of memory (OOM) occurs through subscription. The file is large. If you want to upload the file to your own server, you need to compress it first. In addition, the number of upload times is limited.
2. In the native memory leak scenario, currently, only the smaps information of the process and the size distribution information of the jemalloc memory blocks can be obtained through online subscription. Through this maintenance and debugging information, you can roughly determine which sizes of memory blocks are leaked, but there is no detailed stack maintenance and debugging information.
3. In the kernel memory leak scenario, online subscription is not supported currently.
4. In the file descriptor (FD) leak scenario, only the number of leaked handles and the clustering result can be obtained online. You can roughly determine the type of the leaked handle, such as socket, pipe, or file handle in a sandbox directory. No detailed stack maintenance and debugging information is available.
5. In the thread leak scenario, currently, the maintenance and debugging information displays the instantaneous running stacks of all threads in the process at the maintenance and debugging time, instead of the stack where the thread is created using pthread_create.

As maintenance and debugging become more lightweight, more maintenance and debugging logs will be available.

#### Scenario

After a resource leak occurs, you can subscribe to the **RESOURCE_OVERLIMIT** event through **HiAppEvent** to obtain the maintenance and debugging logs related to the leak. For details, see [Resource Leak Event Overview](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/hiappevent-watcher-resourceleak-events).
