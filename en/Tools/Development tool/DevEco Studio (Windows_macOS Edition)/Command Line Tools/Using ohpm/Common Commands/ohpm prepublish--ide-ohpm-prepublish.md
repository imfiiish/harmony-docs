---
title: "ohpm prepublish"
source: https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-ohpm-prepublish
fileName: ide-ohpm-prepublish
lang: en
section: "Tools > Development tool > DevEco Studio (Windows/macOS Edition) > Command Line Tools > Using ohpm > Common Commands"
updated: "2026-12-03 06:51:34"
---
# ohpm prepublish

Pre-publishes a third-party library.

#### Command Format

```
ohpm prepublish [options] <har_or_tgz_file>
```

- har_or_tgz_file: path of the compressed package. The package can be a .har package or a .tgz package packed by the hsp module. This parameter is mandatory.
- ohpm support the prepublish command since v1.8.0.

#### Description

- The prepublish command is subject to all the rules that are applied to the publish command, ensuring a thorough check of the content to be published.
- Only the content of the third-party libraries to be published is checked. publish_registry, publish_id, and key_path are not checked.
- For details about the format, structure, and verification rules of the package, see ohpm publish.

#### Options

#### log_level

- Default value: none
- Value type: string

In ohpm 6.0.2.636 and later versions, you can append the **--log_level <string>** parameter to the **ohpm prepublish** command to specify the log level (**info**, **debug**, **warn**, or **error**) for execution of the current command. If this parameter is not set, the **log_level** setting in the .ohpmrc file is applied.

#### debug

- Default value: false
- Value type: boolean

In ohpm 6.0.2.636 and later versions, you can append the **--debug** parameter to the command to set the log level to **debug** for execution of the current command. This configuration takes effect only on the current command line and does not alter the log level configured in the .ohpmrc file. If this parameter is not set, the **log_level** setting in the .ohpmrc file is applied.

#### Example

Run the following command to pre-publish a third-party library in the working directory:

```
ohpm prepublish publish_test.har
```

Below is an output example:

```
C:\Program Files\Huawei\DevEco Studio\tools\ohpm\bin> ohpm prepublish D:\publish_test.har
prepublish publish_test 1.0.0 succeed.
```
