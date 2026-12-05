---
title: "ohpm publish"
source: https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-ohpm-publish
fileName: ide-ohpm-publish
lang: en
section: "Tools > Development tool > DevEco Studio (Windows/macOS Edition) > Command Line Tools > Using ohpm > Common Commands"
updated: "2026-12-03 06:51:33"
---
# ohpm publish

Publishes a third-party library.

#### Command Format

```
ohpm publish [options] <har_or_tgz_file>
```

- har_or_tgz_file: path of the compressed package. The package can be a .har package or a .tgz package packed by the hsp module. This parameter is mandatory.
- ohpm versions earlier than 1.3.0 only support the .har package. ohpm 1.3.0 and later versions support the .tgz package.
- ohpm supports the publishing and downloading of .har and .tgz packages with a maximum size of 300 MB since version 5.0.1.

#### Description

- This command is used to publish a third-party library to the central repository for OpenHarmony third-party libraries. Before publication, you need to generate public and private keys, upload the public key to the server, and configure the publish ID of the public repository and private key path in the .ohpmrc file.
- By default, ohpm publish publishes third-party libraries to the OpenHarmony Third-Party Library Repository. However, you can still configure publish_registry to specify the target repository. For details about publish_registry values, see its description in section ohpmrc.
- If the combination of the third-party library name and version already exists in the specified repository, the publishment fails.
- Once the third-party library with a specified name and version is published and approved, the name and version number will be occupied and cannot be used again, even if it has been removed by ohpm unpublish.

- To ensure that the .har or .tgz package can be built and run properly, the oh-package.json5 file in the package must contain all direct dependencies of the package. If any dependency is imported through the project-level oh-package.json5 file, it has to be written into the corresponding oh-package.json5 file in the package.
- The HAR built in debug mode contains source code for local debugging. Pay attention to code security. For details, see Building a HAR.
- Before publishing a package, make sure that the configurations in its oh-package.json5 file meet requirements. For details, see oh-package.json5.

#### Package Publishing Verification Rules

#### Third-Party Library Verification Rules

1. The package of the third-party library published via ohpm publish must be suffixed with .har or .tgz.
2. All third-party libraries must be stored in the package directory, which must contain the oh-package.json5 file, README.md file, LICENSE file, and CHANGELOG.md file. The oh-package.json5 file must contain mandatory fields. For details, see the field description of the oh-package.json5 file.
  The **README.md**, **LICENSE**, and **CHANGELOG.md** files must be contained when the HAR is published to the OpenHarmony Third-Party Library Repository and cannot be empty. For details, see [Preparing Essential Files for Publishing a Third-Party Library](https://ohpm.openharmony.cn/#/en/help/publishrequirefile).
3. To obtain the .har package of a third-party library, compress the package directory into a .tgz file and change the file name extension to .har.

#### Rules for Open/Closed-Source Projects

1. Open-source
  ArkTS code is not compiled. Instead, only C++ code is compiled and OpenHarmony resources are processed. Some original configuration files of the module are packaged. The value of **artifactType** in the **oh-package.json5** file is **original**.
2. Closed-source
  ArkTS code is compiled as .js, .d.ets, and .d.ts declaration files. C++ code is compiled and OpenHarmony resources are processed. Some original configuration files of the module are packaged. The value of **artifactType** in the **oh-package.json5** file is **obfuscation**. In this case, the check focuses on whether the declaration files defined in **types** in the **oh-package.json5** file are suffixed with .d.ts or .d.ets and whether these files exist in the corresponding directories. If not, an error is reported, and the publishing process is aborted.

#### Options

#### publish_id

- Default value: ""
- Value type: string

You can append the **--publish_id <id>** parameter to the **ohpm publish** command to specify the publish ID.

#### key_path

- Default value: ""
- Value type: string

You can append the **--key_path <p>** parameter to the **ohpm publish** command to specify the SSH private key path.

#### tag

- Default value: none
- Value type: string
- Alias: t

You can append the **-t <tag_name>** or **--tag <tag_name>** parameter to the **ohpm publish** command to label the third-party library to be published.

#### publish_registry

- Default value: ""
- Value type: URL

You can append the **--publish_registry <r>** parameter to the **ohpm publish** command to specify a repository address for publishment. If this parameter is not set, the repository address is obtained from the configuration by default.

#### source_type

- Default value: none
- Value type: string

In ohpm 6.1.1.816 and later versions, you can append the **--source_type <string>** parameter to the **ohpm publish** command to specify whether the third-party library to be published is open-source or closed-source. If the value is **closed**, ohpm skips license file validation and publishes the library as closed-source. If the value is **open**, ohpm validates the presence of a license file and publishes the library as open-source.

#### fetch_timeout

- Default value: 60000
- Value type: number
- Alias: ft

You can append the **--ft <number>** or **--fetch_timeout <number>** parameter to the **ohpm publish** command to set the operation timeout. If the parameter is not set, the default timeout of 60000 ms is used.

#### strict_ssl

- Default value: true
- Value type: boolean

If no parameter is appended to the **ohpm publish** command, or **--strict_ssl** or **--strict_ssl true** is appended, HTTPS certificate verification is enabled.

In ohpm 26.0.0.630 and later versions, to disable verification, append **--no-strict_ssl** (recommended) or **--strict_ssl false** to the command.

#### log_level

- Default value: none
- Value type: string

In ohpm 6.0.2.636 and later versions, you can append the **--log_level <string>** parameter to the **ohpm publish** command to specify the log level (**info**, **debug**, **warn**, or **error**) for execution of the current command. If this parameter is not set, the **log_level** setting in the .ohpmrc file is applied.

#### debug

- Default value: false
- Value type: boolean

In ohpm 6.0.2.636 and later versions, you can append the **--debug** parameter to the command to set the log level to **debug** for execution of the current command. This configuration takes effect only on the current command line and does not alter the log level configured in the .ohpmrc file. If this parameter is not set, the **log_level** setting in the .ohpmrc file is applied.

#### use_stream_threshold_size

- Default value: none
- Value type: number

In ohpm 6.0.2.636 and later versions, you can append the **--use_stream_threshold_size <number>** parameter to the **ohpm publish** command to specify the streaming upload threshold. The value range is [0, 300], in MB. When a third-party library is published, if the file size exceeds this threshold, streaming upload will be used. If the repository does not support a streaming upload API, the upload method will switch to Base64 encoding.

#### compability_log_level

- Default value: none
- Value type: string

In ohpm 6.0.2.636 and later versions, you can append the **--compability_log_level <string>** parameter to the **ohpm publish** command. This enables ohpm to verify that all fields required for compatibility checks (**'compatibleSdkVersion'**, **'compatibleSdkType'**, **'obfuscated'**, and **'nativeComponents'**) are configured in the **oh-package.json5** file. If this parameter is not configured, ohpm will log messages or throw errors according to the log level (**info**, **debug**, **warn**, or **error**) specified by **compability_log_level**. For details, see [compability_log_level](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-ohpmrc#section96369529419).

#### disallow_nested_package

- Default value: false
- Value type: boolean

In ohpm 6.0.2.636 and later versions, you can append the **--disallow_nested_package** parameter to the **ohpm publish** command. This enables ohpm to scan the package for dependencies in .har or .tgz format that are referenced via relative paths in the form of **./**. If such dependencies exist, the command fails and an error message is displayed. For details, see [disallow_nested_package](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-ohpmrc#section1237023983514).

#### ensure_dependency_include

- Default value: false
- Value type: boolean

In ohpm 6.0.2.636 and later versions, you can append the **--ensure_dependency_include** parameter to the **ohpm publish** command to enable dependency scanning. For details, see [ensure_dependency_include](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-ohpmrc#section1291814578276).

#### cache

- Default value: none
- Value type: string

In ohpm 6.0.2.636 and later versions, you can append the **--cache <string>** parameter to the **ohpm publish** command to specify the cache path.

#### readme

- Default value: none
- Value type: string

In ohpm 26.0.1.220 and later versions, you can append the **--readme <p>** parameter to the **ohpm publish** command to specify the path to the **README.md** file used for package publishing. If the package already contains a **README.md** file, the file at the path specified by this parameter takes precedence.

#### Example

Run the following command to publish a third-party library in the working directory:

```
ohpm publish publish_test.har
```

Below is an output example:

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/92/v3/miRTSGaLTZeywpdrXNtRAA/en-us_image_0000002821742461.png?HW-CC-KV=V1&HW-CC-Date=20261205T130408Z&HW-CC-Expire=31536000000&HW-CC-Sign=F6235FD989B417F1A4903010DC1FC693E6C9BF0EB76BCE1125B2D8781932B263)
