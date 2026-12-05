---
title: "How do I obtain the application version information on the native side?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-ndk-24
fileName: faqs-ndk-24
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > Application Framework Development > NDK > NDK Development"
updated: "2026-05-15 01:46:55"
---
# How do I obtain the application version information on the native side?

There is no native API for obtaining the application version information. You can obtain the application version information from ArkTS and pass the obtained information to the native side.

You can obtain **bundleInfo** using **bundleManager** in the **@kit.AbilityKit** module. **bundleInfo** contains the application version number and version name.

For details about how to pass data from ArkTS to native, see:

```
import { bundleManager } from '@kit.AbilityKit';
import { BusinessError } from '@kit.BasicServicesKit';

@Entry
@Component
struct Index {
  @State message: string = 'Hello World';

  build() {
    Row() {
      Column() {
        Text(this.message)
          .fontSize(50)
          .fontWeight(FontWeight.Bold)
          .onClick(() => {
            bundleManager.getBundleInfoForSelf(bundleManager.BundleFlag.GET_BUNDLE_INFO_WITH_APPLICATION).then((bundleInfo)=>{
              let versionName = bundleInfo.versionName;//Application version name
              let versionNo = bundleInfo.versionCode;//Application version number
            }).catch((error : BusinessError)=>{
              console.error("get bundleInfo failed,error is "+error)})
          })
      }
      .width('100%')
    }
    .height('100%')
  }
}
```

For details about how to pass data from ArkTS to native, see:

[Node-API Development Process](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/use-napi-process)

For details about how to obtain module information, see:

[bundleInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-bundlemanager-bundleinfo#bundleinfo-1)

[@ohos.bundle.bundleManager (Bundle Management Module)](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-bundlemanager)
