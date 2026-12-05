---
title: "ohpm update"
source: https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-ohpm-update
fileName: ide-ohpm-update
lang: en
section: "Tools > Development tool > DevEco Studio (Windows/macOS Edition) > Command Line Tools > Using ohpm > Common Commands"
updated: "2026-12-03 06:51:35"
---
# ohpm update

Updates a third-party library.

#### Command Format

```
ohpm update [options] [[<@group>/]<pkg>] ...
alias: up
```

- @group: (optional) namespace of the third-party library.
- pkg: (optional) name of the third-party library.

#### Description

This command is used to update a locally installed third-party library to its latest version based on the [semver](https://semver.org/) specifications and dependency version. If **pkg** is not specified, the dependencies of the current project will be fully updated and the missing third-party libraries will be installed together.

#### Options

#### install_all

- Default value: true
- Value type: boolean
- Alias: all

You can append **--all** or **--install_all** to the **ohpm update** command. This ensures that after the specified dependencies of the current module are successfully updated, the dependencies of all modules in the current project are installed.

In ohpm 26.0.0.630 and later versions, if installation is not required, append **--no-install_all** to the command.

#### prefix

- Default value: ""
- Value type: string

You can append the **--prefix <string>** parameter to the **ohpm update** command to specify the root directory of the package. The root directory must contain the **oh-package.json5** file.

#### fetch_timeout

- Default value: 60000
- Value type: number
- Alias: ft

You can append the **--ft <number>** or **--fetch_timeout <number>** parameter to the **ohpm update** command to set the operation timeout. If the parameter is not set, the default timeout of 60000 ms is used.

#### max_concurrent

- Default value: 50
- Value type: number
- Alias: mc

You can append the **--mc <number>** or **--max_concurrent <number>** parameter to the **ohpm update** command to set the maximum number of concurrent requests (that is, the maximum number of network requests at any time during the ohpm operation). If the parameter is not set, the maximum number of concurrent requests is 50 by default.

#### retry_times

- Default value: 1
- Value type: number
- Alias: rt

You can append the **--rt <number>** or **--retry_times <number>** parameter to the **ohpm update** command to set the maximum number of retries before an operation fails. If the parameter is not set, the maximum number of retries is **1** by default.

#### retry_interval

- Default value: 1000
- Value type: number
- Alias: ri

You can append the **--ri <number>** or **--retry_interval <number>** parameter to the **ohpm update** command to set the retry interval. If the parameter is not set, the default retry interval is 1000 ms.

#### strict_ssl

- Default value: true
- Value type: boolean

If no parameter is appended to the **ohpm update** command, or **--strict_ssl** or **--strict_ssl true** is appended, HTTPS certificate verification is enabled.

In ohpm 26.0.0.630 and later versions, to disable verification, append **--no-strict_ssl** (recommended) or **--strict_ssl false** to the command.

#### registry

- Default value: ""
- Value type: URL

You can append the **--registry <registry>** parameter to the **ohpm update** command to specify a repository address. If the parameter is not set, the repository address is obtained from the configuration by default.

#### all-modules

- Default value: false
- Value type: boolean

You can append the **--all-modules** parameter to the **ohpm update** command to update the dependencies of all modules.

#### tag-filter

- Default value: none
- Value type: regex

You can append the **--tag-filter <regex>** parameter to the **ohpm update** command to update only the dependencies whose tags match the specified regular expression. Use the **--tag-filter** parameter to update the dependencies of all modules by default.

#### experimental-concurrently-safe

- Default value: true
- Value type: boolean

You can append **--experimental-concurrently-safe** to the **ohpm update** command to update dependencies concurrently and securely. This is an experimental parameter. To disable concurrent dependency installation, append **--no-experimental-concurrently-safe** to the command.

#### log_level

- Default value: none
- Value type: string

In ohpm 6.0.2.636 and later versions, you can append the **--log_level <string>** parameter to the **ohpm update** command to specify the log level (**info**, **debug**, **warn**, or **error**) for execution of the current command. If this parameter is not set, the **log_level** setting in the .ohpmrc file is applied.

#### debug

- Default value: false
- Value type: boolean

In ohpm 6.0.2.636 and later versions, you can append the **--debug** parameter to the command to set the log level to **debug** for execution of the current command. This configuration takes effect only on the current command line and does not alter the log level configured in the .ohpmrc file. If this parameter is not set, the **log_level** setting in the .ohpmrc file is applied.

#### lockfile_stable_order

- Default value: false
- Value type: boolean

In ohpm 6.0.2.636 and later versions, you can append the **--lockfile_stable_order** parameter to the **ohpm update** command. This ensures that if the **oh-package.json5** file is not changed, the fields in the generated **oh-package-lock.json5** file remain unchanged.

#### odm_r2_project_root

- Default value: false
- Value type: boolean

In ohpm 6.0.2.636 and later versions, you can append the **--odm_r2_project_root** parameter to the **ohpm update** command. This ensures that if the **overrideDependencyMap** configuration exists and the target configuration file contains dependencies configured with relative paths, ohpm will resolve and locate these relative paths based on the project root path. For details, see [odm_r2_project_root](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-ohpmrc#section136621053184912).

#### resolve_conflict_strict

- Default value: false
- Value type: boolean

In ohpm 6.0.2.636 and later versions, you can append **--resolve_conflict_strict** to the **ohpm update** command to enable the strict mode for handling dependency version conflicts. For details, see [resolve_conflict_strict](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-ohpmrc#section1942983310492).

#### resolve_conflict

- Default value: true
- Value type: boolean

In ohpm 6.0.2.636 and later versions, you can append **--resolve_conflict** to the **ohpm update** command to have ohpm automatically resolve dependency version conflicts. For details, see [resolve_conflict](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-ohpmrc#section368717475562).

In ohpm 26.0.0.630 and later versions, if automatic conflict resolution is not required, append **--no-resolve_conflict** to the command.

#### cache

- Default value: none
- Value type: string

In ohpm 6.0.2.636 and later versions, you can append the **--cache <string>** parameter to the **ohpm update** command to specify the cache path.

#### Example

If the current third-party library is an app and its dependency is dep1 ( dep2,...), the released versions of dep1 are as follows:

```
{
  "dist-tags": { "latest": "1.2.2", "release": "1.2.0" },
  "versions": [
    "1.2.2",
    "1.2.1",
    "1.2.0",
    "1.1.2",
    "1.1.1",
    "1.0.0",
    "0.4.1",
    "0.4.0",
    "0.2.0"
  ]
}
```

#### ^ Dependency

Using the ^ symbol will update **y** and **z** in version x.y.z to their latest versions. Assume that the version number of **dep1** in the **oh-package.json5** file of the app is as follows:

```
"dependencies": {
  "dep1": "^1.1.1"
}
```

As the latest version is **1.2.2**, running the **ohpm update** command will update the version to **dep1@1.2.2**.

#### ~ Dependency

Using the ~ symbol will update **z** in version x.y.z to its latest version. Assume that the version number of **dep1** in the **oh-package.json5** file of the app is as follows:

```
"dependencies": {
  "dep1": "~1.1.1"
}
```

Although the latest version is **1.2.2**, running the **ohpm update** command will update the version to **dep1@1.1.2** due to the use of the ~ symbol (~1.1.1 constrains the version to 1.1.1 ≤ version < 1.2.0, and 1.1.2 is the latest version that satisfies this constraint).

#### Tag Dependencies

If a tag is used, dependencies will be updated to the version corresponding to the tag. Assume that the version number of **dep1** in the **oh-package.json5** file of the app is as follows:

```
"dependencies": {
  "dep1": "tag:release"
}
```

If the release tag is updated to point to version 1.2.2, running **ohpm update --tag-filter ^r** will update dep1 from 1.2.0 to 1.2.2. As dep1 is imported through the release tag, and the release tag matches the ^r regex pattern specified by **--tag-filter**, ohpm will obtain dep1 at 1.2.2.

#### ^ Dependency with a Version Earlier than 1.0.0

- Assume that the version number of **dep1** of the app is earlier than 1.0.0 and contains the ^ symbol as follows:
  ```
  "dependencies": {
    "dep1": "^0.2.0"
  }
  ```
  Running the **ohpm update** command will install dep1@0.2.0 because no other version meets ^0.2.0 requirements.
- If the version number of **dep1** is **^0.4.0**:
  ```
  "dependencies": {
    "dep1": "^0.4.0"
  }
  ```
  Running the **ohpm update** command will install dep1@0.4.1 because it is the highest version after sorting and meets ^0.4.0 requirements (0.4.0 ≤ version < 0.5.0).
