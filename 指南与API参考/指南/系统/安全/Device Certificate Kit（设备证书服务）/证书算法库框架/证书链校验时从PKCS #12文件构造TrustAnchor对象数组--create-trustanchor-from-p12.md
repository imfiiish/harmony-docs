---
title: "证书链校验时从PKCS #12文件构造TrustAnchor对象数组"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/create-trustanchor-from-p12
fileName: create-trustanchor-from-p12
lang: cn
section: "指南与API参考 > 指南 > 系统 > 安全 > Device Certificate Kit（设备证书服务） > 证书算法库框架"
updated: "2026-11-30 07:14:44"
---
# 证书链校验时从PKCS #12文件构造TrustAnchor对象数组

证书链校验时从PKCS #12文件构造TrustAnchor对象数组。

#### 开发步骤

1. 导入[证书模块](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-cert)。
2. 基于现有的PKCS #12文件数据，调用[cert.createTrustAnchorsWithKeyStore](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-cert#certcreatetrustanchorswithkeystore12)创建[X509TrustAnchor](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-cert#x509trustanchor11)数组对象，并返回结果。

```
import { cert } from '@kit.DeviceCertificateKit';
import { BusinessError } from '@kit.BasicServicesKit';

async function test() {
  // ...
  try {
    let data = await cert.createTrustAnchorsWithKeyStore(p12Data, '123456');
    console.info('createTrustAnchorsWithKeyStore result: success, the num of result is :' + data.length);
  } catch (error) {
    let e: BusinessError = error as BusinessError;
    console.error(`createTrustAnchorsWithKeyStore failed, errCode: ${e.code}, message: ${e.message}`);
    // ...
  }
}
```
