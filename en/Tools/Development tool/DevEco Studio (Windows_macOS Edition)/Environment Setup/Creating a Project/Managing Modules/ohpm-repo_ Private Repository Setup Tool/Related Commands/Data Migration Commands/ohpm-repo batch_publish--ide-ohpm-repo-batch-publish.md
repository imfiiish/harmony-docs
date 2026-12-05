---
title: "ohpm-repo batch_publish"
source: https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-ohpm-repo-batch-publish
fileName: ide-ohpm-repo-batch-publish
lang: en
section: "Tools > Development tool > DevEco Studio (Windows/macOS Edition) > Environment Setup > Creating a Project > Managing Modules > ohpm-repo: Private Repository Setup Tool > Related Commands > Data Migration Commands"
updated: "2026-12-03 06:52:02"
---
# ohpm-repo batch_publish

Uploads package files in batches.

#### Prerequisites

The [batch_download command](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-ohpm-repo-batch-download), [export_userinfo command](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-ohpm-repo-export-userinfo), and [import_userinfo command](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-ohpm-repo-import-userinfo) have been successfully executed. Ensure that the package file, user, and organization specified for each package exist.

#### Command Format

```
ohpm-repo batch_publish <zip_file>
```

#### Description

Uploads the packages to the corresponding repository in ohpm-repo in batches based on the provided .zip file.

#### Parameters

#### <zip_file>

- Value type: string
- Mandatory parameter

The **<zip_file>** parameter must be configured after the **batch_publish** command to specify the .zip file exported by running the [batch_download command](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-ohpm-repo-batch-download).

#### Options

#### --force

- Default value: false
- Value type: boolean

Append **--force** to the **batch_publish** command to designate an administrator as the organization owner. This automatically creates an organization if the organization of a package does not exist in ohpm-repo during batch upload.

#### --target-repo

- Default value: none
- Value type: string

Since version 5.3.0, ohpm-repo supports configuration of multiple repositories. If the .zip file exported using the [batch_download](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-ohpm-repo-batch-download) command contains only one repository directory, you can append **--target-repo <*string*>** to the **batch_publish** command to specify the name of the repository to which packages are uploaded. If no repository name is configured, packages will be uploaded by default to the repository matching the directory name in the .zip file exported using the [batch_download](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-ohpm-repo-batch-download) command. Otherwise, an error is reported.

#### Options

#### Example

Run the following command:

```
ohpm-repo batch_publish <zip_file> --force
```

Below is an output example:

```
PS D:\> ohpm-repo batch_publish D:\batch_download_1754735610304.zip --force
...
[2025-08-09T19:12:01.497] [INFO] default - all 6 package(s) are successfully published
[2025-08-09T19:12:01.497] [WARN] default - You are using "filedb" to store data. If you have already started a repository service, please run `ohpm-repo restart` to restart the service.
```

If the data storage type of the ohpm-repo instance is **filedb**, run the **ohpm-repo restart** command to restart the ohpm-repo service so that data in the cache of the ohpm-repo instance can be refreshed. This operation will affect users who are using the ohpm-repo service. Notify them in advance.
