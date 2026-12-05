---
title: "File System"
source: https://developer.huawei.com/consumer/en/doc/doccenter-atomic-service/develop-file-system
fileName: develop-file-system
lang: en
section: "Development and testing > Atomic service development > Guides > Developing an Atomic Service with ASCF > Development Guide > Basic Capabilities"
updated: "2026-11-19 02:50:15"
---
# File System

The file system provides isolated storage space partitioned by atomic service and user, and also provides a set of APIs for you to manage files. You can call [has.getFileSystemManager](https://developer.huawei.com/consumer/en/doc/atomic-references/apis-file-introduction#hasgetfilesystemmanager) to obtain the globally unique file system manager. All file system management operations are invoked through [FileSystemManager](https://developer.huawei.com/consumer/en/doc/atomic-references/apis-file-filesystem-manager).

**Sandbox size**

- HarmonyOS SDK version 6.1.0(23) or later: The sandbox size is 1 GB.
- HarmonyOS SDK version earlier than 6.1.0(23): The sandbox size is 200 MB.

**Cleanup mechanism**

- Temporary files are available only in the current lifecycle. They will be deleted when the atomic service is closed and will be unavailable upon the next cold start.
- Local storage is cleared when the HAP is uninstalled.

**Impact of full sandbox usage**

Currently, the sandbox space of an atomic service is limited. When the sandbox capacity is exhausted, APIs related to file writing will fail to be called because files cannot be written.
