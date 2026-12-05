---
title: "How do I convert a Base64 string to an image and save it?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-media-library-3
fileName: faqs-media-library-3
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > Application Framework Development > Local Data and Files > Media File Management (Media Library)"
updated: "2026-05-15 01:46:48"
---
# How do I convert a Base64 string to an image and save it?

You can use [buffer.from](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-buffer#bufferfrom) to convert the Base64 string into a **Buffer** object, and use [fileIo.writeSync](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-fileio#fileiowritesync) to write the **Buffer** object to a file.

Sample code:

```
import { buffer } from '@kit.ArkTS';
import { fileIo } from '@kit.CoreFileKit';
import { common } from '@kit.AbilityKit';
import { fileUri } from "@kit.CoreFileKit";
import { hilog } from '@kit.PerformanceAnalysisKit';

// In the utility class, retrieve the Context from the Entry Ability and save it to AppStore, then use AppStore to retrieve it in the utility class
let context = AppStorage.get("context") as UIContext;
let filesDir = context.getHostContext()!.filesDir;

// Data is the base64 string that needs to be converted, and returns the sandbox path URI
export async function writeFile(data: string): Promise<string> {
  let uri = ''
  try {
    let filePath = filesDir + "/1.png";
    uri = fileUri.getUriFromPath(filePath);
    let file = fileIo.openSync(filePath, fileIo.OpenMode.READ_WRITE | fileIo.OpenMode.CREATE);
    console.info("file fd: " + file.fd);
    const reg = new RegExp("data:image/\\w+;base64,")
    const base64 = data.replace(reg, "");
    console.log("base64flag", base64)
    const dataBuffer = buffer.from(base64, 'base64')
    let writeLen = fileIo.writeSync(file.fd, dataBuffer.buffer);
    hilog.info(0xA0c0d0,'uri',uri)
    fileIo.closeSync(file);
  }
  catch (Error) {
    hilog.error(0xA0c0d0,'Error',Error.code)
  }
  return uri;
}
```
