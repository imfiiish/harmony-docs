---
title: "Application Package Overview"
source: https://developer.huawei.com/consumer/en/doc/doccenter-getting-started/application-package-overview
fileName: application-package-overview
lang: en
section: "Development and testing > Getting started and preparation > Getting Started > Development Fundamentals > Application Package Fundamentals"
updated: "2026-12-02 11:47:02"
---
# Application Package Overview

Before developing an app, you need to understand the basic knowledge such as the app design mechanism and application package structure.

#### Application and Application Package

A user application, also known as an application or app, runs on the operating system of devices and provides particular services for users. The software package corresponding to an application is called an application package.

The system provides an efficient management mechanism for application packages. With this mechanism, you can easily develop, install, query, update, and uninstall application packages. In addition, to allow an application to run across various chip platforms, such as x86, Arm, and other 32-bit or 64-bit platforms, the system abstracts away the differences between chip platforms for application packages.

#### Multi-Module Design Mechanism

- **Modular development**: An application may provide a wide range of features. It is a good practice to divide and manage application features by module. During development, you can develop each functional module as an independent module, which contains source code, resource files, third-party libraries, and configuration files. Each module can be built independently to implement specific features. This modular, loosely coupled mode facilitates application development, maintenance, and expansion.
- **Multi-device adaptation**: You may want your application to deliver features specific to device types. With the multi-module design mechanism, you can achieve this purpose by specifying the supported device types for each of the modules in your application. You can configure some modules to support all device types, and some to support only one or more device types (such as tablet). In this way, the AppGallery can distribute application packages to specified device types, with appropriate filtering, matching, and combination.

#### Module Types

There are two types of modules by usage scenario:

- **Modules of the ability type**: used to implement application functionality. Each module of the ability type is built into a Harmony Ability Package (HAP), in .hap format. As a basic unit for application installation, a HAP can be installed and run separately. An application contains one or more HAPs. Depending on the module from each it is built, a HAP is of the entry or feature type.
  - Entry HAP: built from an entry module, which serves as the application's main module and implements the application's entry screen, entry icon, or headline feature. Each application package distributed to devices of the same type may contain either zero or one entry HAP.
  - Feature HAP: built from a dynamic feature module. An application can contain zero, one, or more feature HAPs.
- **Modules of the library type**: used to implement code and resource sharing. This type of module can be referenced by other modules multiple times and, when used smartly, can reduce development and maintenance costs. Modules of the library type are classified as static or shared. Each is built into a shared package.
  - Static: static shared library. This type of library is built into a Harmony Archive (HAR), in .har format.
  - Shared: dynamic shared library. This type of library is built into a Harmony Shared Package (HSP), in .hsp format.
  Actually, a build of the shared library generates a HAR as well as an HSP. The HAR contains the interfaces exported from the HSP and is used by other modules in the application to reference the features of the HSP. For convenience purposes, it is usually considered that a shared library is built into an HSP.
  The table below lists the differences between the HAR and HSP.
  | Shared Package Type | Build and Running | Release and Reference |
  | --- | --- | --- |
  | HAR | The code and resources in the HAR are built with the invoking module, and if there are multiple invoking modules, the build product contains multiple copies of the same code and resources. Note: When [building a HAR](https://developer.huawei.com/consumer/en/doc/doccenter-getting-started/har-package#building-a-har), you are advised to enable code obfuscation to protect code assets. | In addition to being referenced within an application, a HAR can be independently packaged and released to the [OHPM central repository](https://ohpm.openharmony.cn/#/en/home) or [OHPM private repository](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-ohpm-repo) for reference by other applications. |
  | HSP | The code and resources in the HSP are built independently, and the build product contains only one copy of the code and resources. | Generally, the HSP is packaged with the application. Intra-application HSP and [integrated HSP](https://developer.huawei.com/consumer/en/doc/doccenter-getting-started/integrated-hsp) are supported. The intra-app HSP can only be referenced in an application; the integrated HSP can be published to the OHPM private repository and referenced in cross-applications. **NOTE** The integrated HSP is an intermediate form of the in-app HSP. It can only be compiled and built and cannot be installed independently. When an integrated HSP is built and released to the OHPM private repository, it is not coupled with a specific bundle name. When an integrated HSP is used, the toolchain automatically replaces the bundle name of the integrated HSP with that of the host application and generates a new HSP as the installation package of the host application. This new HSP functions as an in-app HSP of the host HAP. |
  **Figure 1** HAR and HSP in the App Pack
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/93/v3/Yqj_vLiUTnq-fDEEAip8aA/en-us_image_0000002828548507.png?HW-CC-KV=V1&HW-CC-Date=20261205T130645Z&HW-CC-Expire=31536000000&HW-CC-Sign=30AFA880F62B4EAE337DBD04C66E038C9A489E25AFB057F203A2192CA4416379)

#### Selecting a Package Type

The following table compares the HAP, HAR, and HSP in terms of their functionality and use scenarios.

| Module Type | Package Type | Description |
| --- | --- | --- |
| Ability | [HAP](https://developer.huawei.com/consumer/en/doc/doccenter-getting-started/hap-package) | A functional module of an application, which can be installed and run separately. |
| Static Library | [HAR](https://developer.huawei.com/consumer/en/doc/doccenter-getting-started/har-package) | Static shared package, which is reused in the build phase. - It can be shared within applications, or it can also be released as a second-party library (SDK) or third-party library (SDK) for other applications to use. - As a second-party library (SDK), it is released to the [OHPM private repository](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-ohpm-repo) for other internal applications to use. - As a third-party library (SDK), it is released to the [OHPM central repository](https://ohpm.openharmony.cn/#/en/home) for other external applications to use. - When multiple HAPs or HSPs reference the same HAR at the same time, code and resources are repeatedly copied between the packages. As a result, the application package size increases. - When [building a HAR](https://developer.huawei.com/consumer/en/doc/doccenter-getting-started/har-package#building-a-har), you are advised to enable code obfuscation to protect code assets. |
| Shared Library | [HSP](https://developer.huawei.com/consumer/en/doc/doccenter-getting-started/in-app-hsp) | Dynamic shared package, which is reused in the running phase. - When multiple HAPs or HSPs reference the same shared package, using an HSP instead of HAR as the shared package can avoid the unnecessary copies of code and resource files, thereby reducing the application package size. |

The following table compares the HAP, HSP, and HAR regarding their specifications. The symbol "√" means that the item is supported, and "×" means the opposite.

You can select a package type for development based on application requirements. For details, see [HAP](https://developer.huawei.com/consumer/en/doc/doccenter-getting-started/hap-package), [HAR](https://developer.huawei.com/consumer/en/doc/doccenter-getting-started/har-package), and [HSP](https://developer.huawei.com/consumer/en/doc/doccenter-getting-started/in-app-hsp).

| Specifications | HAP | HAR | HSP |
| --- | --- | --- | --- |
| Declaring the [UIAbility](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/uiability-overview) in the configuration file | √ | √ | √ |
| Declaring the [ExtensionAbility](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/extensionability-overview) in the configuration file | √ | √ | √ |
| Declaring the [pages](https://developer.huawei.com/consumer/en/doc/doccenter-getting-started/module-configuration-file#pages) tag in the configuration file | √ | × | √ |
| Including resource files and .so files | √ | √ | √ |
| Depending on other HARs | √ | √ | √ |
| Depending on other HSPs | √ | √ | √ |
| Being installed or run on a device separately | √ | × | √ |

- If the HAR supports the declaration of the pages tag, when the HAR is packaged into the HAP or HSP, the relative paths of pages existing in the HAR and HAP/HSP may be duplicated, disabling the specific routing page from being identified. Therefore, the configuration file of a HAR does not support declaration of the pages tag. Still, it can include pages, which can be redirected through navigation.
- As the HSP supports only intra-application sharing, a HAR that depends on any HSP can be shared only within the same application. Do not release such a HAR to a second-party or third-party library for other applications to use: Using it in other applications will result in build failures.
- HAR and HSP do not support cyclic dependency or dependency transfer. For details, see the constraints in HAR and HSP.
