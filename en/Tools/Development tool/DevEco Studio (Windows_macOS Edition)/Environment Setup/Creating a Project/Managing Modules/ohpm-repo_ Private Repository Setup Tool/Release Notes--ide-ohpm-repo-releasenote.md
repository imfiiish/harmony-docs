---
title: "Release Notes"
source: https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-ohpm-repo-releasenote
fileName: ide-ohpm-repo-releasenote
lang: en
section: "Tools > Development tool > DevEco Studio (Windows/macOS Edition) > Environment Setup > Creating a Project > Managing Modules > ohpm-repo: Private Repository Setup Tool"
updated: "2026-12-03 06:51:36"
---
# Release Notes

#### ohpm-repo 6.0.1

#### New Features

- Adds support for editing personal email addresses and phone numbers. For details, see Personal Center Home Page.
- Adds support for editing users' email addresses and phone numbers. For details, see User Management.
- Adds support for batch upload of third-party packages. For details, see Repository Management and Setting the Configuration File.
- Adds support for configuring custom login authentication plugins. For details, see Custom Login Authentication Plugin and Setting the Configuration File.
- Adds support for HTTPS authentication certificate verification when a private repository accesses an external public repository. For details, see uplink, ohpm-repo export_pkginfo, ohpm-repo batch_download, and Using Uplinks.

#### ohpm-repo 6.0.0

#### New Features

Adds support for separate configurations of release policies for standard versions and pre-release versions during repository editing. For details, see [Repository Management](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-ohpm-depot-management).

#### ohpm-repo 5.5.1

#### New Features

Adds support for returning metadata of a fixed version. For details, see [Fetch Metadata](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-interface-protocol#section1520210917535).

#### Changed Features

**Removes the dependency on the third-party library****node-fetch****from ohpm-repo.**

Removes the dependency on the third-party library **node-fetch** from ohpm-repo since ohpm-repo 5.5.1, as **node-fetch** has not been updated or maintained for a long time.

**Change impact**

Plugins developed based on ohpm-repo that use the **node-fetch** third-party library previously depended on by ohpm-repo will report errors indicating that the **node-fetch** library cannot be found after ohpm-repo is upgraded to 5.5.1.

**Adaptation guide**

Solution 1: Replace **node-fetch** in the plugin with another third-party library.

Solution 2: Run the **npm install node-fetch@2.7.0** command in the ohpm-repo installation package to install the **node-fetch** third-party library.

#### ohpm-repo 5.4.5 Beta

#### New Features

Adds the **CheckUpdate** API to check for updates to currently imported third-party libraries. For details, see [CheckUpdate](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-interface-protocol#section10485176173712).

#### ohpm-repo 5.4.3 Beta

#### New Features

- Allows deploying the ohpm-repo private repository based on a Dockerfile. For details, see Deploying the ohpm-repo Service Using a Dockerfile.
- Adds support for ohpm-repo to pull the metadata of the simplified version. For details, see Fetch Metadata.

#### ohpm-repo 5.4.0

#### New Features

Allows exporting and importing the package permission data using ohpm-repo. For details, see [ohpm-repo export_pkgPermission](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-ohpm-repo-export-pkgpermission) and [ohpm-repo import_pkgPermission](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-ohpm-repo-import-pkgpermission).

#### ohpm-repo 5.3.0

#### New Features

- Supports configuration of multiple repositories and the read, write, and publishing policies for each repository. For details, see Repository Management.

- Adds support for configuring management permissions for each package, including setting package viewers, maintainers, and owners. For details, see Package Permission Management.

#### ohpm-repo 5.2.0

#### New Features

Adds consistency checks for OHMUrl versions of third-party library bytecode files in ohpm-repo. For details, see [content_check_plugin](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-ohpm-repo-configuration#section1216516278174).

For more historical versions, see [Release Notes](https://developer.huawei.com/consumer/en/doc/doccenter-release-notes/history-versions).
