---
title: "ohpm-repo remove_instance"
source: https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-ohpm-repo-remove_instance
fileName: ide-ohpm-repo-remove_instance
lang: en
section: "Tools > Development tool > DevEco Studio (Windows/macOS Edition) > Environment Setup > Creating a Project > Managing Modules > ohpm-repo: Private Repository Setup Tool > Related Commands"
updated: "2026-12-03 06:51:58"
---
# ohpm-repo remove_instance

Removes the local host instance.

#### Prerequisites

- The start or restart command has been successfully executed, and the ohpm-repo service has been successfully started.
- The type of the data storage module db must be mysql, and the type of the file storage module store must be sftp or custom.

#### Command Format

```
ohpm-repo remove_instance
```

#### Description

Stops the current ohpm-repo service and removes the instance information of the local host from MySQL and SFTP. This command requires that the data storage module **db** must use MySQL and the file storage module **store** must use SFTP or a custom implementation.

#### Example

Run the following command:

```
ohpm-repo remove_instance
```

The following is an output example:

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/70/v3/yYN69m1-SmiUVnAD771C2w/en-us_image_0000002793023542.png?HW-CC-KV=V1&HW-CC-Date=20261205T130356Z&HW-CC-Expire=31536000000&HW-CC-Sign=22EE19AA1A4C594E6FDC05695A10FE27D28B172EC1B0409A15FDF29F57E89942)
