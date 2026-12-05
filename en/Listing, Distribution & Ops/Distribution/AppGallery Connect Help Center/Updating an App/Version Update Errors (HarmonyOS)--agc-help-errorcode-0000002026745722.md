---
title: "Version Update Errors (HarmonyOS)"
source: https://developer.huawei.com/consumer/en/doc/doccenter-distribution/agc-help-errorcode-0000002026745722
fileName: agc-help-errorcode-0000002026745722
lang: en
section: "Listing, Distribution & Ops > Distribution > AppGallery Connect Help Center > Updating an App"
updated: "2024-11-14 07:56:33"
---
# Version Update Errors (HarmonyOS)

| Error Code | Description |
| --- | --- |
| [101](#section1528375913118) | Failed to verify the app model of the package during an update to the same version. |
| [102](#section89587123306) | Failed to verify the app model of the package during an update to a higher version. |
| [103](#section41531951530) | Failed to verify **targetBundleName** in the package. |
| [104](#section105491391932) | Failed to verify **targetPriority** in the package. |
| [105](#section1960011426317) | Failed to verify **module.name** in the **entry** package during an update to the same version. |
| [106](#section19598144518319) | Failed to verify **module.name** in the **entry** package during an update to a higher version. |

#### Error code 101: Failed to verify the app model of the package during an update to the same version

The updated package must use the same model (FA or Stage) as the version that has been released.

For details, please refer to [Application Package Fundamentals](https://developer.huawei.com/consumer/en/doc/harmonyos-guides-V5/application-package-fundamentals-V5).

#### Error code 102: Failed to verify the app model of the package during an update to a higher version

When the version that has been released uses the FA model, the updated package can use the same model or switch to the Stage model. However, if the version that has been released uses the Stage model, the updated package must also use the Stage model.

For details, please refer to [Application Package Fundamentals](https://developer.huawei.com/consumer/en/doc/harmonyos-guides-V5/application-package-fundamentals-V5).

#### Error code 103: Failed to verify targetBundleName in the package

Whether the **targetBundleName** parameter needs to be set during the update should be consistent with its status in the package that has been released.

For details, please refer to [app.json5 Configuration File](https://developer.huawei.com/consumer/en/doc/harmonyos-guides-V5/app-configuration-file-V5).

#### Error code 104: Failed to verify targetPriority in the package

Whether the **targetPriority** parameter needs to be set during the update should be consistent with its status in the package that has been released.

For details, please refer to [app.json5 Configuration File](https://developer.huawei.com/consumer/en/doc/harmonyos-guides-V5/app-configuration-file-V5).

#### Error code 105: Failed to verify module.name during an update to the same version

For the same device type (specified by **deviceType**), the value of **module.name** in the **entry** package for an update must be the same as that in the package which has been released. Otherwise, the app cannot be submitted for review.

For details, please refer to [module.json5 Configuration File](https://developer.huawei.com/consumer/en/doc/harmonyos-guides-V5/module-configuration-file-V5).

#### Error code 106: Failed to verify module.name during an update to a higher version

For the same device type (specified by **deviceType**), the value of **module.name** in the **entry** package for an update must be the same as that in the package which has been released. If they are inconsistent, app submission for review and release will not be affected, but user data may be lost after the update.

For details, please refer to [module.json5 Configuration File](https://developer.huawei.com/consumer/en/doc/harmonyos-guides-V5/module-configuration-file-V5).
