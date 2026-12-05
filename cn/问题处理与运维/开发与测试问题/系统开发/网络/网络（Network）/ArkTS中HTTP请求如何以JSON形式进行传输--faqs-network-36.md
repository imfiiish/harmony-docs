---
title: "ArkTS中HTTP请求如何以JSON形式进行传输"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-network-36
fileName: faqs-network-36
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 系统开发 > 网络 > 网络（Network）"
updated: "2026-10-27 03:22:24"
---
# ArkTS中HTTP请求如何以JSON形式进行传输

HTTP协议消息头中，Content-Type表示媒体类型。

设置参数值为application/json。请求中的数据将以JSON形式传输。参考代码如下：

```
import { http } from '@kit.NetworkKit';

class Header {
  public contentType: string;
  constructor(contentType: string) {
    this.contentType = contentType;
  }
}
let httpRequest = http.createHttp();
let promise = httpRequest.request("EXAMPLE_URL", {
  method: http.RequestMethod.GET,
  connectTimeout: 60000,
  readTimeout: 60000,
  header: new Header('application/json')
});
```

**参考链接**

[request](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-http#request)
