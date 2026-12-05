---
title: "Distributed File System Overview"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/distributed-fs-overview
fileName: distributed-fs-overview
lang: en
section: "Guides and API references > Guides > Application Framework > Core File Kit > Distributed File System"
updated: "2026-12-02 11:49:50"
---
# Distributed File System Overview

HarmonyOS distributed file system (hmdfs) provides cross-device file access capabilities in the following scenarios:

- The user uses the editing software on one device to edit the files on another device.
- Music stored on a tablet can be directly viewed and played by an in-car infotainment system.
- The user uses a tablet to view the photos taken by another device.

The hmdfs provides a globally consistent access view across devices dynamically connected to a network via DSoftBus and allows you to implement high-performance read and write operations on files with low latency by using basic file system APIs.

#### Distributed File System Architecture

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/35/v3/YWJhhPHBR3GgGCHTmKuSOA/en-us_image_0000002828669495.png?HW-CC-KV=V1&HW-CC-Date=20261205T130428Z&HW-CC-Expire=31536000000&HW-CC-Sign=28B0A268D5E7B0F8D412660881AEC5C0482D5D468288E03B7AEFA40C5FC6390A)

- distributedfile_daemon: listens for device online status, establishes links over DSoftBus, and applies data transfer policies based on the security level of the device.
- hmdfs: implements a network file system in the kernel and provides cache management, file access, metadata management, and conflict resolution.
  Files in the directory [/data/storage/el2/distributedfiles/](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/app-sandbox-directory#mappings-between-application-sandbox-paths-and-physical-paths) must not be deleted arbitrarily. For details, see [Accessing Files Across Devices](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/file-access-across-devices).
  - Cache management
    - After devices are connected to form a Virtual Device, the hmdfs provides file access capabilities, but does not proactively transmit or copy files. Active copy is required when an application needs to save data to a local directory.
    - The hmdfs ensures close-to-open cache consistency, which allows data to be flushed when a client closes a file. Then, the latest data can be read when the file is opened on any other client. The hmdfs does not ensure real-time consistency of the file content.
    - If data written at the remote end has not been flushed to the local end in a timely manner due to network problems, the file system flushes the data to the local end upon the next network access. However, if the data has been modified on the remote end, the data cannot be flushed to the local end.
  - File access
    - The unified [ohos.file.fs](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-file-fs) APIs are provided for accessing the local and distributed file systems.
    - The files in the local file system are accessed in overlay mode.
    - The files on another device are accessed over a synchronous network.
      symlink is not supported.
  - Metadata management
    - In distributed networking, file creation, deletion, and modification on a device are synced to another device, at a speed subject to the network condition.
    - If a device goes offline, its data is no longer visible to other devices. However, due to the delay in sensing the device offline, some messages may time out after 4s. Therefore, you need to consider the network timeout of the API or the scenario where some files are visible but the device is actually offline.
  - Conflict resolution
    - If a local file has the same name as a remote file, a conflict occurs. The file synced from the remote device to the local device is automatically renamed, while the local file name remains unchanged.
    - If a file name conflict occurs between multiple remote devices, the name of the file with the smallest device access ID is retained and the files on other devices are renamed.
    - If the directory tree already has remote files in networking scenario, a file with a duplicate file name cannot be created successfully.
    - The conflict files are renamed in "_conflict_dev_ID" format. The IDs automatically increment from 1.
    - If a local directory and a remote directory have the same name, it does not yield a conflict. The files of the two directories will be merged. If a file has the same name as a remote directory, the remote directory will be appended with **_remote_directory**.
