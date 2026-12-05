---
title: "ohpm install"
source: https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-ohpm-install
fileName: ide-ohpm-install
lang: en
section: "Tools > Development tool > DevEco Studio (Windows/macOS Edition) > Command Line Tools > Using ohpm > Common Commands"
updated: "2026-12-03 06:51:28"
---
# ohpm install

Installs a third-party library.

#### Command Format

```
ohpm install [options] [[<@group>/]<pkg>[@<version> | @tag:<tag>]] ...
ohpm install [options] <folder> 
ohpm install [options] <har file>
alias: i
```

- @group: (optional) namespace of the third-party library.
- pkg: (optional) name of the third-party library. If the name of the third-party library is not specified, full installation is performed based on the dependencies defined in oh-package.json5 in the current directory.
- version: (optional) version number of the third-party library.
- tag: (optional) tag of the third-party library, marking a specific version number.

#### Description

This command is used to install a specified component or all dependencies in the **oh-package.json5** file. If the **oh-package-lock.json5** file exists, the installation depends on the version specified in the **oh-package-lock.json5** file.

- ohpm install
  Installs dependencies to the local **oh_modules** folder and writes all dependencies to the **oh-package.json5** file.
- ohpm install <folder>
  Installs a local folder. By default, a symbolic link pointing to the folder is created.
  Example:
  ```
  ohpm install ../folder
  ```
- ohpm install <har file>
  Installs a compressed package. Pay attention to the following requirements:
  1. The file name extension must be .tar, .tar.gz, .tgz, or .har.
  2. The compressed package contains the package folder.
  3. The package folder must contain the oh-package.json5 file, which must contain the name and version fields.
  Example:
  ```
  ohpm install ./package.har
  ```

#### Options

#### install_all

- Default value: true
- Value type: boolean
- Alias: all

You can either omit parameters or append **--all** or **--install_all** to the **ohpm install** command to install all dependencies configured in the **oh-package.json5** file for all modules in your project.

In ohpm 26.0.0.630 and later versions, if installation is not required, append **--no-install_all** to the command.

#### save-dynamic

- Default value: false
- Value type: boolean

You can append the **--save-dynamic** parameter to the **ohpm install** command to write information about the installed third-party library to **dynamicDependencies** in the **oh-package.json5** file.

#### save-dev

- Default value: false
- Value type: boolean

You can append the **--save-dev** parameter to the **ohpm install** command to write information about the installed third-party library to **devDependencies** in the **oh-package.json5** file.

#### save-prod

- Default value: true
- Value type: boolean

You can append the **--save-prod** parameter to the **ohpm install** command to write information about the installed third-party library to **dependencies** in the **oh-package.json5** file. This is the default behavior of ohpm.

#### no-save

- Default value: true
- Value type: boolean

You can append the **--no-save** parameter to the **ohpm install** command to not write information about the installed third-party library to the **oh-package.json5** file. If no parameter is appended, information about the installed third-party library will be written to the **oh-package.json5** file.

#### prefix

- Default value: ""
- Value type: string

You can append the **--prefix <string>** parameter to the **ohpm install** command to specify the root directory of the package. The root directory must contain the **oh-package.json5** file.

#### parameterFile

- Default value: none
- Value type: string
- Alias: pf

You can append the **--pf <string>** or **--parameterFile <string>** parameter to the **ohpm install** command to specify the path to the parameterization configuration file. Before running this command, ensure that **parameterFile** is configured in the project-level **oh-package.json5** file.

#### registry

- Default value: ""
- Value type: URL

You can append the **--registry <registry>** parameter to the **ohpm install** command to specify a repository address. If the repository address is not specified, the repository address is obtained from the configuration by default.

#### fetch_timeout

- Default value: 60000
- Value type: number
- Alias: ft

You can append the **--ft <number>** or **--fetch_timeout <number>** parameter to the **ohpm install** command to set the operation timeout. If the parameter is not set, the default timeout of 60000 ms is used.

#### strict_ssl

- Default value: true
- Value type: boolean

If no parameter is appended to the **ohpm install** command, or **--strict_ssl** or **--strict_ssl true** is appended, HTTPS certificate verification is enabled.

In ohpm 26.0.0.630 and later versions, to disable verification, append **--no-strict_ssl** (recommended) or **--strict_ssl false** to the command.

#### max_concurrent

- Default value: 50
- Value type: number
- Alias: mc

You can append the **--mc <number>** or **--max_concurrent <number>** parameter to the **ohpm install** command to set the maximum number of concurrent requests (the maximum number of network requests at any time during the ohpm operation). If the parameter is not set, the default value **50** is used.

#### retry_times

- Default value: 1
- Value type: number
- Alias: rt

You can append the **--rt <number>** or **--retry_times <number>** parameter to the **ohpm install** command to set the maximum number of retry times for an operation. If the parameter is not set, the default value **1** is used.

#### retry_interval

- Default value: 1000
- Value type: number
- Alias: ri

You can append the **--ri <number>** or **--retry_interval <number>** parameter to the **ohpm install** command to set the retry interval. If the parameter is not set, the default value **1000** (in ms) is used.

#### experimental-concurrently-safe

- Default value: true
- Value type: boolean

You can append **--experimental-concurrently-safe** to the **ohpm install** command to install dependencies concurrently and securely. This is an experimental option.

#### target_path

- Default value: none
- Value type: string

You can append the **--target_path <string>** parameter to the **ohpm install** command to specify the path of the dependency configuration file (**oh-package.json5**) of each module in the context of a specific target product. During execution of the **ohpm install** command, ohpm preferentially installs the dependencies in the **<target_path>*/*<moduleName>*/oh-package.json5** file. For details, see [target_path](#section79331822125611).

#### log_level

- Default value: none
- Value type: string

In ohpm 6.0.2.636 and later versions, you can append the **--log_level <string>** parameter to the **ohpm install** command to specify the log level (**info**, **debug**, **warn**, or **error**) for execution of the current command. If this parameter is not set, the **log_level** setting in the .ohpmrc file is applied.

#### debug

- Default value: false
- Value type: boolean

In ohpm 6.0.2.636 and later versions, you can append the **--debug** parameter to the command to set the log level to **debug** for execution of the current command. This configuration takes effect only on the current command line and does not alter the log level configured in the .ohpmrc file. If this parameter is not set, the **log_level** setting in the .ohpmrc file is applied.

#### lockfile_stable_order

- Default value: false
- Value type: boolean

In ohpm 6.0.2.636 and later versions, you can append the **--lockfile_stable_order** parameter to the **ohpm install** command. This ensures that if the **oh-package.json5** file is not changed, the fields in the generated **oh-package-lock.json5** file remain unchanged.

#### odm_r2_project_root

- Default value: false
- Value type: boolean

In ohpm 6.0.2.636 and later versions, you can append the **--odm_r2_project_root** parameter to the **ohpm install** command. If the **overrideDependencyMap** configuration exists and the target configuration file contains dependencies configured with relative paths, ohpm will resolve and locate these relative paths based on the project root path. For details, see [odm_r2_project_root](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-ohpmrc#section136621053184912).

#### enable_cross_process_lock

- Default value: false
- Value type: boolean

In ohpm 6.0.2.636 and later versions, you can append the **--enable_cross_process_lock** parameter to the **ohpm install** command. Due to restrictions of the **oh_modules** directory structure, ohpm does not support the parallel execution of multiple **ohpm install**, **ohpm update**, or **ohpm uninstall** commands within the same project. To execute these commands in parallel for a project, set this parameter to **true** to have them run sequentially.

#### resolve_conflict_strict

- Default value: false
- Value type: boolean

In ohpm 6.0.2.636 and later versions, you can append **--resolve_conflict_strict** to the **ohpm install** command to enable the strict mode for handling dependency version conflicts. For details, see [resolve_conflict_strict](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-ohpmrc#section1942983310492).

#### resolve_conflict

- Default value: true
- Value type: boolean

In ohpm 6.0.2.636 and later versions, you can either omit parameters or append **--resolve_conflict** to the **ohpm install** command to have ohpm automatically resolve dependency version conflicts. For details, see [resolve_conflict](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-ohpmrc#section368717475562).

In ohpm 26.0.0.630 and later versions, if automatic conflict resolution is not required, append **--no-resolve_conflict** to the command.

#### cache

- Default value: none
- Value type: string

In ohpm 6.0.2.636 and later versions, you can append the **--cache <string>** parameter to the **ohpm install** command to specify the cache path.

#### auto_skip_install

- Default value: false
- Value type: boolean

In ohpm 26.0.0.410 and later versions, you can append the **--auto_skip_install** parameter to the **ohpm install** command to specify whether to skip the installation. For details, see [auto_skip_install](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-ohpmrc#section10908614105919).

#### metadata_cache

- Default value: false
- Value type: boolean

In ohpm 26.0.0.410 and later versions, you can add the **--metadata_cache** parameter to the **ohpm install** command to set whether to read the cache metadata in the **oh-install-meta.json5** file and the metadata cache file in the **~/.ohpm/cache/metadata** directory. For details, see [metadata_cache](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-ohpmrc#section184761329339).

#### symlink_for_local_dep

- Default value: false
- Value type: boolean

In ohpm 26.0.0.630 and later versions, you can append the **--symlink_for_local_dep** parameter to the **ohpm install** command to create symbolic links for the paths to the decompressed local HAR dependencies. For details, see [symlink_for_local_dep](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-ohpmrc#section10418162818277).

#### Example

Run the following command to install lottie:

```
ohpm install @ohos/lottie
```

Below is an output example:

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/17/v3/BIge8th2RRSDO961ze172w/en-us_image_0000002821743865.png?HW-CC-KV=V1&HW-CC-Date=20261205T130407Z&HW-CC-Expire=31536000000&HW-CC-Sign=A9240B43353041E4C5931404357B938D266E38ADFD3BDFEBFEE83FD8CA460AFC)

#### oh_modules

#### ohpm 1.0.0~1.3.0

During the execution of **ohpm install**, the dependencies of each module in the project are all installed in **oh_modules** in the module-specific root directory. All direct and indirect dependencies of the module are stored in tile mode in **.ohpm** in the **oh_modules** directory, and direct dependencies are added to the root directory of **oh_modules** as a symbolic link. Therefore, the same dependency is installed only once, reducing disk space usage and accelerating installation.

#### ohpm 1.4.x and later

From ohpm client 1.4.0, the dependencies of every module in the project are all installed in **oh_modules** in the root directory of the project. In addition, symbolic links of the direct dependencies of a module are generated in **oh_modules** in the module-specific root directory. These symbolic links point to the actual storage directories in **.ohpm** of **oh_modules** in the root directory of the project.

#### target_path

To support customized dependencies for different build targets during the build process, Hvigor automatically generates tailored dependency configuration files (**oh-package.json5**) for each module based on the target build product. You can use the **target_path** option with the **ohpm install** command to specify the path for the dependency configuration files (**oh-package.json5**) of each module within the context of a specific target product.

ohpm gives precedence to the dependencies specified in **<target_path>/moduleName/oh-package.json5**. It generates a lock file named **oh-package-<targetName>-lock.json5** in the **<project_root>/moduleName/** directory. When **target_path** is specified, the automatic handling of dependency version conflicts is enabled by default. After the dependencies are installed, ohpm will create new **oh-package.json5** files in the **<*target_path*>/resolve-conflict/*moduleName*/** directory.

The following is an example of the **target_path** directory structure:

```
+---default                   // <targetName> defaults to default.
|   |   dependencyMap.json5   // Path of the dependency configuration file of each module in a specific target context.
|   +---module1               // Directory for storing the dependency configuration file of a module in a specific target context. The directory name is the same as the root directory of the original module.
|   |       oh-package.json5  // Configuration file on which a module depends in a specific target context.
|   +---module2
|   |       oh-package.json5
|   |   oh-package.json5      // Project-level dependency configuration file generated in a specific target context.
```

The following is an example of the **dependencyMap.json5** file:

```
{
  targetName: "default",
  rootDependency: "./oh-package.json5",
  dependencyMap: {
       "module1": "./module1/oh-package.json5",
       "module2": "./module2/oh-package.json5"
  }
}
```

When the **ohpm install** command is used with a specified **target_path**, the priority of dependency configurations is determined by a specific hierarchy, as follows:

1. The **oh-package.json5** configured in **rootDependency** under **<target_path>/dependencyMap.json5** takes precedence over the **oh-package.json5** at the project root, that is, **<project_root>/oh-package.json5**.

2. The **overrides** and **overrideDependencyMap** configurations in the project-level configuration file specified by **projectPackageJson** in the .ohpmrc file take precedence over the corresponding configurations in both the **oh-package.json5** file configured by **rootDependency** in **<target_path>/dependencyMap.json5** and the **<project_root>/oh-package.json5** file.

3. **<target_path>/moduleName/oh-package.json5** has a higher priority than the dependency configuration files specified in **overrideDependencyMap**.

4. The dependency versions specified in **overrides** have the higher priority than the dependency versions specified in **<target_path>/moduleName/oh-package.json5**.

Only if **targetName** in **<target_path>/dependencyMap.json5** is non-empty and not equal to **'default'**, will the generated lock file name in **<project_root>/moduleName** be changed to **oh-package-targetName-lock.json5**.
