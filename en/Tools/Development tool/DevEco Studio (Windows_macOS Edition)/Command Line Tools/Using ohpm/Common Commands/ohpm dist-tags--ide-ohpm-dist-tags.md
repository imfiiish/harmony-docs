---
title: "ohpm dist-tags"
source: https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-ohpm-dist-tags
fileName: ide-ohpm-dist-tags
lang: en
section: "Tools > Development tool > DevEco Studio (Windows/macOS Edition) > Command Line Tools > Using ohpm > Common Commands"
updated: "2026-12-03 06:51:36"
---
# ohpm dist-tags

A tag can be used to identify a specific version of a third-party library. When using the **ohpm install** command, you can use a tag in place of a version number to install a package.

#### Command Format

```
ohpm dist-tags [subcommand] [<@group>/]<pkg>[@<version>] <tag>
alias: dist-tags
```

- subcommand: subcommand, which can be list, add, update, or remove.
- @group: namespace of the third-party library. This parameter is optional.
- pkg: name of the third-party library. This parameter is mandatory.
- version: version number of the third-party library. This parameter is mandatory for the add and update subcommands.
- tag: tag. This parameter is mandatory for the add, update, and remove subcommands. A tag must start with an uppercase letter, lowercase letter, or digit and can contain a maximum of 60 characters, including uppercase letters, lowercase letters, digits, dots (.), underscores (_), and hyphens (-).

#### Description

Operates a tag. You can view all tags of a third-party library, add a tag to a specific version, modify a tag to point to another version, and delete a tag.

The **latest** tag is a special predefined tag that cannot be modified directly using **dist-tags** commands. It automatically points to the highest official release version. If there are no official versions, it defaults to the highest beta version.

For example, for a third-party library with versions 1.0.1-beta, 1.0.1, and 2.0.1-beta, the **latest** tag automatically points to 1.0.1 because it is the highest official release version.beta version.

#### Subcommands

#### list

```
ohpm dist-tags list [<@group>/]<pkg>
alias: ls
```

Lists all tags of the specified third-party library. In the command output, the **latest** tag is listed first, and other tags are listed in alphabetical order.

#### add

```
ohpm dist-tags add [<@group>/]<pkg>[@<version>] <tag>
```

Adds a tag to point to a specific version of the specified third-party library. If a tag with the same name already exists, the addition operation will fail.

#### update

```
ohpm dist-tags update [<@group>/]<pkg>[@<version>] <tag>
alias: up
```

Updates a tag to point to another version of the specified third-party library. If the specified tag does not exist, the update operation will fail.

#### remove

```
ohpm dist-tags remove [<@group>/]<pkg> <tag>
alias: rm
```

Removes a tag of the specified third-party library. If the specified tag is not found, the deletion will fail.

#### Options

#### publish_id

- Default value: ""
- Value type: string

You can append the **--publish_id <id>** parameter to the **ohpm dist-tags** command to specify the publish ID.

#### key_path

- Default value: ""
- Value type: string

You can append the **--key_path <p>** parameter to the **ohpm dist-tags** command to specify the SSH private key path.

#### registry

- Default value: none
- Value type: URL

You can append the **--registry <registry>** parameter to the **ohpm dist-tags** command to specify a repository address. If the repository address is not specified, the repository address is obtained from the configuration by default.

#### publish_registry

- Default value: ""
- Value type: URL

You can append the **--publish_registry <r>** parameter to the **ohpm dist-tags** command to specify a repository address for publishment. If this parameter is not set, the repository address is obtained from the configuration by default.

#### fetch_timeout

- Default value: 60000
- Value type: number
- Alias: ft

You can append the **--ft <number>** or **--fetch_timeout <number>** parameter to the **ohpm dist-tags** command to set the operation timeout. If the parameter is not set, the default timeout of 60000 ms is used.

#### strict_ssl

- Default value: true
- Value type: boolean

If no parameter is appended to the **ohpm dist-tags** command, or **--strict_ssl** or **--strict_ssl true** is appended, HTTPS certificate verification is enabled.

In ohpm 26.0.0.630 and later versions, to disable verification, append **--no-strict_ssl** (recommended) or **--strict_ssl false** to the command.

#### log_level

- Default value: none
- Value type: string

In ohpm 6.0.2.636 and later versions, you can append the **--log_level <string>** parameter to the **ohpm dist-tags** command to specify the log level (**info**, **debug**, **warn**, or **error**) for execution of the current command. If this parameter is not set, the **log_level** setting in the .ohpmrc file is applied.

#### debug

- Default value: false
- Value type: boolean

In ohpm 6.0.2.636 and later versions, you can append the **--debug** parameter to the command to set the log level to **debug** for execution of the current command. This configuration takes effect only on the current command line and does not alter the log level configured in the .ohpmrc file. If this parameter is not set, the **log_level** setting in the .ohpmrc file is applied.

#### Example

To import the 1.0.0 version of the @ohos/axios package by using a tag in the **oh-package.json5** file, perform the following steps:

1. Run the add subcommand of ohpm dist-tags to add the tag name beta to the 1.0.0 version of the @ohos/axios package.
  ```
  ohpm dist-tags add @ohos/axios@1.0.0 beta
  ```
2. In the oh-package.json5 file, use the beta tag to import the 1.0.0 version of the @ohos/axios package.
  ```
  {
    "dependencies": {
      // Import dependencies by tag. This example imports dependencies whose version tag is beta, corresponding to version 1.0.0.
      "@ohos/axios": "tag:beta"
    }
  }
  ```
