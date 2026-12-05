---
title: "ohpm uninstall"
source: https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-ohpm-uninstall
fileName: ide-ohpm-uninstall
lang: en
section: "Tools > Development tool > DevEco Studio (Windows/macOS Edition) > Command Line Tools > Using ohpm > Common Commands"
updated: "2026-12-03 06:51:34"
---
# ohpm uninstall

Uninstalls a third-party library.

#### Command Format

```
ohpm uninstall [options] [<@group>/]<pkg> ...
alias: un
```

- @group: (optional) namespace of the third-party library.
- pkg: (mandatory) name of the third-party library.

#### Description

This command is used to uninstall a specified third-party library and remove information about the third-party library specified in **dependencies** and **devDependencies** from the **oh-package.json5** file. If no third-party library is specified, no action is performed.

If you do not need to remove the information specified in **dependencies** or **devDependencies** from the **oh-package.json5** file, append **--no-save** to the command.

#### Options

#### install_all

- Default value: true
- Value type: boolean
- Alias: all

You can either omit parameters or append **--all** or **--install_all** to the **ohpm uninstall** command. This ensures that after the specified dependencies of the current module are successfully uninstalled, the dependencies of all modules in the current project are installed.

In ohpm 26.0.0.630 and later versions, if uninstallation is not required, append **--no-install_all** to the command.

#### no-save

- Default value: true
- Value type: boolean

You can append **--no-save** to the **ohpm uninstall** command to prevent information of uninstalled third-party libraries from being removed from the **oh-package.json5** file. If no parameter is appended, information of uninstalled third-party libraries will be removed from the **oh-package.json5** file.

#### prefix

- Default value: ""
- Value type: string

You can append the **--prefix <string>** parameter to the **ohpm uninstall** command to specify the root directory of the package. The root directory must contain the **oh-package.json5** file.

#### registry

- Default value: ""
- Value type: URL

You can append the **--registry <registry>** parameter to the **ohpm uninstall** command to specify a repository address. If the **oh-package.json5** file contains a third-party package that has not been installed, this package will be automatically obtained from the repository specified by **registry** and installed following the execution of the uninstall command. If no repository address is specified, the repository address is obtained from the configuration by default.

#### fetch_timeout

- Default value: 60000
- Value type: number
- Alias: ft

You can append the **--ft <number>** or **--fetch_timeout <number>** parameter to the **ohpm uninstall** command to set the operation timeout. If the parameter is not set, the default timeout of 60000 ms is used.

#### strict_ssl

- Default value: true
- Value type: boolean

If no parameter is appended to the **ohpm uninstall** command, or **--strict_ssl** or **--strict_ssl true** is appended, HTTPS certificate verification is enabled.

In ohpm 26.0.0.630 and later versions, to disable verification, append **--no-strict_ssl** (recommended) or **--strict_ssl false** to the command.

#### experimental-concurrently-safe

- Default value: true
- Value type: boolean

You can append **--experimental-concurrently-safe** to the **ohpm uninstall** command to install dependencies concurrently and securely.

In ohpm 26.0.0.630 and later versions, to disable concurrent dependency installation, append **--no-experimental-concurrently-safe** to the command.

#### log_level

- Default value: none
- Value type: string

In ohpm 6.0.2.636 and later versions, you can append the **--log_level <string>** parameter to the **ohpm uninstall** command to specify the log level (**info**, **debug**, **warn**, or **error**) for execution of the current command. If this parameter is not set, the **log_level** setting in the .ohpmrc file is applied.

#### debug

- Default value: false
- Value type: boolean

In ohpm 6.0.2.636 and later versions, you can append the **--debug** parameter to the command to set the log level to **debug** for execution of the current command. This configuration takes effect only on the current command line and does not alter the log level configured in the .ohpmrc file. If this parameter is not set, the **log_level** setting in the .ohpmrc file is applied.

#### lockfile_stable_order

- Default value: false
- Value type: boolean

In ohpm 6.0.2.636 and later versions, you can append the **--lockfile_stable_order** parameter to the **ohpm uninstall** command. This ensures that if the **oh-package.json5** file is not changed, the fields in the generated **oh-package-lock.json5** file remain unchanged.

#### odm_r2_project_root

- Default value: false
- Value type: boolean

In ohpm 6.0.2.636 and later versions, you can append the **--odm_r2_project_root** parameter to the **ohpm uninstall** command. This ensures that if the **overrideDependencyMap** configuration exists and the target configuration file contains dependencies configured with relative paths, ohpm will resolve and locate these relative paths based on the project root path. For details, see [odm_r2_project_root](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-ohpmrc#section136621053184912).

#### resolve_conflict_strict

- Default value: false
- Value type: boolean

In ohpm 6.0.2.636 and later versions, you can append **--resolve_conflict_strict** to the **ohpm uninstall** command to enable the strict mode for handling dependency version conflicts. For details, see [resolve_conflict_strict](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-ohpmrc#section1942983310492).

#### resolve_conflict

- Default value: true
- Value type: boolean

In ohpm 6.0.2.636 and later versions, you can append **--resolve_conflict** to the **ohpm uninstall** command to have ohpm automatically resolve dependency version conflicts. For details, see [resolve_conflict](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-ohpmrc#section368717475562).

In ohpm 26.0.0.630 and later versions, if automatic conflict resolution is not required, append **--no-resolve_conflict** to the command.

#### cache

- Default value: none
- Value type: string

In ohpm 6.0.2.636 and later versions, you can append the **--cache <string>** parameter to the **ohpm uninstall** command to specify the cache path.

#### Example

Uninstall the package of a direct dependency from the current project.

Run the following command:

```
ohpm uninstall lottie
```

- ohpm 1.0.0 to ohpm 1.3.0
  - If the JSON file is the package of a direct dependency, the lottie folder in the oh_modules directory of the current project is deleted, the indirect dependencies of the JSON file may also be deleted (if the indirect dependency package is not referenced by other third-party packages).
  - The corresponding line (for example, "lottie": "2.0.7") is deleted from dependencies in the oh-package.json5 file.
- ohpm 1.4.x and later
  - Running the ohpm uninstall command will not delete the lottie folder in the project-level oh_modules directory, but it deletes the lottie folder in the module-level oh_modules directory.
  - The corresponding line (for example, "lottie": "2.0.7") is deleted from dependencies in the oh-package.json5 file.
