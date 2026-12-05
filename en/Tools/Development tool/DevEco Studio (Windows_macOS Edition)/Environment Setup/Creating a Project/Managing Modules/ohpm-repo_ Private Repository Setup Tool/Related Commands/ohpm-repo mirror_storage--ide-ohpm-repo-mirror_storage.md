---
title: "ohpm-repo mirror_storage"
source: https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-ohpm-repo-mirror_storage
fileName: ide-ohpm-repo-mirror_storage
lang: en
section: "Tools > Development tool > DevEco Studio (Windows/macOS Edition) > Environment Setup > Creating a Project > Managing Modules > ohpm-repo: Private Repository Setup Tool > Related Commands"
updated: "2026-12-03 06:51:58"
---
# ohpm-repo mirror_storage

Synchronizes packages to SFTP storage.

#### Prerequisites

- The start or restart command has been successfully executed, and the ohpm-repo service has been successfully started.
- The type of the data storage module db must be mysql, and the type of the file storage module store must be sftp.

#### Command Format

```
ohpm-repo mirror_storage <source_sftp> <target_sftp> <target> [options]
```

#### Description

This command requires that the type of the file storage plugin module be **sftp**. It synchronizes the packages that meet the **<*target*>** condition from the source SFTP directory to the target SFTP directory.

#### Parameters

#### <source_sftp>

- Value type: string
- Mandatory parameter

You must append the **<*source_sftp*>** parameter to the **mirror_storage** command to specify the name of the source SFTP directory.

#### <target_sftp>

- Value type: string
- Mandatory parameter

You must append the **<*target_sftp*>** parameter to the **mirror_storage** command to specify the name of the target SFTP directory.

#### <target>

- Value type: string
- Mandatory parameter
- Format: [<@scope>/]<pkg>[<@version>] or @all
- Note: <*@scope*> and <*@version*> are optional. Set <*pkg*> to the package name.

You must append the **<*target*>** parameter to the **mirror_storage** command to specify a package or use **@all** to specify all packages.

#### Options

#### failed

- Default value: none
- Value type: none

You can append the **--failed** option to the **mirror_storage** command. In this case, only the packages that are not processed in the download error log and meet the **<*target*>** condition are synchronized. If the synchronization is successful, the corresponding error log is set to **handled**.

#### Example

Run the following command to synchronize the **repo_sftp2_mirror_gxy07056@2.0.0** package:

```
ohpm-repo mirror_storage test_one_sftp test_two_sftp repo_sftp2_mirror_gxy07056@2.0.0
```

Note: Synchronize the **repo_sftp2_mirror_gxy07056@2.0.0** package from the SFTP directory **test_one_sftp** to **test_two_sftp**.

The following is an output example:

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a9/v3/2-TYUnJFSqOThpOiV387NA/en-us_image_0000002792863620.png?HW-CC-KV=V1&HW-CC-Date=20261205T130356Z&HW-CC-Expire=31536000000&HW-CC-Sign=2C48E34589E549333DCB4B1F4C10E5620643696C0E466894701F50EB837E01B3)
