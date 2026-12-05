---
title: "编译报错“java.io.IOException: DerValue.getOID, not an OID 49”"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-tools-faq/faqs-compiling-and-building-115
fileName: faqs-compiling-and-building-115
lang: cn
section: "问题处理与运维 > 工具问题 > DevEco Studio > 编译构建"
updated: "2026-10-27 03:15:10"
---
# 编译报错“java.io.IOException: DerValue.getOID, not an OID 49”

**问题现象**

编译构建时出现错误：java.io.IOException: DerValue.getOID, not an OID 49。

```
hap-sign-tool: error: ACCESS_ERROR, code: 109. Details: java.io.IOException: DerValue.getOID, not an OID 49 Detail: Please check the message from tools
```

**报错原因**

证书文件解析失败，找不到OID。

**场景**

1. 证书遭篡改。
2. appCertPath参数传入了非证书文件。

**解决方案**

检查证书文件的正确性。
