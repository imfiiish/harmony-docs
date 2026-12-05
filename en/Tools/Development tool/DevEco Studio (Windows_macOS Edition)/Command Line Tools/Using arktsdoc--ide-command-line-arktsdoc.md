---
title: "Using arktsdoc"
source: https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-command-line-arktsdoc
fileName: ide-command-line-arktsdoc
lang: en
section: "Tools > Development tool > DevEco Studio (Windows/macOS Edition) > Command Line Tools"
updated: "2026-12-03 06:50:19"
---
# Using arktsdoc

#### Overview

Since version 26.0.0, Command Line Tools integrates the **arktsdoc** tool, which generates reference documentation (ArkTSDoc) from variables, methods, interfaces, classes, and other elements that need to be exposed in code files via the **arktsdoc** command line.

The **arktsdoc** command format is as follows:

```
arktsdoc [options] [dir]
```

**options**: (optional) command-line configuration parameters. For details, see [Table 1](#table25697717185).

**dir**: (optional) directory, which can be an absolute path or a relative path.

- If the path entered in the command line contains special characters such as "$", "|", "<", ">", "%", "^", ",", ":", "=", or "*", the command may fail to be parsed, resulting in reference document export failures. You are advised to enclose the path string in quotation marks or delete the special characters from the path.
- For parameter parsing issues caused by OS differences, adjust the command parameters to comply with specifications and ensure successful parsing.

| Parameter | Description |
| --- | --- |
| --help/-h | Flag to display the help information for arktsdoc. |
| --version/-v | Flag to display the version of arktsdoc. |
| --workspace/-w | (Optional) Root directory of a project. Both absolute and relative paths are supported. Only one project can be specified at a time. The default value is the directory where the current command is executed. |
| --input/-i | (Optional) Path of a project, module, file, or directory, which is used to set the scope for ArkTSDoc generation. Both absolute and relative paths (relative to the project path) are supported. Multiple paths can be specified, separated by semicolons (;). The entire path string must be enclosed in quotation marks. |
| --exclude/-e | (Optional) Path of the file or directory that does not need to be exported during ArkTSDoc generation. Both absolute and relative paths are supported. Multiple paths can be specified, separated by semicolons (;). The entire path string must be enclosed in quotation marks. Ant-style path matching patterns are supported, where **?** matches a single character, matches a single-level directory or file, and matches zero or more directory levels. |
| --destination/-d | (Optional) Output directory for the generated ArkTSDoc. Both relative and absolute paths are supported. By default, an **output** directory is created under the current command execution directory to store the generated ArkTSDoc. |

#### Environment Setup

The arktsdoc tool is located in the **bin** directory of Command Line Tools. Before running the command, [configure the bin directory to the PATH variable](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-commandline-get#section17776863449).

#### Examples

- Display help information.
  ```
  arktsdoc -h
  Usage:  arktsdoc [options] [dir] 
  Options: 
        -h, --help                         Display help for command 
        -e, --exclude [excludePaths]       Indicates the excludePaths of project. Optional.
        -i, --input <input>                Indicates the input file/directory.
        -w, --workspace <path>             Indicates the project path of current path.
        -d, --destination <path>           Indicates the path of the generation result.
        -v, --version                      Display the version number and quit.
  ```
- Display the version of arktsdoc.
  ```
  arktsdoc -v
  ```
- Run with default options and dir.
  Export the ArkTSDoc file of the entire project in the current command execution directory to the
  output
  directory in the current directory. If the current directory is not the root directory of the project, the export fails and an error message is displayed.
  ```
  arktsdoc
  ```
- Specify the root directory of the project.
  Export the ArkTSDoc file of the specified project to the
  output
  directory of the project. If the specified directory is not the root directory of the project or the directory does not exist, the export fails and an error message is displayed.
  ```
  arktsdoc -w D:\MyApplication
  ```
- Specify the target file.
  Export the ArkTSDoc file under the
  entry
  directory to the
  output
  directory of the project. If the
  entry
  directory does not exist, the export fails and an error message is displayed.
  ```
  arktsdoc -w D:\MyApplication -i entry
  ```

- Exclude directories during export.
  Export the ArkTSDoc file under the
  entry
  directory (excluding the
  entry/test
  directory) to the
  output
  directory of the project. If the directory to be excluded does not exist, the exclusion command is ignored and normal export proceeds.
  ```
  arktsdoc -w D:\MyApplication -i entry -e entry/test
  ```
- Specify the output directory.
  Export the generated ArkTSDoc file to the
  D:\doc
  directory. If the specified path does not exist, the export fails and an error message is displayed.
  ```
  arktsdoc -w D:\MyApplication -i entry -e entry/test -d D:\doc
  ```
