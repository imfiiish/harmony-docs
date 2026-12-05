---
title: "Data Migration"
source: https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-ohpm-repo-data-migration
fileName: ide-ohpm-repo-data-migration
lang: en
section: "Tools > Development tool > DevEco Studio (Windows/macOS Edition) > Environment Setup > Creating a Project > Managing Modules > ohpm-repo: Private Repository Setup Tool > Appendix"
updated: "2026-12-03 06:51:51"
---
# Data Migration

ohpm-repo 2.2.0 and later versions support data migration. In the ohpm-repo configuration file, **db** is used to configure metadata storage, and **store** is used to configure file storage. When being used together, **db** and **store** must comply with the specifications in the following table. To change the storage mode of **db** and **store**, you need to migrate data.

| db: Metadata Storage | **Corresponding store Type: Third-Party File Storage** |
| --- | --- |
| FileDB | File storage |
| MySQL (supported since ohpm-repo 1.1.0) | File storage, SFTP storage (supported since ohpm-repo 1.1.0), and custom storage (supported since ohpm-repo 2.2.0) |

#### Procedure Overview

1. Back up data to prevent any loss.
2. Upgrade ohpm-repo to the target version by referring to Version Upgrade.
3. Export data using migration commands.
4. Modify the storage modes of db and store in the configuration file and restart ohpm-repo in the new storage mode.
5. Import data using migration commands.

#### Backing Up ohpm-repo Data

For details, see [Data Backup](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-ohpm-repo-data-backup).

#### Upgrading ohpm-repo to the Latest Version

For details, see [Version Upgrade](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-ohpm-repo-upgrade).

#### Exporting Data Using Migration Commands

1. Export DB data.
  Run the [export_userinfo](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-ohpm-repo-export-userinfo) command to export data from the following data tables and export the encryption components. The command will automatically package these outputs into an **export_userInfo_*xxx*.zip** file in the command execution directory.
  - user
  - group_member
  - public_key
  - access_token
  - uplink
  - uplink_proxy
  - repo
  - repo_permission
  - validation_config
  - system_security
  ```
  ohpm-repo export_userinfo
  ```
  ```
  PS D:\> ohpm-repo export_userinfo
  [2025-08-09T19:14:16.721] [INFO] default - initialize "file database" successfully.
  ...
  [2025-08-09T19:14:16.734] [INFO] default - export the "system_security" table done.
  [2025-08-09T19:14:16.761] [INFO] default - userinfo exported completed, save the .zip file to : "D:\export_userInfo_1754738056722.zip".
  ```
2. Export the list of released packages.
  Run the
  export_pkginfo
  command to export the list of released packages.
  ```
  ohpm-repo export_pkginfo
  ```
  ```
  PS D:\> ohpm-repo export_pkginfo
  ...
  [2025-08-09T17:56:15.319] [INFO] default - export matched packages success: save to "D:\pkgInfo_1754733375315.json".
  ```
3. Download package files in batches.
  Run the [batch_download](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-ohpm-repo-batch-download) command to download package files in batches from the **store** storage directory configured in ohpm-repo.
  Use the **pkgInfo_*xxxx*.json** file generated in Step 2 as the [batch_download](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-ohpm-repo-batch-download) command parameter to download HAR or TGZ packages in batches and generate the **batch_download_*xxx*.zip** file in the command execution directory.
  If you want to download only some of the packages, delete the packages that you do not want to download from the **pkgInfo_*xxxx*.json** file generated in Step 2.
  ```
  ohpm-repo batch_download <pkgInfo_xxxx.json address>
  ```
  ```
  PS D:\> ohpm-repo batch_download D:\pkgInfo_1754733375315.json
  [2025-08-09T18:33:30.349] [INFO] default - download "@ohos/test@1.0.0" from repository "ohpm" successfully".
  [2025-08-09T18:33:30.367] [INFO] default - download "@ohos/test-two@1.0.0" from repository "ohpm" successfully".
  ...
  [2025-08-09T18:33:30.466] [INFO] default - all "6" package(s) are successfully download.
  [2025-08-09T18:33:30.466] [INFO] default - save the .zip file to : "D:\batch_download_1754735610304.zip".
  [2025-08-09T18:33:30.467] [INFO] default - Clear the cache.
  ```
  The **batch_download_*xxx*.zip** file contains a directory named after the repository. Within this directory, the **pkgInfo.json** file is located, which contains metadata for each package, including its file name, package name, organization, uploader, and tag. It is used during batch upload to accurately assign the real uploader (a specific user in the ohpm-repo database) to each package, and the package's tag information is also uploaded.
4. Export the package permission data.
  Since ohpm-repo 5.4.0, the package permission data can be exported using the
  export_pkgPermission
  command.
  ```
  ohpm-repo export_pkgPermission
  ```
  ```
  PS D:\> ohpm-repo export_pkgPermission
  ...
  [2025-09-16T14:58:24.806] [INFO] default - successfully exported all package permissions: saved to "D:\packagePermission_1758005904806.json".
  ```

#### Restarting ohpm-repo in the New Storage Mode

Open the **config.yaml** configuration file in the root directory of the ohpm-repo package, modify the **db** and **store** configuration options, and specify the required storage mode.

After modifying the **db** and **store** configuration options, you need to configure the new **<*deploy_root*>** directory in the configuration file.

Use the modified configuration file to run the installation command again. (This step is mandatory to initialize the database and other necessary configurations.)

```
ohpm-repo install --config <configuration file path>
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/60/v3/lSE2TGQfTUW0hCQO8IvMNw/en-us_image_0000002793023666.png?HW-CC-KV=V1&HW-CC-Date=20261205T130356Z&HW-CC-Expire=31536000000&HW-CC-Sign=E17C7D0A7DD7C5074E550D8E30F2510962061744FF5E9FDF554A437BE94EA3CA)

Update the environment variables as prompted and restart ohpm-repo.

```
ohpm-repo start
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1a/v3/JRR0EAOBTFySYIQiNOz6MA/en-us_image_0000002821743613.png?HW-CC-KV=V1&HW-CC-Date=20261205T130356Z&HW-CC-Expire=31536000000&HW-CC-Sign=B265F973E92D44D70F131AA10392AD190BCA296473496EF049AD66D3B48F4FEE)

#### Importing Data Using Migration Commands

- For deployment on a new host, transfer the export_userInfo_*xxx*.zip, batch_download_*xxx*.zip, and packagePermission_*xxx*.json files exported from ohpm-repo to the target host.
- Import the DB data first and then upload the data in batches to avoid errors caused by the failure to find the corresponding user and organization during the upload.

1. Stop the ohpm-repo service.
  Stop the ohpm-repo service before starting data migration to prevent data exceptions caused by user access during the migration.
2. Import DB data.
  Run the [import_userinfo](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-ohpm-repo-import-userinfo) command to import data in **export_userInfo_*xxx*.zip** to the database.
  ```
  ohpm-repo import_userinfo <zip_file> --clean-db
  ```
  ```
  PS D:\> ohpm-repo import_userinfo D:\export_userInfo_1754738056722.zip --clean-db
  [2025-08-09T19:19:31.623] [INFO] default - verifying the validity of the meta crypto component.
  [2025-08-09T19:19:31.633] [INFO] default - the meta crypto component is verified successfully.
  [2025-08-09T19:19:31.639] [INFO] default - initialize "file database" successfully.
  [2025-08-09T19:19:31.660] [INFO] default - all database data has been cleaned.
  [2025-08-09T19:19:31.660] [INFO] default - importing data in the 'user.json' file.
  ...
  [2025-08-09T19:19:31.673] [INFO] default - importing data in the 'system_security.json' file.
  [2025-08-09T19:19:31.674] [INFO] default - data import finished.
  ```
  1. --clean-db indicates that all table data will be cleared before data import, including the admin user generated by default when ohpm-repo is started.
  2. If --clean-db is not configured, duplicate data may exist during the import. By default, the system skips other duplicates except the first one in compatible mode. For example, there are two admin users. The original admin user in the database is referred to as A1, and the admin user in the imported data is referred to as A2. By default, A1 is retained. If the ID of A2 exists in other tables to be imported, it will be replaced with the ID of A1 in advance. Note that you need to use the password of A1 to log in.
  After the data is imported, you can start the ohpm-repo service and log in to the management page for verification.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ee/v3/y_7tYZdKTIC_BfV_86J5Kg/en-us_image_0000002793023670.png?HW-CC-KV=V1&HW-CC-Date=20261205T130356Z&HW-CC-Expire=31536000000&HW-CC-Sign=F2B4678965ABAAF99DF84C3332A9DFD6E6D99B1CCE04822E225395FE06BC5E60)
3. Upload packages in batches to the store directory configured for the ohpm-repo.
  Run the [batch_publish](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-ohpm-repo-batch-publish) command to release the packages in **batch_download_*xxx*.zip**, which is generated during batch download, to ohpm-repo in sequence.
  ```
  ohpm-repo batch_publish <zip_file>
  ```
  ```
  PS D:\> ohpm-repo batch_publish D:\batch_download_1754735610304.zip
  ...
  [2025-08-09T19:12:01.497] [INFO] default - all 6 package(s) are successfully published
  [2025-08-09T19:12:01.497] [WARN] default - You are using "filedb" to store data. If you have already started a repository service, please run `ohpm-repo restart` to restart the service.
  ```
  After all packages are successfully published, go to the ohpm-repo website and check whether the number of packages and package details are correct.
  1. You can append **--force** to the **batch_publish** command. If the organization of a package does not exist in ohpm-repo during batch upload, the organization will be automatically created, with any administrator in ohpm-repo selected as its owner.
  2. During batch upload, if the .zip file contains only one repository directory, you can append **--target-repo *<string>** to the **batch_publish** command to upload all packages to the target ohpm-repo repository.
4. Import the package permission data.
  Since ohpm-repo 5.4.0, the package permission data can be imported using the [import_pkgPermission](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-ohpm-repo-import-pkgpermission) command. [Three import modes](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-ohpm-repo-import-pkgpermission#section171061630114611) are available. Select the appropriate one based on the processing rules of each mode.
  ```
  PS D:\> ohpm-repo import_pkgPermission D:\packagePermission_1758008466123.json --mode override
  ...
  [2025-09-17T14:44:38.451] [INFO] default - > start importing package permissions to the "ohpm" repository.
  [2025-09-17T14:44:38.459] [INFO] default - import package permissions completed.
  ```
