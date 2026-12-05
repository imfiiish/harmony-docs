---
title: "Application Configuration Files"
source: https://developer.huawei.com/consumer/en/doc/doccenter-getting-started/application-configuration-file-overview-stage
fileName: application-configuration-file-overview-stage
lang: en
section: "Development and testing > Getting started and preparation > Getting Started > Development Fundamentals > Application Configuration Files"
updated: "2026-12-02 11:47:02"
---
# Application Configuration Files

Each application project must have configuration files in its code directory. These configuration files provide basic application information for build tools, operating systems, and application markets.

In the code of an application project developed based on the [stage model](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/ability-terminology#stage-model), there is an app.json5 configuration file and one or more module.json5 configuration files.

After the compilation, the contents of **app.json5** and **module.json5** in the build product of a single module will merge into a **module.json** file. For details, see [Package Structure in the Build Phase](https://developer.huawei.com/consumer/en/doc/doccenter-getting-started/application-package-structure-stage#package-structure-in-the-build-phase).

The [app.json5](https://developer.huawei.com/consumer/en/doc/doccenter-getting-started/app-configuration-file) file contains the following information:

- Application-wide configuration, including the bundle name, developer, and version number
- Device-specific configuration

The [module.json5](https://developer.huawei.com/consumer/en/doc/doccenter-getting-started/module-configuration-file) file contains the following information:

- Basic [module](https://developer.huawei.com/consumer/en/doc/doccenter-getting-started/application-package-overview#module-types) configuration, such as the name, type, description, and supported device types of the module
- Application component information, including the descriptions of the [UIAbility](https://developer.huawei.com/consumer/en/doc/doccenter-getting-started/module-configuration-file#abilities) and [ExtensionAbility](https://developer.huawei.com/consumer/en/doc/doccenter-getting-started/module-configuration-file#extensionabilities) components
- Information about the permissions required during application running
