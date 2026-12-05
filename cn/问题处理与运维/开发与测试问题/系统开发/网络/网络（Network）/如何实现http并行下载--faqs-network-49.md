---
title: "如何实现http并行下载"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-network-49
fileName: faqs-network-49
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 系统开发 > 网络 > 网络（Network）"
updated: "2026-10-27 03:22:25"
---
# 如何实现http并行下载

使用上传下载模块进行下载。最多支持4个任务同时下载。

参考代码如下：

```
import { request } from '@kit.BasicServicesKit';
import { BusinessError } from '@kit.BasicServicesKit';

// Using AppStore to store UIContext in ExitAbility
const context = AppStorage.get("context") as UIContext;
let downloadTask: request.DownloadTask;
try {
  request.downloadFile(context.getHostContext(), { url: 'https://xxxx/xxxx.hap' }).then((data: request.DownloadTask) => {
    downloadTask = data;
  }).catch((err: BusinessError) => {
    console.error(`Failed to request the download. Code: ${err.code}, message: ${err.message}`);
  })
} catch (err) {
  console.error(`Failed to request the download. err: ${JSON.stringify(err)}`);
}
```

**参考链接**

[@ohos.request (上传下载)](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-request)
