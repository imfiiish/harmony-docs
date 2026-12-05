---
title: "E2E Verification"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/e2e-verification
fileName: e2e-verification
lang: en
section: "Guides and API references > Guides > Application Framework > Core File Kit > Application Files > Application Data Backup and Restore > Adaptation Guide for Data Migration During Device Upgrade > Verifying the Application Data Migration"
updated: "2026-12-02 11:52:26"
---
# E2E Verification

After your app is adapted and [released on HUAWEI AppGallery](https://developer.huawei.com/consumer/en/doc/doccenter-distribution/agc-help-releaseharmony-0000001933963166), you need to simulate the scenario where a user upgrades the device from HarmonyOS to HarmonyOS NEXT to verify the app data migration result.

1. After your app is adapted and released on HUAWEI AppGallery, you can verify the app data migration result in an end-to-end manner. The currently used device runs HarmonyOS NEXT. Before upgrade verification, you need to roll back the device from HarmonyOS NEXT to HarmonyOS. To roll back the system, go to **Settings** > **System** > **Developer options** > **System rollback**.
2. After the device is rolled back to HarmonyOS, the APK application data needs to be preset. After the data is preset, you need to upgrade the device from HarmonyOS to HarmonyOS NEXT. To update the system, choose **Settings** > **System update** > **Software update**.
3. The device is successfully upgraded from HarmonyOS to HarmonyOS NEXT. After startup, application data migration starts. You need to verify the data migration result after the application data migration is complete.
