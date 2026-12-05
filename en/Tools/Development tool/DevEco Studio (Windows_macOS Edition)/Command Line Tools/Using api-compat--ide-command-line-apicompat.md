---
title: "Using api-compat"
source: https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-command-line-apicompat
fileName: ide-command-line-apicompat
lang: en
section: "Tools > Development tool > DevEco Studio (Windows/macOS Edition) > Command Line Tools"
updated: "2026-12-03 06:50:19"
---
# Using api-compat

#### Overview

Since version 26.0.1, Command Line Tools has integrated the api-compat tool, which allows you to query and compare whether the APIs used in the current project, module, or file have behavior changes since a specified SDK version. This helps you complete compatibility check and code adaptation.

The **api-compat** command format is as follows:

```
api-compat [options]
```

**options**: (optional) command-line configuration parameters. For details, see "Table 1."

Table 1 api-compat command-line parameters

|  |  |
| --- | --- |
| **Parameter** | **Description** |
| --help / -h | Flag to display the help information for api-compat. |
| --startVersion | (Mandatory) Start version for API change scanning. The format is "HarmonyOS_SDK version_Beta/Release," for example, **HarmonyOS_5.0.0(12)_Release**. You can query the version by choosing **File** > **Settings** > **HarmonyOS SDK**. |
| --endVersion | (Mandatory) End version for API change scanning. The format is "HarmonyOS_SDK version_Beta/Release," for example, **HarmonyOS_6.1.0(23)_Beta1**. You can query the version by choosing **File** > **Settings** > **HarmonyOS SDK**. |
| --projectPath | (Optional) Root directory of a project for project-level scanning. Both absolute and relative paths are supported. |
| --modulePaths | (Optional) Paths of specified modules for module-level scanning. Both absolute and relative paths are supported. You can specify multiple modules at the same time, with their paths separated by commas (,). |
| --arkTsFiles | (Optional) Paths of specified ArkTS files for file-level scanning. Both absolute and relative paths are supported. You can specify multiple files at the same time, with their paths separated by commas (,). |
| --cppFiles | (Optional) Paths of specified C++ files for file-level scanning. Both absolute and relative paths are supported. You can specify multiple files at the same time, with their paths separated by commas (,). |
| --files | (Optional) Paths of specified files (in .ets, .c, or .cpp format). Both absolute and relative paths are supported. You can specify multiple files at the same time, with their paths separated by commas (,). |
| --outputPath | (Optional) Output path for scan results. The default value is the user's temporary directory. |
| --format | (Optional) Output format of scan results, which can be **json** and **csv** (default). |

- The --projectPath, --modulePaths, --arkTsFiles, --cppFiles, and --files parameters cannot be used together. Only one of them can be used at a time.
- If the path entered in the command line contains special characters such as "$", "|", "<", ">", "%", "^", ",", ":", "=", or "*", the command may fail to be parsed, resulting in scan result export failures. You are advised to enclose the path string in quotation marks or delete the special characters from the path.
- For parameter parsing issues caused by OS differences, adjust the command parameters to comply with specifications and ensure successful parsing.

#### Environment Setup

The api-compat tool is located in the **bin** directory of Command Line Tools. Before running the command, [configure the bin directory to the PATH variable](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-commandline-get#section17776863449).

#### Constraints

This tool is available only in the Chinese mainland.

#### Examples

- Display help information.
  ```
  api-compat -h
  ```
- Perform project-level API change scanning. After the scanning is complete, open the directory specified by outputPath to view the results.
  ```
  api-compat --startVersion "HarmonyOS_5.0.0(12)_Release" --endVersion "HarmonyOS_6.1.0(23)_Beta1" --projectPath "D:// Path of the project to be checked" --outputPath " D:// Path for storing the scan results"
  ```
- Perform module-level API change scanning. After the scanning is complete, open the directory specified by outputPath to view the results.
  ```
  api-compat --startVersion "HarmonyOS_5.0.0(12)_Release" --endVersion "HarmonyOS_6.1.0(23)_Beta1" --modulePaths "D:// Path of module 1 to be checked,D://Path of module 2 to be checked" --outputPath " D:// Path for storing the scan results"
  ```
- Perform file-level API change scanning. After the scanning is complete, open the directory specified by outputPath to view the results.
  ```
  api-compat --startVersion "HarmonyOS_6.1.1(24)_Release" --endVersion "HarmonyOS_26.0.0_Beta2" --arkTsFiles "D:// Path of the ArkTS file to be checked" --cppFiles "D:// Path of the C++ file to be checked" --outputPath " D:// Path for storing the scan results"
  ```

- Set the output format to json.
  ```
  api-compat --startVersion "HarmonyOS_5.0.0(12)_Release" --endVersion "HarmonyOS_6.1.0(23)_Beta1" --projectPath "D:// Path of the project to be checked" --format "json"
  ```
