---
title: "Obtaining the Download URL of a Cloud File"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/cloudfoundation-storage-getdownloadurl
fileName: cloudfoundation-storage-getdownloadurl
lang: en
section: "Guides and API references > Guides > Application Services > Cloud Foundation Kit > Cloud Storage"
updated: "2026-12-02 11:49:15"
---
# Obtaining the Download URL of a Cloud File

After uploading a file to the cloud, you can obtain the download URL and provide it on your website for users to download the file.

#### Constraints

This feature supports phones and tablets by default. Starting from version 5.1.0(18), support for wearables is added. From version 5.1.1(19), TVs are also supported. From version 6.1.0(23), PCs/2-in-1 devices are supported as well.

#### Prerequisites

- You have [initialized a storage instance](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/cloudfoundation-storage-initialize-bucket).
- You have [uploaded a specified file to the cloud](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/cloudfoundation-storage-upload-file).

#### Procedure

1. Import required modules.
  ```
  import { cloudStorage } from '@kit.CloudFoundationKit';
  // ...
  import { BusinessError } from '@kit.BasicServicesKit';
  import { hilog } from '@kit.PerformanceAnalysisKit';
  ```
2. Call the [StorageBucket.getDownloadURL](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/cloudfoundation-cloudstorage#getdownloadurl) API to obtain the cloud file download URL.
  ```
  let bucket: cloudStorage.StorageBucket = cloudStorage.bucket();
  bucket.getDownloadURL(UI.uploadFileName).then((downloadURL: string) => {
    hilog.info(0x0000, 'Storage', `Succeeded in getting downLoadURL: ${downloadURL}`);
  }).catch((err: BusinessError) => {
    hilog.info(0x0000, 'Storage', `Failed to get DownloadURL code: ${err.code}, message: ${err.message}`);
  });
  ```
