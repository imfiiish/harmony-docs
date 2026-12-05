---
title: "ohpm-repo import_pkgPermission"
source: https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-ohpm-repo-import-pkgpermission
fileName: ide-ohpm-repo-import-pkgpermission
lang: en
section: "Tools > Development tool > DevEco Studio (Windows/macOS Edition) > Environment Setup > Creating a Project > Managing Modules > ohpm-repo: Private Repository Setup Tool > Related Commands > Data Migration Commands"
updated: "2026-12-03 06:52:02"
---
# ohpm-repo import_pkgPermission

Since ohpm-repo 5.4.0, package permission data can be imported.

#### Prerequisites

The [export_userinfo](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-ohpm-repo-export-userinfo), [import_userinfo](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-ohpm-repo-import-userinfo), [batch_download](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-ohpm-repo-batch-download), [batch_publish](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-ohpm-repo-batch-publish), and [export_pkgPermission](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-ohpm-repo-export-pkgpermission) commands have been successfully executed. Ensure that the package files, users, and organizations specified for each package exist.

#### Command Format

```
ohpm-repo import_pkgPermission <pkg_permission_list> [options]
```

#### Description

Imports package permission data to ohpm-repo using the provided .json file containing the package permission data.

#### Parameters

#### <pkg_permission_list>

- Value type: string
- Mandatory parameter

Append **<pkg_permission_list>** to the **import_pkgPermission** command to specify the .json file exported by running the [export_pkgPermission](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-ohpm-repo-export-pkgpermission) command.

#### Options

#### --mode

- Value type: string
- Mandatory parameter

Specifies the import mode of package permissions. It is configured after the **import_pkgPermission** command using the format **--mode <mode>**. The mode can be **merge-origin**, **merge-target**, or **override**.

**merge-origin**: Preserves the visibility configuration of the source data and merges the package permissions from the source data and the ohpm-repo (favoring the ohpm-repo permissions in case of conflict), taking the union of the permissions.

| Source Visibility | ohpm-repo Visibility | Final Visibility | Final Package Permissions |
| --- | --- | --- | --- |
| Readable by authorized users only | Readable by authorized users only | Readable by authorized users only | Union of owner, maintainer, and viewer permissions for both the source data and ohpm-repo |
| Readable by any user |  |  |  |
| Readable by any user | Readable by authorized users only | Readable by any user | Union of owner and maintainer permissions for both the source data and ohpm-repo |
| Readable by any user |  |  |  |

**merge-target**: Preserves the visibility configuration of ohpm-repo and merges the package permissions from source data and ohpm-repo (with ohpm-repo permissions taking precedence), taking the union of permissions.

| Source Visibility | ohpm-repo Visibility | Final Visibility | Final Package Permissions |
| --- | --- | --- | --- |
| Readable by authorized users only | Readable by authorized users only | Readable by authorized users only | Union of owner, maintainer, and viewer permissions for both the source data and ohpm-repo |
| Readable by any user |  |  |  |
| Readable by authorized users only | Readable by any user | Readable by any user | Union of owner and maintainer permissions for both the source data and ohpm-repo |
| Readable by any user |  |  |  |

**override**: Deletes all package permission data of the corresponding package in ohpm-repo, and replaces with the source data.

| Source Visibility | ohpm-repo Visibility | Final Visibility | Final Package Permissions |
| --- | --- | --- | --- |
| Readable by authorized users only | Readable by authorized users only | Readable by authorized users only | Owner, maintainer, and viewer permissions for the source data |
| Readable by any user |  |  |  |
| Readable by any user | Readable by authorized users only | Readable by any user | Owner and maintainer permissions for the source data |
| Readable by any user |  |  |  |

--target-repo

- Default value: none
- Value type: string

If the .json file exported using the [export_pkgPermission](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-ohpm-repo-export-pkgpermission) command contains only the package permission data of one repository, you can configure **--target-repo <string>** after the **import_pkgPermission** command to specify the name of the repository to be imported.

#### Example

Importing package permissions in **merge-origin** mode

```
ohpm-repo import_pkgPermission <pkg_permission_list> --mode merge-origin
```

The following is an output example:

```
PS D:\> ohpm-repo import_pkgPermission D:\packagePermission_1758008466123.json --mode merge-origin
...
[2025-09-17T14:44:38.451] [INFO] default - > start importing package permissions to the "ohpm" repository.
[2025-09-17T14:44:38.459] [INFO] default - import package permissions completed.
```
