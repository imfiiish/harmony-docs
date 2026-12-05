---
title: "What should I do if the error message 'the parameters check fails this is fail path' is displayed?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-local-file-manager-31
fileName: faqs-local-file-manager-31
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > Application Framework Development > Local Data and Files > Local File Management"
updated: "2026-05-15 01:46:57"
---
# What should I do if the error message "the parameters check fails this is fail path" is displayed?

**Symptom**

```
public static timelineReceivedResult(path: string): void {
  if (!path) {
    console.error('Invoke empty file path')
    return;
  }
  let filename = path.substring(path.lastIndexOf("/") + 1);
  let uri = fileUri.getUriFromPath(path);
  let header = new Map<Object, string>();
  let files: Array<request.File> = [
    {
      filename: filename,
      name: 'test',
      uri: uri,
      type: 'txt'
    }
  ]
  let data: Array<request.RequestData> = []; // { name: 'name', value: 'value' }
  let uploadConfig: request.UploadConfig = {
    url: 'http://30.7.242.25:8800',
    header: header,
    method: 'POST',
    files: files,
    data: data
  }

  // Upload the local application file to the web server.
  try {
    request.uploadFile(context, uploadConfig)
      .then((uploadTask: request.UploadTask) => {
        uploadTask.on('complete', (taskStates: Array<request.TaskState>) => {
          for (let i = 0; i < taskStates.length; i++) {
            console.info(`upload complete taskState: ${JSON.stringify(taskStates[i])}`);
          }
        });
      })
      .catch((err: BusinessError) => {
        console.error(`Invoke uploadFile failed, code is ${err.code}, message is ${err.message}`);
      })
  } catch (error) {
    let err: BusinessError = error as BusinessError;
    console.error(`Invoke uploadFile failed, code is ${err.code}, message is ${err.message}`);
  }
}
```

When the parameter check fails, the system enters the error processing path.

**Solution**

Upload the file from the **cache** directory. Currently, only the internal protocol is supported.

**Reference**

[@ohos.request (Upload and Download)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-request)
