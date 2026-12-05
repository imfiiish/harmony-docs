---
title: "ohpm unpublish"
source: https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-ohpm-unpublish
fileName: ide-ohpm-unpublish
lang: en
section: "Tools > Development tool > DevEco Studio (Windows/macOS Edition) > Command Line Tools > Using ohpm > Common Commands"
updated: "2026-12-03 06:51:35"
---
# ohpm unpublish

Unpublishes a third-party library.

#### Command Format

```
ohpm unpublish [options] [<@group>]<pkg>[@<version>]
```

- @group: (optional) namespace of the third-party library.
- pkg: (mandatory) name of the third-party library.
- version: (optional) version number of the third-party library.

#### Description

- This command is used to unpublish an approved third-party library from the central repository for OpenHarmony third-party libraries.
- If no version is specified, all versions of the specified third-party library are unpublished by default, on the prerequisites that the -f parameter is added. After all versions are removed, a third-party library with the same name cannot be published within 24 hours.
- If a specific version has been removed, this version number cannot be used again. A new version number is required for subsequent publishment.
- If the third-party library is depended on by other third-party libraries, do not delete it, but label it with deprecated. If the third-party library is not depended on, just delete it.

#### Options

#### force

- Default value: false
- Value type: boolean
- Alias: f

By default, force unpublishing is disabled. You can append **--force** or **-f** to enable this feature.

#### publish_registry

- Default value: ""
- Value type: URL

You can append the **--publish_registry <r>** parameter to the **ohpm unpublish** command to specify a repository address for unpublishing. If this parameter is not set, the repository address is obtained from the configuration by default.

#### publish_id

- Default value: ""
- Value type: string

You can append the **--publish_id <id>** parameter to the **ohpm unpublish** command to specify the publish ID.

#### key_path

- Default value: ""
- Value type: string

You can append the **--key_path <p>** parameter to the **ohpm unpublish** command to specify the SSH private key path.

#### fetch_timeout

- Default value: 60000
- Value type: number
- Alias: ft

You can append the **--ft** or **--fetch_timeout <number>** parameter to the **ohpm unpublish** command to set the operation timeout. If the parameter is not set, the default timeout of 60000 ms is used.

#### strict_ssl

- Default value: true
- Value type: boolean

If no parameter is appended to the **ohpm unpublish** command, or **--strict_ssl** or **--strict_ssl true** is appended, HTTPS certificate verification is enabled.

In ohpm 26.0.0.630 and later versions, to disable verification, append **--no-strict_ssl** (recommended) or **--strict_ssl false** to the command.

#### log_level

- Default value: none
- Value type: string

In ohpm 6.0.2.636 and later versions, you can append the **--log_level <string>** parameter to the **ohpm unpublish** command to specify the log level (**info**, **debug**, **warn**, or **error**) for execution of the current command. If this parameter is not set, the **log_level** setting in the .ohpmrc file is applied.

#### debug

- Default value: false
- Value type: boolean

In ohpm 6.0.2.636 and later versions, you can append the **--debug** parameter to the command to set the log level to **debug** for execution of the current command. This configuration takes effect only on the current command line and does not alter the log level configured in the .ohpmrc file. If this parameter is not set, the **log_level** setting in the .ohpmrc file is applied.

#### Example

Run the following command to unpublish a third-party library:

```
ohpm unpublish demo@1.0.0 -f
```

Below is an output example:

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3a/v3/VH-l05IzSNmizWmsaw4gWg/en-us_image_0000002793023772.png?HW-CC-KV=V1&HW-CC-Date=20261205T130408Z&HW-CC-Expire=31536000000&HW-CC-Sign=A52D922C010611CE4C8FFF84A650033742A54195B6F29A69532736F57E77FFFE)
