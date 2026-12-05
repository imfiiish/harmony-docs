---
title: "Immediate Update"
source: https://developer.huawei.com/consumer/en/doc/doccenter-atomic-service/develop-blocked-update
fileName: develop-blocked-update
lang: en
section: "Development and testing > Atomic service development > Guides > Developing an Atomic Service with ASCF > Development Process > Building a Project into the ASCF Paradigm Using a Third-Party Framework (Such as uni-app and Taro)"
updated: "2026-11-19 02:50:15"
---
# Immediate Update

This update mode applies if you want to trigger an immediate version update while the user is actively using the atomic service. To achieve so, you can call the [UpdateManager.onCheckForUpdate](https://developer.huawei.com/consumer/en/doc/doccenter-atomic-service/apis-updatemanager#updatemanageroncheckforupdate) API to listen for the atomic service update check result event, and then call [UpdateManager.applyUpdate](https://developer.huawei.com/consumer/en/doc/doccenter-atomic-service/apis-updatemanager#updatemanagerapplyupdate) (the API for restarting the atomic service) in the callback of [UpdateManager.onUpdateReady](https://developer.huawei.com/consumer/en/doc/doccenter-atomic-service/apis-updatemanager#updatemanageronupdateready), the API for listening for the new version download completion event.

The immediate update APIs are available only on devices running HarmonyOS 6.0.0(20) or later.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3c/v3/h2j-PnBAQ6GbUfgJAF6pxw/en-us_image_0000002789035698.png?HW-CC-KV=V1&HW-CC-Date=20261205T130650Z&HW-CC-Expire=31536000000&HW-CC-Sign=3004CB877B0204E540CF04971533F6B3DEB6D8F90221ED1C46023C80A3AE8607)

1. You can obtain a globally unique version update manager object via [has.getUpdateManager](https://developer.huawei.com/consumer/en/doc/doccenter-atomic-service/apis-updatemanager#hasgetupdatemanager).
2. You can check for any available updates for an atomic service via [UpdateManager.onCheckForUpdate](https://developer.huawei.com/consumer/en/doc/doccenter-atomic-service/apis-updatemanager#updatemanageroncheckforupdate).
3. If the atomic service has an available update, AppGallery will send a callback notification and attempt to download its latest package.
4. You can check whether the atomic service package has been downloaded via [UpdateManager.onUpdateReady](https://developer.huawei.com/consumer/en/doc/doccenter-atomic-service/apis-updatemanager#updatemanageronupdateready). Once the download is complete, the callback is triggered.
5. After the atomic service package is downloaded, a dialog is displayed, asking the user whether to update the atomic service.
6. If the user chooses to update the atomic service, you can call [UpdateManager.applyUpdate](https://developer.huawei.com/consumer/en/doc/doccenter-atomic-service/apis-updatemanager#updatemanagerapplyupdate) to restart the atomic service. The system will update the atomic service without requiring manual installation, and launch the new version after the update is successful.
  If the user declines to update the atomic service, the atomic service will continue running with the old version.

- After calling the update check API, you have to implement a dialog that asks the user whether to update the atomic service once its package has been downloaded.
- The dialog title must clearly prompt the user to confirm the update, for example, **Update reminder**.
- The update will proceed only after the user confirms it.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/30/v3/JWNQxsoRQ3mknxsNGh8ILw/en-us_image_0000002818315031.png?HW-CC-KV=V1&HW-CC-Date=20261205T130650Z&HW-CC-Expire=31536000000&HW-CC-Sign=C35DAAF8DF10B6AB0BBB22BF0ED36474E6E2D128FDF18E6BBD820389E242A463)

```
const updateManager = has.getUpdateManager();
updateManager.onCheckForUpdate(res => {
  console.info('Whether a new version is available', res.hasUpdate);
});
updateManager.onUpdateReady(() => {
  has.showModal({
    title: 'Update reminder',
    content: 'The new version is ready. Do you want to restart now?',
    confirmText: 'YES',
    success: (res) => {
      if (res.confirm) {
        updateManager.applyUpdate();
      }
    }
  });
});
```

- Immediate updates require you to implement a dialog that explicitly asks users to confirm the update. The update is only triggered upon user confirmation.
- For the atomic service on a single device, calls to the atomic service update listening API are limited to 6 times per day, with no more than 1 call allowed every 30 minutes.
