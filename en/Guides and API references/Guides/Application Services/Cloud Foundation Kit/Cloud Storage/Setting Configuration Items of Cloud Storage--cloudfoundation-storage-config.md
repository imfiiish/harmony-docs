---
title: "Setting Configuration Items of Cloud Storage"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/cloudfoundation-storage-config
fileName: cloudfoundation-storage-config
lang: en
section: "Guides and API references > Guides > Application Services > Cloud Foundation Kit > Cloud Storage"
updated: "2026-12-02 11:48:28"
---
# Setting Configuration Items of Cloud Storage

#### Constraints

This feature supports phones and tablets by default. Starting from version 5.1.0(18), support for wearables is added. From version 5.1.1(19), TVs are also supported. From version 6.1.0(23), PCs/2-in-1 devices are supported as well.

#### Procedure

1. Add the network permission to the **entry/src/main/module.json5** file.
  ```
  "requestPermissions": [
    {
      "name": "ohos.permission.INTERNET"
    }
  ]
  ```
2. (Optional) If Cloud Storage operations (such as uploading or downloading files) require users to sign in to the app, you need to perform the following operations:
  1. Obtain user credentials via AuthProvider.
  2. Pass the obtained credentials when calling the init() method for initialization.
3. (Optional) Customize initialization parameters.
  To customize initialization parameters used by APIs of Cloud Storage, such as the network type or task mode, refer to the following configuration.
  1. Import required modules.
    ```
    import { cloudCommon } from '@kit.CloudFoundationKit';
    import { request } from '@kit.BasicServicesKit';
    ```
  2. Use [StorageOptions.network](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/cloudfoundation-cloudcommon#storageoptions) to configure the network type used by APIs of Cloud Storage. If it is not set, the default value **request.agent.Network.ANY** is used. Use [StorageOptions.mode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/cloudfoundation-cloudcommon#storageoptions) to configure the working mode of Cloud Storage upload and download tasks. If it is not set, the default value **request.agent.Mode.BACKGROUND** is used.
    ```
    cloudCommon.init({
      storageOptions: {
        network: request.agent.Network.WIFI,
        mode: request.agent.Mode.FOREGROUND
      }
    });
    ```
