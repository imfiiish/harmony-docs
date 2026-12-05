---
title: "ChildProcess"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-childprocess
fileName: capi-childprocess
lang: en
section: "Guides and API references > API references > Application Framework > Ability Kit > C APIs > Modules"
updated: "2026-12-02 11:57:10"
---
# ChildProcess

#### Overview

The module provides APIs to manage child processes. You can call the APIs to create a native child process and establish an IPC channel between the parent and child processes to implement multi-process application development.

The created child process does not support the UI or the calling of context-related APIs. A maximum of 512 child processes can be started through this module and [childProcessManager](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-ability-childprocessmanager) (in non-SELF_FORK mode).

**System capability**: SystemCapability.Ability.AbilityRuntime.Core

**Since**: 12

#### Files

| Name | Description |
| --- | --- |
| [native_child_process.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-child-process-h) | Declares the APIs used to create a native child process and establish an IPC channel between the main process and child process. File to include: <AbilityKit/native_child_process.h> Library: libchild_process.so |
