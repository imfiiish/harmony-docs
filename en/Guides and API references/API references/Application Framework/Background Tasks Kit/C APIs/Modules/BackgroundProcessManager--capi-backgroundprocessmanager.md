---
title: "BackgroundProcessManager"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-backgroundprocessmanager
fileName: capi-backgroundprocessmanager
lang: en
section: "Guides and API references > API references > Application Framework > Background Tasks Kit > C APIs > Modules"
updated: "2026-12-02 11:56:21"
---
# BackgroundProcessManager

#### Overview

The **BackgroundProcessManager** module provides C APIs for managing the scheduling policy of background child processes.

**Since**: 17

#### Files

| Name | Description |
| --- | --- |
| [background_process_manager.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-background-process-manager-h) | The **background_process_manager.h** file declares the APIs for background child process management. You can use these APIs to suppress and unsuppress child processes to prevent child processes from occupying too many system resources and causing system stuttering. The APIs take effect only for the child processes created through **OH_Ability_StartNativeChildProcess**. |
