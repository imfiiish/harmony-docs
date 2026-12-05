---
title: "如何实现http长连接"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-network-48
fileName: faqs-network-48
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 系统开发 > 网络 > 网络（Network）"
updated: "2026-10-27 03:22:25"
---
# 如何实现http长连接

可使用定时HTTP请求模拟长连接。参考代码如下：

```
import { http } from '@kit.NetworkKit';

let httpRequest = http.createHttp();
// 设置5秒轮询一次
setInterval(() => {
  httpRequest.request("EXAMPLE_URL", {
    method: http.RequestMethod.GET,
    connectTimeout: 60000,
    readTimeout: 60000
  }, (err, data) => {
    if (!err) {
      console.info('Received data:', JSON.stringify(data.result));
    } else {
      console.info('Polling error:', JSON.stringify(err));
    }
  })
}, 5000)
```
