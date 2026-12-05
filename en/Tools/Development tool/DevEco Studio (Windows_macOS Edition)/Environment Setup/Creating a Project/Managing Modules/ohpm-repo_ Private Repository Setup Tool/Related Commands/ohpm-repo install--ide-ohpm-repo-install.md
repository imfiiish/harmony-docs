---
title: "ohpm-repo install"
source: https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-ohpm-repo-install
fileName: ide-ohpm-repo-install
lang: en
section: "Tools > Development tool > DevEco Studio (Windows/macOS Edition) > Environment Setup > Creating a Project > Managing Modules > ohpm-repo: Private Repository Setup Tool > Related Commands"
updated: "2026-12-03 06:51:51"
---
# ohpm-repo install

Installs the ohpm-repo service.

#### Command Format

```
ohpm-repo install [options]
```

#### Description

Before starting the service, make preparations, including checking the validity of the ohpm-repo configuration file and initializing the database.

#### Options

#### config

- Default value: **<binary_root>*/conf/config.yaml**
  **<binary_root>**: root directory where the ohpm-repo tool package is decompressed.
- Value type: string

You can specify the configuration file path by appending the **--config <string>** parameter to the **install** command. The relative path is supported. The current working path of the command line is used as the root directory.

After the **install** command is successfully executed, a runtime configuration file **config.yaml** is generated in **<*deploy_root*>/conf** as the configuration file for subsequent commands. **<*deploy_root*>** indicates the [ohpm-repo deployment directory](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-ohpm-repo-configuration#section77641227123).

#### skip-db

- Default value: false
- Value type: boolean
- Alias: s

Append **-s** or **--skip-db** to the **install** command to specify whether to skip the initialization of data tables in the MySQL database. By default, the **schema.sql** file in the directory where the ohpm-repo package is decompressed is read to initialize tables in the MySQL database.

1. In the ohpm-repo configuration file **config.yaml**, this parameter takes effect only when **db.type** is set to **mysql**.

2. Since ohpm-repo 5.2.0, the parameter **-sd** has been marked as deprecated. Replace **-sd** with **-s** in the configuration. **-sd** will be removed in later versions.

#### diagnosis-and-repair

- Default value: false
- Value type: boolean
- Alias: dr

Append **--dr** or **--diagnosis-and-repair** to the **ohpm-repo install** command to diagnose and repair the package permission table. By default, the package permission table is not diagnosed or repaired if this configuration is not added.

#### Example

Run the following command:

```
ohpm-repo install  --config D:\config.yaml
```

The following is an output example:

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/35/v3/JnpUUdfXSc6_BCps3z022w/en-us_image_0000002793023628.png?HW-CC-KV=V1&HW-CC-Date=20261205T130356Z&HW-CC-Expire=31536000000&HW-CC-Sign=D36ADA82E1470853677488770E00EECBA91430F9A0764294080097742D91A224)

#### Note

After the installation is successful, you must reload environment variables based on the displayed information. The reload method varies with the operating system — Windows or Linux/macOS.

- Windows: Close the current window and open a new window.
- Linux or macOS: Run the **source ~/.bashrc** or *. ~/.bashrc* command on the CLI to reload environment variables.
