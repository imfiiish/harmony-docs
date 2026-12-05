---
title: "Changelogs"
source: https://developer.huawei.com/consumer/en/doc/doccenter-release-notes/ide-changelogs-2600
fileName: ide-changelogs-2600
lang: en
section: "Release Notes > HarmonyOS Version > Latest Version (26.0.0) > 26.0.0 > DevEco Studio"
updated: "2026-09-14 03:12:04"
---
# Changelogs

#### Changes Introduced in DevEco Studio 26.0.0 Beta2

#### DevEco Studio Platform Upgrade with the New UI Enabled by Default, Requiring Plugin Adaptation

After DevEco Studio upgrades its underlying platform to IntelliJ 2026.1.1, the new UI is enabled by default, bringing changes to the UI and interaction methods. The JDK bundled with the platform is upgraded from version 21 to 25. Plugins need to be adapted to the new platform.

**Change impact**

1. New UI enabled by default: After the upgrade to the IntelliJ 2026.1.1 platform, the new UI is enabled by default, with changes to the UI layout, icon styles, and some interaction methods. To use the classic UI, you need to manually enable it.
2. Plugin adaptation: Plugins that are not adapted to IntelliJ 2026.1.1 may become unavailable.
3. Changes to some menu paths:
  - Server Certificates
    Before: Settings > Tools > Server Certificates
    After: Settings > Appearance & Behavior > System Settings > Server Certificates
  - Required Plugins
    Before: Settings > Build, Execution, Deployment > Required Plugins
    After: Settings > Appearance & Behavior > Required Plugins
  - Trusted Locations
    Before: Settings > Build, Execution, Deployment > Trusted Locations
    After: Settings > Appearance & Behavior > Trusted Locations

**Adaptation guide**

1. To switch back to the classic UI, choose File > Settings... from the menu bar (DevEco Studio > Preferences/Settings... on macOS), choose Appearance & Behavior > New UI, deselect Enable new UI, and click Apply. In the dialog box displayed, click Restart to restart DevEco Studio and complete the UI switch. You are advised to adapt to the new UI first, as the classic UI will no longer be supported in future versions.
2. Use a plugin version that has been adapted to the new IntelliJ 2026.1.1 platform.

#### Gradle Version Change for ArkUI-X Projects

ArkUI-X projects created with earlier versions of DevEco Studio may fail to build after DevEco Studio is upgraded to 26.0.0 Beta2 or later.

**Change impact**

If an ArkUI-X project was created with a version earlier than DevEco Studio 26.0.0 Beta2, the project may fail to build after DevEco Studio is upgraded to Beta2 or later, with the error message ''Could not open settings generic class cache for settings file''.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9a/v3/mAssri6NSruUzSwtZEHGIA/en-us_image_0000002659368057.png?HW-CC-KV=V1&HW-CC-Date=20261205T130343Z&HW-CC-Expire=31536000000&HW-CC-Sign=88BD984343BDBE11106791D0FEC169EC173F5DF68A4FABCE5DFF98F9AFC7DB5A)**Adaptation guide**

- Method 1: Upgrade and adapt to the new Gradle version
  Change **distributionUrl** in the **gradle-wrapper.properties** file to upgrade Gradle to version 9.4.0, and make the corresponding code adaptations.
  ```
  distributionUrl=https\://repo.huaweicloud.com/gradle/gradle-9.4.0-bin.zip
  ```
- Method 2: Specify JDK 21
  If JDK 21 is installed locally, specify JDK 21 using the **org.gradle.java.home** property in the **gradle.properties** file.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7e/v3/aIat1wMPRPid-SIBqQRMzA/en-us_image_0000002662851951.png?HW-CC-KV=V1&HW-CC-Date=20261205T130343Z&HW-CC-Expire=31536000000&HW-CC-Sign=44D82771F6A7968DE81E8428091083186A23FB37F2263EBC8A5AC82823B39D76)

#### Changes Introduced in DevEco Studio 26.0.0 Beta1

#### Node.js Version Upgrade

The Node.js version bundled with DevEco Studio and Command Line Tools is upgraded from 18 to 24. ohpm-repo is also adapted to Node.js 24.

**Change impact**

1. Custom plugins developed based on Hvigor and ohpm need to be adapted to Node.js 24.
2. Node.js 24 must be installed when deploying ohpm-repo.

**Adaptation guide**

1. For custom Hvigor and ohpm plugins, refer to the official Node.js 24 Release Notes to identify potential impacts and make the necessary adaptations.
2. Use Node.js 24 when deploying ohpm-repo.
