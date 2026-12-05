---
title: "How do I prevent the files from being deleted when the application is uninstalled?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-local-file-manager-20
fileName: faqs-local-file-manager-20
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > Application Framework Development > Local Data and Files > Local File Management"
updated: "2026-05-15 01:46:53"
---
# How do I prevent the files from being deleted when the application is uninstalled?

**Answer**

The files in the user directory will not be removed when the application is uninstalled. You can save user files in the media library public directory **/storage/media/100/local/files**.

**Sample Code**

You can use the **save()** method provided by [@ohos.file.picker](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-file-picker) to create a file in the user directory. The following is an example:

```
import { BusinessError } from '@kit.BasicServicesKit';
import { picker, fileIo } from '@kit.CoreFileKit';

let uri: string = '';

// Save content to the public directory
export async function saveToUser(content: string) {
  try {
    let DocumentSaveOptions = new picker.DocumentSaveOptions();
    // New file name
    DocumentSaveOptions.newFileNames = ['test.txt'];
    let documentPicker = new picker.DocumentViewPicker();
    documentPicker.save(DocumentSaveOptions).then((DocumentSaveResult: Array<string>) => {
      console.info('DocumentViewPicker.save successfully, uri: ' + JSON.stringify(DocumentSaveResult));
      uri = DocumentSaveResult[0];
      // Write the content into the newly created file
      let file = fileIo.openSync(uri, fileIo.OpenMode.READ_WRITE);
      fileIo.writeSync(file.fd, content);
    }).catch((err: BusinessError) => {
      console.error('DocumentViewPicker.save failed with err: ' + JSON.stringify(err));
    });
  } catch (error) {
    let err: BusinessError = error as BusinessError;
    console.error('DocumentViewPicker failed with err: ' + err.message);
  }
}
```
