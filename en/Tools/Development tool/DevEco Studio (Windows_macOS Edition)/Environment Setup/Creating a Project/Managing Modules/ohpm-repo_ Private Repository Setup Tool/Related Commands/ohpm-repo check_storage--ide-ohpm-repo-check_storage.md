---
title: "ohpm-repo check_storage"
source: https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-ohpm-repo-check_storage
fileName: ide-ohpm-repo-check_storage
lang: en
section: "Tools > Development tool > DevEco Studio (Windows/macOS Edition) > Environment Setup > Creating a Project > Managing Modules > ohpm-repo: Private Repository Setup Tool > Related Commands"
updated: "2026-12-03 06:51:58"
---
# ohpm-repo check_storage

Checks the integrity of the packages stored in SFTP.

#### Prerequisites

- The start or restart command has been successfully executed, and the ohpm-repo service has been successfully started.
- The type of the data storage module db must be mysql, and the type of the file storage module store must be sftp.

#### Command Format

```
ohpm-repo check_storage <target> [options]
```

#### Description

Checks whether the packages stored in SFTP exist and are complete based on the metadata.

#### Parameters

#### <target>

- Value type: string
- Mandatory parameter
- Format: [<@scope>/]<pkg>[<@version>] or @all
- Note: <*@scope*> and <*@version*> are optional. <*pkg*> indicates the package name.

You must append the **<*target*>** parameter to the **check_storage** command to specify the package to be checked or use **@all** to check all packages.

#### Options

#### failed

- Default value: none
- Type: none

You can append the **--failed** option to the **check_storage** command to check only the packages that are not processed in the download error log and meet the *<target>* condition.

#### Example

Run the following command to check the integrity of the **@ohos/basic-ftp** package:

```
ohpm-repo check_storage @ohos/basic-ftp
```

Check the integrity of the **@ohos/basic-ftp** package in all SFTP storage directories.

The following is an output example:

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/cc/v3/SSlp1kYtQ6Cxv4d4M0qJHw/en-us_image_0000002793023612.png?HW-CC-KV=V1&HW-CC-Date=20261205T130356Z&HW-CC-Expire=31536000000&HW-CC-Sign=FD232295DD675BC8C91AD38F2520EFAA99234BD97F9AD54470E29F8D5FC3DAEC)
