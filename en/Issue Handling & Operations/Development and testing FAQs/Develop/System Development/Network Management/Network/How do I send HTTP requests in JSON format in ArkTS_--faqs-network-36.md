---
title: "How do I send HTTP requests in JSON format in ArkTS?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-network-36
fileName: faqs-network-36
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > System Development > Network Management > Network"
updated: "2026-05-15 01:46:56"
---
# How do I send HTTP requests in JSON format in ArkTS?

In the HTTP message header, **Content-Type** is used to specify the media type.

Set **Content-Type** to **application/json** so that the data in the HTTP request is transmitted in JSON format. The code snippet is as follows:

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

**Reference**

[request](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-http#request)
