---
title: "CloudDisk"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-clouddisk
fileName: capi-clouddisk
lang: en
section: "Guides and API references > API references > Application Framework > Core File Kit > C APIs > Modules"
updated: "2026-12-02 11:57:19"
---
# CloudDisk

#### Overview

This module provides APIs and error codes for cloud disk management. When an application registers a sync path as the root node, all subdirectories within this path are included in the sync scope, and this parent directory is referred to as the "sync root path".

Under this sync root path, you can listen for file changes, obtain the file change history, and set or query the file sync state.

**Since**: 21

#### Files

| Name | Description |
| --- | --- |
| [cloud_disk_error_code.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-cloud-disk-error-code-h) | Provides error code definitions for the cloud disk management module, used to identify exceptions during cloud disk management API calls and help developers locate and handle issues such as permission verification failure, invalid parameters, path conflicts, and IPC connection failure. |
| [oh_cloud_disk_manager.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-cloud-disk-manager-h) | Defines the interfaces of the cloud disk management module, providing capabilities for registering, activating, listening to, and querying cloud disk sync root paths. It supports listening for file changes, setting and querying file sync status, and provides capabilities for creating, hydrating, dehydrating placeholder files, and registering callbacks. It is suitable for scenarios where cloud disk file sync, change listening, and on-demand download need to be implemented within an application. |
