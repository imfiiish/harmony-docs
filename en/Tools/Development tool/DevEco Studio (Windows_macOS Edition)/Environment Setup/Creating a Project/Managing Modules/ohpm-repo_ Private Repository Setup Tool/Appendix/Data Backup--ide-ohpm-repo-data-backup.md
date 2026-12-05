---
title: "Data Backup"
source: https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-ohpm-repo-data-backup
fileName: ide-ohpm-repo-data-backup
lang: en
section: "Tools > Development tool > DevEco Studio (Windows/macOS Edition) > Environment Setup > Creating a Project > Managing Modules > ohpm-repo: Private Repository Setup Tool > Appendix"
updated: "2026-12-03 06:51:55"
---
# Data Backup

Before data migration or version upgrade, you must back up data to prevent loss of important data and rollback failure. The following data needs to be backed up: data in the ohpm-repo deployment root directory **<*deploy_root*>**, metadata in **db**, and third-party package data in **store**.

#### Backup of the deploy_root Directory

**<*deploy_root*>**: root directory for deploying ohpm-repo. The default value is as follows:

- Windows: ~/AppData/Roaming/Huawei/ohpm-repo
- Others: ~/ohpm-repo

In versions earlier than 1.1.0, **<*deploy_root*>** cannot be configured for ohpm-repo. The default values are used. If **<*deploy_root*>** is configured for your ohpm-repo, find the corresponding directory and use a common compression tool to compress and back up the directory.

If the storage paths of **db**, **storage**, **logs**, and **uplink** in the configuration file are configurable and are not in the root directory **<*deploy_root*>** where ohpm-repo is deployed, locate the corresponding directory for data backup.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/fa/v3/VtaClDnxT_6H17RtgrnZuQ/en-us_image_0000002792863604.png?HW-CC-KV=V1&HW-CC-Date=20261205T130356Z&HW-CC-Expire=31536000000&HW-CC-Sign=C92B5F4571DF3D911820A9B62EA2EB72059371CC82B229EF7AEED7CA0D2CFE63)

#### Backup of <Package Storage Directory> and MySQL Database

If you use local storage (**db** indicates the FileDB local storage and **store** indicates the FS local storage in the configuration file), skip this step because **db** and **store** have been backed up during **<*deploy_root*>** backup.

- If type under db is configured as mysql, back up the database structure and data based on the configured database name.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ae/v3/x95uBMMQSO-DXNwU_p34LQ/en-us_image_0000002793023566.png?HW-CC-KV=V1&HW-CC-Date=20261205T130356Z&HW-CC-Expire=31536000000&HW-CC-Sign=B61EAA402E354570B55136A3F9B00FDD54A4BAB94A60A8CD802F0DCC12408558)

- If the store configuration option uses the SFTP storage or customized storage plugin, perform backup based on the configured storage directory. (The following figure uses SFTP storage as an example.)
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a/v3/R5KN5ZzgRhO4SXW8EBx1VQ/en-us_image_0000002821823509.png?HW-CC-KV=V1&HW-CC-Date=20261205T130356Z&HW-CC-Expire=31536000000&HW-CC-Sign=2828AEB3E03D8C8BB9748247A8CD058B08103D5D5AAEE2674AFA2A6651095287)
