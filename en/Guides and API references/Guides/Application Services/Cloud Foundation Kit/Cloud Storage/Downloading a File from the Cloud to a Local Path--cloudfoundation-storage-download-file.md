---
title: "Downloading a File from the Cloud to a Local Path"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/cloudfoundation-storage-download-file
fileName: cloudfoundation-storage-download-file
lang: en
section: "Guides and API references > Guides > Application Services > Cloud Foundation Kit > Cloud Storage"
updated: "2026-12-02 11:49:12"
---
# Downloading a File from the Cloud to a Local Path

After a file is uploaded to the cloud, you can download the file from the cloud to a local path.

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
  import { request } from '@kit.BasicServicesKit';
  import { BusinessError } from '@kit.BasicServicesKit';
  import { hilog } from '@kit.PerformanceAnalysisKit';
  import { GlobalContext } from '../common/GlobalContext';
  ```
2. Download a file.
  1. Call the [StorageBucket.downloadFile](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/cloudfoundation-cloudstorage#downloadfile) API to create a download task and listen for the **progress**, **completed**, and **failed** events of the download task.
  2. Start the download task.
    After the download is successful, the file will be saved in the [context.cacheDir](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-application-context#properties) directory.
  The complete sample code is as follows:
  ```
  cloudStorage.bucket().downloadFile(GlobalContext.getContext(), {
    localPath: `./${Date.now()}_` + UI.uploadFileName,
    cloudPath: UI.uploadFileName
  })
    .then((task: request.agent.Task) => {
      task.on('progress', (progress) => {
        hilog.info(0x0000, 'Storage', `on progress ${JSON.stringify(progress)} `);
      });
      task.on('completed', (progress) => {
        hilog.info(0x0000, 'Storage', `on completed ${JSON.stringify(progress)} `);
        UI.listDir(GlobalContext.getContext().cacheDir);
      });
      task.on('failed', (progress) => {
        hilog.info(0x0000, 'Storage', `on failed ${JSON.stringify(progress)} `);
      });
      task.start((err: BusinessError) => {
        if (err) {
          hilog.error(0x0000, 'Storage',
            `Failed to start the downloadFileWithTask task, code: ${err.code}, message: ${err.message}`);
        } else {
          hilog.info(0x0000, 'Storage', `Succeeded in starting a downloadFileWithTask task. result: ${task.tid}`);
        }
      });
    }).catch((error: BusinessError) => {
    hilog.error(0x0000, 'Storage', `Failed to downloadFile code: ${error.code}, message: ${error.message}`);
  });
  ```
  If a file with the same name already exists locally, an error will occur during the download. You can set [DownloadParams.overwrite](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/cloudfoundation-cloudstorage#downloadparams) to determine whether to overwrite the local file.
