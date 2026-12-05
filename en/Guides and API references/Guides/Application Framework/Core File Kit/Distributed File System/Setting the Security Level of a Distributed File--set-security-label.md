---
title: "Setting the Security Level of a Distributed File"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/set-security-label
fileName: set-security-label
lang: en
section: "Guides and API references > Guides > Application Framework > Core File Kit > Distributed File System"
updated: "2026-12-02 11:49:56"
---
# Setting the Security Level of a Distributed File

The security capabilities vary with devices. For example, small embedded devices provide fewer security capabilities than tablets. The security requirements also vary with data. For example, personal health information and bank card information are not expected to be accessed by devices of lower security levels. HarmonyOS provides a complete set of data and device classification standards and supports customization of data transfer policies for different devices. For details, see [Access Control by Device and Data Level](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/access-control-by-device-and-data-level).

#### Available APIs

For details about APIs, see [ohos.file.securityLabel](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-file-securitylabel).

Table 1 Security level APIs

| API | Description | Category | Synchronous Programming | Asynchronous Programming |
| --- | --- | --- | --- | --- |
| setSecurityLabel | Sets a security level for a file. | Method | Supported | Supported |
| getSecurityLabel | Obtains the security level of a file. | Method | Supported | Supported |

- In distributed networking, a device can view the files that have a higher security level but cannot access them.
- The default security level of the distributed file system data is S3. Applications can set the security level of files.

#### Development Example

Obtain the sandbox path of a file and set the data security level. For details about how to obtain the context, see [Obtaining the Context of UIAbility](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/uiability-usage#obtaining-the-context-of-uiability).

```
// Obtain the sandbox path of the file for which the data level is to be set. Obtain the context in the component, and ensure that this.getUIContext().getHostContext() returns UIAbilityContext.
let context = this.getUIContext().getHostContext() as common.UIAbilityContext;
let pathDir = context.filesDir;
let filePath = pathDir + '/test.txt';

// Open the file.
let file: fileIo.File | null = null;
try {
  file = fileIo.openSync(filePath, fileIo.OpenMode.READ_WRITE | fileIo.OpenMode.CREATE);
  // Set the data level of the file to s0.
  securityLabel.setSecurityLabel(filePath, 's0').then(() => {
    console.info('Succeeded in setting security label.');
    fileIo.closeSync(file);
  }).catch((err: BusinessError) => {
    console.error(`Failed to set security label. Code: ${err.code}, message: ${err.message}`);
    if (file) {
      try {
        fileIo.closeSync(file);
      } catch (closeErr) {
        console.error(`Failed to close file`);
      }
    }
  });
} catch (err) {
  console.error(`Failed to open file. Code: ${err.code}, message: ${err.message}`);
  if (file) {
    try {
      fileIo.closeSync(file);
    } catch (closeErr) {
      console.error(`Failed to close file`);
    }
  }
}
```
