---
title: "ohpm-repo export_pkgPermission"
source: https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-ohpm-repo-export-pkgpermission
fileName: ide-ohpm-repo-export-pkgpermission
lang: en
section: "Tools > Development tool > DevEco Studio (Windows/macOS Edition) > Environment Setup > Creating a Project > Managing Modules > ohpm-repo: Private Repository Setup Tool > Related Commands > Data Migration Commands"
updated: "2026-12-03 06:52:02"
---
# ohpm-repo export_pkgPermission

Since ohpm-repo 5.4.0, the package permission data can be exported.

#### Command Format

```
ohpm-repo export_pkgPermission [option]
```

#### Description

Exports the **packagePermission_*xxx*.json** file that records package permissions in the current working directory.

#### Options

#### --repos

- Default value: none

- Value type: string

Append **--repos <*string*>** to the **export_pkgPermission** command to export the package permissions of the specified repositories in ohpm-repo. Multiple repositories are separated by commas (,), for example, **export_pkgPermission --repos one,two**, which exports the package permissions of repositories **one** and **two**. If this parameter is not set, the package permissions of all repositories in ohpm-repo are exported by default.

#### Example

**Export the package permissions of all repositories in ohpm-repo**:

```
ohpm-repo export_pkgPermission
```

The following is an output example:

```
PS D:\> ohpm-repo export_pkgPermission
...
[2025-09-16T14:58:24.806] [INFO] default - successfully exported all package permissions: saved to "D:\packagePermission_1758005904806.json".
```

```
// The packagePermission_1758005904806.json file records the package permissions of all repositories in ohpm-repo.
[
  {
    "repoName": "groupone",
    "packageName": "testone",
    "readPolicy": 1, // Visibility configuration of the package (1: readable by any user, 2: readable by authorized users only)
    "packagePermission": {
      "admin": 4, // Permissions of the user named admin for this package (1: viewer permissions, 2: maintainer permissions, 4: owner permissions)
      "user": 2,
    }
  },
  ...
  {
    "repoName": "ohpm",
    "packageName": "testtwo",
    "readPolicy": 2,
    "packagePermission": {
      "admin": 2,
      "user": 4,
    }
  }
]
```

**Export the package permissions of the ohpm repository from ohpm-repo**:

```
ohpm-repo export_pkgPermission --repos ohpm
```

The following is an output example:

```
PS D:\> ohpm-repo export_pkgPermission --repos ohpm
... 
[2025-09-16T15:41:06.124] [INFO] default - successfully exported all package permissions for the specified repository: saved to "D:\packagePermission_1758008466123.json".
```

```
// The packagePermission_1758008466123.json file records the package permissions of the ohpm repository in ohpm-repo.
[
  {
    "repoName": "ohpm",
    "packageName": "testtwo",
    "readPolicy": 2,
    "packagePermission": {
      "admin": 2,
      "user": 4,
    }
  },
  ...
]
```
