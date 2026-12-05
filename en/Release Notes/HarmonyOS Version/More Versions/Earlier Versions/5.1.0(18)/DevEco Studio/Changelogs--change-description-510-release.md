---
title: "Changelogs"
source: https://developer.huawei.com/consumer/en/doc/doccenter-release-notes/change-description-510-release
fileName: change-description-510-release
lang: en
section: "Release Notes > HarmonyOS Version > More Versions > Earlier Versions > 5.1.0(18) > DevEco Studio"
updated: "2026-09-14 03:12:08"
---
# Changelogs

#### fastjson Upgrade for DevEco Studio

DevEco Studio now includes an upgraded version of its bundled fastjson library, moving from fastjson to fastjson2.

**Change Impact**

If a plugin developed for DevEco Studio relies on the fastjson library, using this plugin in DevEco Studio 5.1.0.828 will throw an error indicating that the fastjson library cannot be found.

**Adaptation Guide**

Adapt the plugin to fastjson2 or bundle a compatible fastjson version within your plugin.

#### Stack Trace Format Change

Since 5.1.0.828, stack traces include the module package name for better debugging.

```
at anonymous (entry/src/main/ets/pages/Index.ets:21:19)     // Before the change
at anonymous entry (entry/src/main/ets/pages/Index.ets:21:19)   // After the change
```

**Change Impact**

DevEco Studio remains fully compatible with the new format. Custom log-parsing tools or scripts may need updates to handle the modified stack trace structure.

**Adaptation Guide**

Adjust your tool to accommodate the changed format.
