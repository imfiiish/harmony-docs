---
title: "How do I obtain files in the rawfile directory through ResourceManager?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-ability-111
fileName: faqs-ability-111
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > Application Framework Development > Application Framework > Ability"
updated: "2026-05-15 01:47:02"
---
# How do I obtain files in the rawfile directory through ResourceManager?

**Solution**

You can use [getRawFileList](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-resource-manager#getrawfilelist10) in [@ohos.resourceManager](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-resource-manager) to obtain all files in the **rawFile** directory. Refer to the code snippet below.

```
import { BusinessError } from '@kit.BasicServicesKit';

// Passing in '' indicates obtaining a list of files in the root directory of rawfile
try {
  let context = AppStorage.get('context') as UIContext;
  context.getHostContext()!.resourceManager.getRawFileList('', (error: BusinessError, value: Array<string>) => {
    if (error != null) {
      console.error(`callback getRawFileList failed, error code: ${error.code}, message: ${error.message}.`);
    } else {
      let rawFile = value;
    }
  });
} catch (error) {
  let code = (error as BusinessError).code;
  let message = (error as BusinessError).message;
  console.error(`callback getRawFileList failed, error code: ${code}, message: ${message}.`);
}
```
