---
title: "ohpm-repo import_userinfo"
source: https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-ohpm-repo-import-userinfo
fileName: ide-ohpm-repo-import-userinfo
lang: en
section: "Tools > Development tool > DevEco Studio (Windows/macOS Edition) > Environment Setup > Creating a Project > Managing Modules > ohpm-repo: Private Repository Setup Tool > Related Commands > Data Migration Commands"
updated: "2026-12-03 06:52:02"
---
# ohpm-repo import_userinfo

Imports the user database data.

#### Prerequisites

The [export_userinfo](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-ohpm-repo-export-userinfo) command has been successfully executed.

#### Command Format

```
ohpm-repo import_userinfo <zip_file> [options]
```

#### Description

Imports the user database data to ohpm-repo based on the provided .zip file.

#### Parameters

#### <zip_file>

- Value type: string
- Mandatory parameter

You must append the **<*zip_file*>** parameter to the **import_userinfo** command to specify the .zip file exported by running the [export_userinfo](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-ohpm-repo-export-userinfo) command.

#### Options

#### clean-db

- Default value: false
- Value type: boolean

You can append the **--clean-db** parameter to the **import_userinfo** command to clear the database data before importing data.

#### Example

Run the following command:

```
ohpm-repo import_userinfo <zip_file> --clean-db
```

The following is an output example:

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
