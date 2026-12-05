---
title: "rawfile"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-rawfile
fileName: capi-rawfile
lang: en
section: "Guides and API references > API references > Application Framework > Localization Kit > C API > Modules"
updated: "2026-12-02 11:56:21"
---
# rawfile

#### Overview

Through the rawfile module, developers can access the rawfile directory or resource files in the directory on the native layer, including traversing, opening, reading, seeking, and closing.

Traverse a directory: Open the rawfile directory, obtain the file list in the directory, traverse file names, and support multi-level directory traversal.

Read a file: Open a rawfile, read the file content, seek the file read/write position, obtain the file size and current offset, obtain the file descriptor, and support large files over 2 GB.

**Since**: 8

#### Files

| Name | Description |
| --- | --- |
| [raw_file_manager.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-raw-file-manager-h) | Creates and releases a NativeResourceManager object, and opens rawfile files and directories. |
| [raw_dir.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-raw-dir-h) | Provides functions for rawfile directory operations, including traversing a directory, obtaining the number of files, obtaining file names, and closing a directory. |
| [raw_file.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-raw-file-h) | Provides capabilities for operating rawfile files, including reading a file, obtaining the file length, obtaining the offset, adjusting the offset, obtaining the file descriptor, and closing the file descriptor. |
