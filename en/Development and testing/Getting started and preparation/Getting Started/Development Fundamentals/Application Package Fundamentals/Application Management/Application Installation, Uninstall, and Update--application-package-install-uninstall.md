---
title: "Application Installation, Uninstall, and Update"
source: https://developer.huawei.com/consumer/en/doc/doccenter-getting-started/application-package-install-uninstall
fileName: application-package-install-uninstall
lang: en
section: "Development and testing > Getting started and preparation > Getting Started > Development Fundamentals > Application Package Fundamentals > Application Management"
updated: "2026-12-02 11:47:05"
---
# Application Installation, Uninstall, and Update

This topic describes application installation, uninstallation, and two update modes.

#### Installing or Uninstalling an Application

You can install and uninstall applications using debug commands, for example, the [install](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/bm-tool#install) and [uninstall](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/bm-tool#uninstall) commands in the bm tool. For details, see the [compilation, release, and deployment process](https://developer.huawei.com/consumer/en/doc/doccenter-getting-started/application-package-structure-stage#package-structure-in-the-release-phase) flowchart.

**Figure 1** Process of installing and uninstalling an application (applicable to developers)

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d4/v3/2e1NsIFnQyumNvS4qHhIBg/en-us_image_0000002828548509.png?HW-CC-KV=V1&HW-CC-Date=20261205T130645Z&HW-CC-Expire=31536000000&HW-CC-Sign=5FF6E584C1338EAF9B44AB8AD2688CB2D7E32FE40003096B44621545E7D4C90F)

After an application is released to AppGallery, users can install the application on their devices through the AppGallery.

**Figure 2** Process of installing and uninstalling an application (applicable to consumers)

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d7/v3/rcPfpakGRVGuLHz1S5yU7w/en-us_image_0000002828668435.png?HW-CC-KV=V1&HW-CC-Date=20261205T130645Z&HW-CC-Expire=31536000000&HW-CC-Sign=254CE1AF8B3B6D3C02891BDA14C4EF28FB249E6A25E512739A43BAC415162055)

#### Updating an Application

For developers, you need to first update the **versionCode** field in the [app.json5 configuration file](https://developer.huawei.com/consumer/en/doc/doccenter-getting-started/app-configuration-file), package the application using DevEco Studio, and release it on AppGallery. For users, you can update the application in either of the following ways after a new version is released:

- On AppGallery: AppGallery notifies the user of an available update, and the user can install the update by following the on-screen instructions.
- In the application: You can implement version update notifications by following [Detecting Whether a New App Version Is Available](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/store-update#detecting-whether-a-new-app-version-is-available). When the app finishes launching or the user manually checks for a new version in the app, an update dialog box is displayed, and the user can update the app as prompted.
