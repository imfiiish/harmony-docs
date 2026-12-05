---
title: "ohpm root"
source: https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-ohpm-root
fileName: ide-ohpm-root
lang: en
section: "Tools > Development tool > DevEco Studio (Windows/macOS Edition) > Command Line Tools > Using ohpm > Common Commands"
updated: "2026-12-03 06:51:35"
---
# ohpm root

Prints valid path information of the **oh_modules** directory in the standard output.

#### Command Format

```
ohpm root
```

#### Description

Executed in any subdirectory of the module, this command is used to print the valid **oh_modules** directory path information of the package in the working path of the command.

#### Options

#### prefix

- Default value: ""
- Value type: string

You can append the **--prefix <string>** parameter to the **ohpm root** command to specify the root directory of the package. The root directory must contain the **oh-package.json5** file. The valid **oh_modules** directory path information in the root directory will be printed.

#### log_level

- Default value: none
- Value type: string

In ohpm 6.0.2.636 and later versions, you can append the **--log_level <string>** parameter to the **ohpm root** command to specify the log level (**info**, **debug**, **warn**, or **error**) for execution of the current command. If this parameter is not set, the **log_level** setting in the .ohpmrc file is applied.

#### debug

- Default value: false
- Value type: boolean

In ohpm 6.0.2.636 and later versions, you can append the **--debug** parameter to the command to set the log level to **debug** for execution of the current command. This configuration takes effect only on the current command line and does not alter the log level configured in the .ohpmrc file. If this parameter is not set, the **log_level** setting in the .ohpmrc file is applied.

#### Example

Below is the directory structure.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/aa/v3/T8M6txkpSyWKNYvXvZLqmQ/en-us_image_0000002793022500.png?HW-CC-KV=V1&HW-CC-Date=20261205T130408Z&HW-CC-Expire=31536000000&HW-CC-Sign=AB0CC2070FA754C58D1549C99E15ED3BFD0E050697C4BAEA922CCA7299405821)

Run the following command in the **src** directory of the entry module:

```
ohpm root
```

Below is an output example:

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3c/v3/RXxRs9qtRne2ySw7dGyI4Q/en-us_image_0000002792862528.png?HW-CC-KV=V1&HW-CC-Date=20261205T130408Z&HW-CC-Expire=31536000000&HW-CC-Sign=B81CA55DE46B99F788D6AA88284C522E55785191C2793CD0DD78267BE443B9CE)
