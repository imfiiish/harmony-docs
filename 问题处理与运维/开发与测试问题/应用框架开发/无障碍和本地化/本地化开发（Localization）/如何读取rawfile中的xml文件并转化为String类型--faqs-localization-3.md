---
title: "如何读取rawfile中的xml文件并转化为String类型"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-localization-3
fileName: faqs-localization-3
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 应用框架开发 > 无障碍和本地化 > 本地化开发（Localization）"
updated: "2026-10-27 03:20:21"
---
# 如何读取rawfile中的xml文件并转化为String类型

使用resourceManager的getRawFileContent接口获取xml数据。使用util工具函数中的decodeToString接口将数据转化为string类型。

参考代码如下：

```
import { BusinessError } from '@kit.BasicServicesKit';
import { util } from '@kit.ArkTS';

// In the utility class, retrieve the Context from the Entry Ability and save it to AppStore, then use AppStore to retrieve it in the utility class
let context = AppStorage.get("context") as UIContext;

try {
  context.getHostContext()!.resourceManager.getRawFileContent('test.xml', (error, value) => {
    if (error != null) {
      console.log('error is ' + error);
    } else {
      let rawFile = value;
      let textDecoder = util.TextDecoder.create('utf-8', { ignoreBOM : true });
      let rawFileString = textDecoder.decodeToString( rawFile , {stream: false});
    }
  });
} catch (error) {
  let code = (error as BusinessError).code;
  let message = (error as BusinessError).message;
  console.error(`callback getRawFileContent failed, error code: ${code}, message: ${message}.`);
}
```

**参考链接**

[getRawFileContent](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-resource-manager#getrawfilecontent9)
