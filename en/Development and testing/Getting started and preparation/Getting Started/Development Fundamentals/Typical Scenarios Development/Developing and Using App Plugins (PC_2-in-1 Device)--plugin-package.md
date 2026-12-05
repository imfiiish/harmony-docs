---
title: "Developing and Using App Plugins (PC/2-in-1 Device)"
source: https://developer.huawei.com/consumer/en/doc/doccenter-getting-started/plugin-package
fileName: plugin-package
lang: en
section: "Development and testing > Getting started and preparation > Getting Started > Development Fundamentals > Typical Scenarios Development"
updated: "2026-12-02 11:47:05"
---
# Developing and Using App Plugins (PC/2-in-1 Device)

A plugin package is a shared package component based on an [HSP](https://developer.huawei.com/consumer/en/doc/doccenter-getting-started/in-app-hsp) and is used to extend the functionality of a host app (the app that loads and runs the plugin). Plugins are typically created by third-party developers or host app developers to provide additional features or services for the host app. For example, professional design software can use plugins to provide custom capabilities for different industries. Plugins rely on system capabilities to run, such as ArkTS APIs and Ability components. If a plugin does not rely on system capabilities, you can continue to use the app's existing plugin packaging method instead of packaging the plugin as an HSP. A plugin cannot run independently and requires the runtime environment and functionality provided by the host app.

#### Required Permission

To use plugins, the host app must request the ohos.permission.kernel.SUPPORT_LOCAL_PLUGIN permission. For details, see [Declaring Permissions](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/declare-permissions-in-acl).

```
"requestPermissions":[
    {
      "name" : "ohos.permission.kernel.SUPPORT_LOCAL_PLUGIN"
    }
  ]
```

#### Developing an App Plugin

This section describes how to configure a project, configure signing, and build and package an app plugin in DevEco Studio, helping you quickly build an HSP plugin package that can be integrated into a host app.

#### Configuring the Project

1. A plugin package is essentially a dynamic shared package (HSP). Create a plugin module in the project by referring to [Creating an HSP Module](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-hsp#section79378499185).
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f8/v3/kdQejc0uTLeLHfxABuyVjA/en-us_image_0000002800268560.png?HW-CC-KV=V1&HW-CC-Date=20261205T130646Z&HW-CC-Expire=31536000000&HW-CC-Sign=7F42219EAC5D01465828E29D0DF3961256CF510994A8FC05278DAA83248DE77F)
2. In [app.json5](https://developer.huawei.com/consumer/en/doc/doccenter-getting-started/app-configuration-file), set **bundleType** to **appPlugin** to identify the current package as an app plugin package. **bundleName** specifies the bundle name of the plugin.
  ```
  {
    "app": {
      "bundleName": "com.example.plugin",
      "vendor": "example",
      "versionCode": 1000000,
      "versionName": "1.0.0",
      "buildVersion": "1",
      "icon": "$media:layered_image",
      "label": "$string:app_name",
      "bundleType": "appPlugin"
    }
  }
  ```
3. In DevEco Studio, choose **File** > **Project Structure** from the menu bar and select **Automatically generate signature** on the **Signing Configs** page.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/aa/v3/lpwq2F4aQB2i0ujv9EL6UQ/en-us_image_0000002800108622.png?HW-CC-KV=V1&HW-CC-Date=20261205T130646Z&HW-CC-Expire=31536000000&HW-CC-Sign=1536209B089883DCD6E5C8BD4E8E7D74D752E6A35210D05A7F529A135999A889)

#### Building and Packaging the Plugin

1. Select the plugin module directory in the project and choose **Build** > **Make Module ${libraryName}** from the DevEco Studio menu bar to build the plugin.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/61/v3/DrzFoaVmRoiH3FDCzOTFhQ/en-us_image_0000002828548517.png?HW-CC-KV=V1&HW-CC-Date=20261205T130646Z&HW-CC-Expire=31536000000&HW-CC-Sign=F7EA11AA7321A46FDA7793FA4DA1EE2FC01E1EAB8CD45F636FB293F6936084E5)
2. After the build is complete, the corresponding output is generated in the project directory.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/60/v3/_sHysRYETmuJ7mIBAeiHWg/en-us_image_0000002828668443.png?HW-CC-KV=V1&HW-CC-Date=20261205T130646Z&HW-CC-Expire=31536000000&HW-CC-Sign=17F86FB61C7325687FF88F111B60DABF701B7F9BB413AF6DED3EB6C700B849F8)

#### Using an App Plugin

This section describes how a host app installs, updates, and uninstalls app plugins and integrates plugin capabilities by calling plugin APIs.

#### Installing or Updating a Plugin

1. Place the plugin HSP in a directory accessible to the host app, such as **/storage/Users/currentUser** or the host app's sandbox directory.
2. Request the **ohos.permission.kernel.SUPPORT_LOCAL_PLUGIN** permission in the **requestPermissions** field of the host app's [module.json5](https://developer.huawei.com/consumer/en/doc/doccenter-getting-started/module-configuration-file) file.
3. Call installLocalPlugin in the host app to install the plugin, as shown in the following example:
  ```
  import { pluginBundleManager } from '@kit.AbilityKit';
  import { BusinessError } from '@kit.BasicServicesKit';
  
  let pluginPaths: Array<string> = ['/storage/Users/currentUser/plugin.hsp'];
  
  pluginBundleManager.installLocalPlugin(pluginPaths)
    .then(() => {
      console.info('installLocalPlugin success');
    }).catch((err: BusinessError) => {
    console.error(`installLocalPlugin errData is errCode:${err.code}  message:${err.message}`);
  });
  ```

- After a plugin is updated, the host app must reload the plugin or restart for the update to take effect.
- If the plugin HSP is placed in /storage/Users/currentUser, the host app must also request the ohos.permission.READ_WRITE_USER_FILE permission.

#### Querying Plugins

Call getAllLocalPluginInfoForSelf in the host app to query plugin information.

```
import { pluginBundleManager } from '@kit.AbilityKit';
import { BusinessError } from '@kit.BasicServicesKit';

pluginBundleManager.getAllLocalPluginInfoForSelf().then((data): void => {
  console.info('getAllLocalPluginInfoForSelf plugin data is' + JSON.stringify(data));
}).catch((err: Error): void => {
  const businessErr = err as BusinessError;
  console.error(`getAllLocalPluginInfoForSelf errData is errCode:${businessErr.code}  message:${businessErr.message}`);
});
```

#### Uninstalling a Plugin

Call uninstallLocalPlugin in the host app to uninstall a plugin.

```
import { pluginBundleManager } from '@kit.AbilityKit';
import { BusinessError } from '@kit.BasicServicesKit';

let pluginBundleName = "com.example.plugin";

pluginBundleManager.uninstallLocalPlugin(pluginBundleName)
  .then(() => {
    console.info('uninstallLocalPlugin success');
  }).catch((err: BusinessError) => {
  console.error(`uninstallLocalPlugin errData is errCode:${err.code}  message:${err.message}`);
});
```
