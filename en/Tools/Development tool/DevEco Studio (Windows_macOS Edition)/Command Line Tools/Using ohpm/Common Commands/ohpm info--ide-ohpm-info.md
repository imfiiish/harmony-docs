---
title: "ohpm info"
source: https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-ohpm-info
fileName: ide-ohpm-info
lang: en
section: "Tools > Development tool > DevEco Studio (Windows/macOS Edition) > Command Line Tools > Using ohpm > Common Commands"
updated: "2026-12-03 06:51:26"
---
# ohpm info

Queries details of a third-party library.

#### Command Format

```
ohpm info [options] [<@group>/]<pkg>[@<version> | @tag:<tag>] [field]
```

- @group: (optional) namespace of the third-party library.
- pkg: (mandatory) name of the third-party library.
- version: (optional) version number of the third-party library.
- tag: (optional) tag of the third-party library, marking a specific version number.

#### Description

This command is used to display details of a specified package and output the result in standard mode by calling a cloud query API.

#### Options

#### registry

- Default value: ""
- Value type: URL

You can append the **--registry <registry>** parameter to the **ohpm info** command to specify a repository address. If the repository address is not specified, the repository address is obtained from the configuration by default.

#### fetch_timeout

- Default value: 60000
- Value type: number
- Alias: ft

You can append the **--ft <number>** or **--fetch_timeout <number>** parameter to the **ohpm info** command to set the operation timeout. If the parameter is not set, the default timeout of 60000 ms is used.

#### strict_ssl

- Default value: true
- Value type: boolean

If no parameter is appended to the **ohpm info** command, or **--strict_ssl** or **--strict_ssl true** is appended, HTTPS certificate verification is enabled.

In ohpm 26.0.0.630 and later versions, to disable verification, append **--no-strict_ssl** (recommended) or **--strict_ssl false** to the command.

#### pageNum

- Default value: 1
- Value type: number

This parameter takes effect when **field** is set to **versions**. You can configure the **--pageNum <number>** parameter after **field**. The value ranges from 1 to 10000. It indicates the target page number when versions are displayed as a paginated list, and can be used together with **pageSize**.

#### pageSize

- Default value: 100
- Value type: number

This parameter takes effect when **field** is set to **versions**. You can configure the **--pageSize <number>** parameter after **field**. The value ranges from 1 to 500. It indicates the number of versions displayed per page when versions are presented as a paginated list, and can be used together with **pageNum**.

#### debug

- Default value: false
- Value type: boolean

In ohpm 6.0.2.636 and later versions, you can append the **--debug** parameter to the command to set the log level to **debug** for execution of the current command. This configuration takes effect only on the current command line and does not alter the log level configured in the .ohpmrc file. If this parameter is not set, the **log_level** setting in the .ohpmrc file is applied.

#### log_level

- Default value: none
- Value type: string

In ohpm 6.0.2.636 and later versions, you can append the **--log_level <string>** parameter to the **ohpm info** command to specify the log level (**info**, **debug**, **warn**, or **error**) for execution of the current command. If this parameter is not set, the **log_level** setting in the .ohpmrc file is applied.

**registry**, **fetch_timeout**, and **strict_ssl** configurations take effect only during the execution of the **ohpm info** command. They will not modify project-level or user-level configuration files.

#### Field

Since ohpm 6.21.0, you can use **field** to view metadata attributes of third-party libraries. The attributes are as follows:

- keywords: queries the keywords of the third-party library.
- dependencies: queries the sub-dependency configuration of the third-party library.
- tags: queries the tag list of the third-party library.
- versions: queries the version list of the third-party library. Query results are sorted by release time in ascending order and presented in paginated lists. You can set the page number and number of items per page via pageNum and pageSize in Options. The command is configured as versions --pageNum *<number>* --pageSize *<number>*.
- license: queries the license of the third-party library.
- author: queries the author information of the third-party library, including the name, email, and url fields.
- repository: queries the source code address of the third-party library.
- dist: queries the integrity string of the third-party library and the download address of its .har or .tgz package.
- latest: queries the latest released version of the third-party library.

- tags: displays all tags of the third-party library. It does not support filtering by appending a specific version or tag with @ after the dependency name. For example, running ohpm info @ohos/lottie tags yields the same result as running ohpm info @ohos/lottie@latest tags or ohpm info @ohos/lottie@1.0.0 tags.
- versions: displays all versions of the third-party library in a paginated list. It does not support filtering by appending a specific version or tag with @ after the dependency name.

#### Examples

#### Example 1

Command:

```
ohpm info @ohos/lottie --registry https://ohpm.openharmony.cn/ohpm
```

Output:

```
➜ ohpm info @ohos/lottie --registry https://ohpm.openharmony.cn/ohpm

@ohos/lottie@2.0.10-rc.1 | MIT | deps: none | versions: 15
Lottie is an animation library for OpenHarmony. It can use Bodymovin to parse Adobe After Effects animations exported in JSON format and render them locally on mobile devices.

keywords: OpenHarmony, HarmonyOS, Lottie

dist
.tarball: https://repo.harmonyos.com/ohpm/@ohos/lottie/-/lottie-2.0.10-rc.1.har
.integrity: sha512-fjdc1qJeEax+4/wA1eHdjvtLBOFxRGeU4J2F9Q1b+yRYjmZnzL6GCA241Ku5iyzG5j2RUZi6tyBa0rpyQnjhPg==

dist-tags:
latest: 2.0.10-rc.1

published 15 hours ago by ohos_tpc
```

#### Example 2

Command:

```
ohpm info @ohos/imageknife --registry https://ohpm.openharmony.cn/ohpm/ keywords
```

Output:

```
OpenHarmony, ImageKnife, glide, HarmonyOS
```

#### Example 3

Command:

```
ohpm info @ohos/lottie --registry https://ohpm.openharmony.cn/ohpm versions --pageNum 1 --pageSize 500
```

Output:

```
current page num: 1, total pages: 88
2.0.0        2.0.1        2.0.10       2.0.10-rc.0  2.0.10-rc.1  2.0.10-rc.2  2.0.10-rc.3  2.0.10-rc.4  2.0.11       
2.0.11-rc.0  2.0.11-rc.1  2.0.11-rc.2  2.0.11-rc.3  2.0.11-rc.4  2.0.11-rc.5  2.0.11-rc.6  2.0.11-rc.7  ......
```
