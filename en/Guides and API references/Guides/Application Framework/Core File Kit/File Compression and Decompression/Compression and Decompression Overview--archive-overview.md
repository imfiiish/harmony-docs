---
title: "Compression and Decompression Overview"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/archive-overview
fileName: archive-overview
lang: en
section: "Guides and API references > Guides > Application Framework > Core File Kit > File Compression and Decompression"
updated: "2026-12-02 11:49:50"
---
# Compression and Decompression Overview

Starting from API version 26.0.0, the compression and decompression module is supported, providing apps with data compression and decompression capabilities. It can be used in scenarios such as file packaging and distribution to reduce storage usage and accelerate network transmission. Based on different data sources and processing methods, the module provides the following three compression and decompression approaches:

- **[Archive File Compression and Decompression](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/archive-file-compression-guidelines)**: Packages multiple files or directories into a single archive file, or extracts files from an archive to a specified directory. It is suitable for file-level packaging and distribution scenarios, with support for directory structure preservation and progress callbacks. If you need to archive and package files or extract files from an archive, this approach is recommended.
- **[Streaming Compression and Decompression](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/archive-stream-compression-guidelines)**: Performs segmented compression or decompression on continuous data streams (such as logs, network data streams, and real-time transmission data). It is suitable for scenarios involving large data volumes or data that is generated and processed simultaneously, with support for batch data input and controllable memory usage. If data is generated in a streaming manner (such as real-time log collection or network transmission), or if the data volume is too large to be loaded into memory at once, this approach is recommended.
- **[Buffer Compression and Decompression](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/archive-buffer-compression-guidelines)**: Performs one-time compression or decompression on an entire block of data in memory. It is suitable for scenarios with small and complete data sets, featuring a simple API and fast operation. If the data is already in a memory buffer and the data volume is small, this approach is recommended for easier development.

#### Working Principles

As shown in the figure, the file compression and decompression module adopts a three-layer architecture:

- **API layer**: Provides three types of compression and decompression APIs.
- **Framework layer**: Implements data flow and resource management capabilities.
- **Compression algorithm layer**: Implements data encoding and decoding based on compression algorithms such as zlib, and handles the actual data compression and decompression logic.

The layered architecture provides good extensibility, allowing you to choose the appropriate compression and decompression approach based on your requirements.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f5/v3/itFc_FXoRvebovy_m-nxZQ/en-us_image_0000002828669497.png?HW-CC-KV=V1&HW-CC-Date=20261205T130428Z&HW-CC-Expire=31536000000&HW-CC-Sign=6460C6AF8A216428A4B6EE2F6833130696C805667D8FFDEB23318C23DB6A4325)

#### Relationship with Related Modules

Basic Services Kit also provides the ArkTS-based [@ohos.zlib (Zip)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-zlib) for file and data compression and decompression. The main differences between the two are as follows:

| Module | Archive | zlib |
| --- | --- | --- |
| **Nature** | Self-developed compression framework for high-performance scenarios | ArkTS wrapper of the zlib C library with a few high-level file APIs |
| **Applicable Scenario** | Native API development with performance requirements, where progress callback and cancellation APIs such as [OH_Archive_Reader_SetProgressHandlerWithData](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-archive-h#oh_archive_reader_setprogresshandlerwithdata) are needed; large data stream scenarios | ArkTS-only development requiring the full set of zlib low-level capabilities |
