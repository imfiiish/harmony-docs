---
title: "Upload and Download"
source: https://developer.huawei.com/consumer/en/doc/doccenter-app-quality/bpta-reasonable-request-use
fileName: bpta-reasonable-request-use
lang: en
section: "Best practices > Application Quality > Power Consumption  > Optimizing Application Power Consumption > Low Power Consumption of Background Tasks > Proper Use of Background Software Resources"
updated: "2026-11-23 13:53:26"
---
# Upload and Download

When an application needs to implement upload or download tasks, use the system service instead of applying for continuous tasks.

#### Constraints

N/A

#### Example

#### Upload

```
import { BusinessError, request } from '@kit.BasicServicesKit';

const uiContext: UIContext | undefined = AppStorage.get('uiContext');
let context = uiContext!.getHostContext()!;

let uploadTask: request.UploadTask;
let uploadConfig: request.UploadConfig = {
  url: 'http://www.example.com', //Replace the IP address of the real server manually
  header: { 'Accept': '*/*' },
  method: "POST",
  files: [{
    filename: "test",
    name: "test",
    uri: "internal://cache/test.jpg",
    type: "jpg"
  }],
  data: [{ name: "name123", value: "123" }],
};
try {
  //Upload request
  request.uploadFile(context, uploadConfig, (err: BusinessError, data: request.UploadTask) => {
    if (err) {
      console.error(`Failedtorequesttheupload.Code:${err.code},message:${err.message}`);
      return;
    }
    uploadTask = data;
  });
} catch (err) {
  console.error(`Failedtorequesttheupload.err:${JSON.stringify(err)}`);
}
```

#### Download

```
import { BusinessError, request } from '@kit.BasicServicesKit';
import { common } from '@kit.AbilityKit';

    try {
      let context = this.getUIContext().getHostContext() as common.UIAbilityContext;
      request.downloadFile(context, {
        url: 'https://xxxx/xxxxx.hap', // IP address of the server to download the file
        filePath: 'xxx/xxxxx.hap'
      }, (err: BusinessError, data: request.DownloadTask) => {
        if (err) {
          console.error(`Failedtorequestthedownload.Code:${err.code},message:${err.message}`);
          return;
        }
        let downloadTask: request.DownloadTask = data;
      });
    } catch (err) {
      console.error(`Failedtorequestthedownload.err:${JSON.stringify(err)}`);
    }
```

For details about how to use the upload and download APIs, see [Uploading and Downloading Application Files](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/app-file-upload-download).
