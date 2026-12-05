---
title: "Consistency Verification for Application Installation and Update"
source: https://developer.huawei.com/consumer/en/doc/doccenter-getting-started/install-and-update-consistency-verification
fileName: install-and-update-consistency-verification
lang: en
section: "Development and testing > Getting started and preparation > Getting Started > Development Fundamentals > Application Package Fundamentals > Application Management"
updated: "2026-12-02 11:47:05"
---
# Consistency Verification for Application Installation and Update

As applications become more and more complex, they are split into multiple modules for development and maintenance. Different teams are responsible for one or more modules. During application installation and update, consistency verification is performed on different fields to ensure application security and validity. This topic describes the consistency verification rules for signing certificates and configuration files during multi-module installation or update.

If the values of the **versionCode** field in the [app.json5 configuration file](https://developer.huawei.com/consumer/en/doc/doccenter-getting-started/app-configuration-file) are the same, the installed or updated packages are of the same version.

During application packaging, validity verification is performed. For details, see [Packing Tool](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/packing-tool).

#### Consistency Verification for Signing Certificate

| Field | Description | Consistency Verification for Installations | Consistency Verification for Updates |
| --- | --- | --- | --- |
| appId | Application ID, which is a unique identifier of the application. For details, see [What is appId](https://developer.huawei.com/consumer/en/doc/doccenter-getting-started/common-problem-of-application#what-is-appid). | Yes | Either **appId** or **appIdentifier** is the same. |
| appIdentifier | Unique ID of the application. For details, see [What Is appIdentifier](https://developer.huawei.com/consumer/en/doc/doccenter-getting-started/common-problem-of-application#what-is-appidentifier). | Yes | Either **appId** or **appIdentifier** is the same. |
| appDistributionType | Type in the app [profile file](https://developer.huawei.com/consumer/en/doc/doccenter-submission/agc-help-release-profile-0000002248341090), which identifies the release type of the app, for example, enterprise MDM app release. | Yes | No consistency verification is performed when an application is updated to a later version. |
| appProvisionType | Profile type. [Profile](https://developer.huawei.com/consumer/en/doc/doccenter-submission/agc-help-profile-overview-0000002283260125) type. Profiles are classified into debug and release types. Debug profile is used for debugging a local application or atomic service, and release profile is used for releasing an application or atomic service on the AppGallery. | Yes | No consistency verification is performed when an application is updated to a later version. |
| apl | Application [APLs](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/app-permission-mgmt-overview#basic-concepts-in-the-permission-mechanism), which are classified into three levels: normal, system_basic, and system_core. | Yes | No consistency verification is performed when an application is updated to a later version. |

#### Consistency Verification for Configuration File

| Field Name | Description | Installation Consistency Verification Rule | Update Consistency Verification Rule |
| --- | --- | --- | --- |
| bundleName | Identifies the application name. This field comes from the bundleName field in the [app.json5 configuration file](https://developer.huawei.com/consumer/en/doc/doccenter-getting-started/app-configuration-file). | Yes | Yes |
| versionCode | Identifies the application version number. This field comes from the versionCode field in the [app.json5 configuration file](https://developer.huawei.com/consumer/en/doc/doccenter-getting-started/app-configuration-file). | Yes | Yes |
| apiReleaseType | Identifies the type of the API target version required for the application to run. When the application is not installed on the device and contains multiple module packages, consistency is not verified when the modules are installed one by one. This field comes from the apiReleaseType field in the [app.json5 configuration file](https://developer.huawei.com/consumer/en/doc/doccenter-getting-started/app-configuration-file). | No | Yes |
| targetBundleName | Identifies the target application specified by the current package. An application configured with this field is an application with the overlay feature. This field comes from the targetBundleName field in the [app.json5 configuration file](https://developer.huawei.com/consumer/en/doc/doccenter-getting-started/app-configuration-file). | Yes | Yes |
| targetPriority | Identifies the priority of the current application. This field comes from the targetPriority field in the [app.json5 configuration file](https://developer.huawei.com/consumer/en/doc/doccenter-getting-started/app-configuration-file). | Yes | Yes |
| bundleType | Identifies the type of the application. This field comes from the bundleType field in the [app.json5 configuration file](https://developer.huawei.com/consumer/en/doc/doccenter-getting-started/app-configuration-file). | Yes | Yes |
| installationFree | Identifies whether installation-free is supported. This field comes from the installationFree field in the [module.json5 configuration file](https://developer.huawei.com/consumer/en/doc/doccenter-getting-started/module-configuration-file). | Yes | Yes |
| debug | Identifies whether the application is debuggable. This field comes from the debug field in the [app.json5 configuration file](https://developer.huawei.com/consumer/en/doc/doccenter-getting-started/app-configuration-file). | Yes | No |
| moduleType | Identifies the type of the module. This field comes from the type field in the [module.json5 configuration file](https://developer.huawei.com/consumer/en/doc/doccenter-getting-started/module-configuration-file). | Yes. The moduleName of the entry type cannot be modified within the same version. | Yes |
