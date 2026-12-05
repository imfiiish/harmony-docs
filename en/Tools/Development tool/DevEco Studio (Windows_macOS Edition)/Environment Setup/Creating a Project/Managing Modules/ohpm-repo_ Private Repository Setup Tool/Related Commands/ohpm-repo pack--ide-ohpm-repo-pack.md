---
title: "ohpm-repo pack"
source: https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-ohpm-repo-pack
fileName: ide-ohpm-repo-pack
lang: en
section: "Tools > Development tool > DevEco Studio (Windows/macOS Edition) > Environment Setup > Creating a Project > Managing Modules > ohpm-repo: Private Repository Setup Tool > Related Commands"
updated: "2026-12-03 06:51:56"
---
# ohpm-repo pack

Packages the files in the ohpm-repo deployment directory.

#### Prerequisites

The [start](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-ohpm-repo-start) or [restart](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-ohpm-repo-restart) command has been successfully executed, and the ohpm-repo service has been successfully started.

#### Command Format

```
ohpm-repo pack <deploy_root>
```

#### Description

Packages the **conf**, **db**, and **meta** directories in the ohpm-repo deployment directory [deploy_root](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-ohpm-repo-configuration#section77641227123).

Notes:

- If MySQL is used for the data storage module db, running this command will package the conf and meta directory contents.
- If FileDB is used for the data storage module db, running this command will package the conf, db, and meta directory contents. During command execution, the ohpm-repo service is set to the read-only mode. After the packaging is complete, the ohpm-repo service is reset to the read-write mode.
- You can run the ohpm-repo restore command to automatically decompress the package to the <*deploy_root*> directory.

#### Parameters

#### <deploy_root>

- Value type: string
- Mandatory parameter

You must append the **<deploy_root>** parameter to the **pack** command to specify the [ohpm-repo deployment directory](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-ohpm-repo-configuration#section77641227123) to be packaged.

#### Example

Run the following command:

```
ohpm-repo pack D:\ohpm-repo
```

The following is an output example:

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/62/v3/_okZPS9qTRqm8Gz4Ww2LvA/en-us_image_0000002792863492.png?HW-CC-KV=V1&HW-CC-Date=20261205T130356Z&HW-CC-Expire=31536000000&HW-CC-Sign=1DB1150CC71B45C224528325BC67FC6782013D7746A6DDDE83CABAE494456933)
