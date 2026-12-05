---
title: "Initializing a Storage Instance"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/cloudfoundation-storage-initialize-bucket
fileName: cloudfoundation-storage-initialize-bucket
lang: en
section: "Guides and API references > Guides > Application Services > Cloud Foundation Kit > Cloud Storage"
updated: "2026-12-02 11:48:49"
---
# Initializing a Storage Instance

#### Constraints

This feature supports phones and tablets by default. Starting from version 5.1.0(18), support for wearables is added. From version 5.1.1(19), TVs are also supported. From version 6.1.0(23), PCs/2-in-1 devices are supported as well.

#### Prerequisites

You have [enabled Cloud Storage](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/cloudfoundation-enable-storage).

#### Procedure

Call [cloudStorage.bucket](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/cloudfoundation-cloudstorage#bucket) to initialize a storage instance.

1. Import required modules.
  ```
  import { cloudStorage } from '@kit.CloudFoundationKit';
  ```
2. Initialize the instance using either of the following methods:
  - Initializing the default instance
    ```
    let bucket: cloudStorage.StorageBucket = cloudStorage.bucket();
    ```
  - Initializing a specified instance
    ```
    let bucket: cloudStorage.StorageBucket = cloudStorage.bucket('bucket001-2wezr'); // Specify the bucket001-2wezr instance.
    ```
  If you choose to initialize a specified Cloud Storage instance, ensure that the instance exists on the cloud; otherwise, subsequent operations will result in an error indicating that the instance cannot be found. Create a storage instance on the cloud. For details, please refer to [Managing Storage Instances](https://developer.huawei.com/consumer/en/doc/AppGallery-connect-Guides/agc-storage-manage-bucket-0000001281294006).
