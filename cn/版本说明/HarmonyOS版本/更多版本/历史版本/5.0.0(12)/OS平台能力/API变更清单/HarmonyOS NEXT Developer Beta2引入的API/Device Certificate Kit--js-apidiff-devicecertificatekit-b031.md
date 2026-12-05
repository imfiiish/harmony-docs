---
title: "Device Certificate Kit"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-release-notes/js-apidiff-devicecertificatekit-b031
fileName: js-apidiff-devicecertificatekit-b031
lang: cn
section: "版本说明 > HarmonyOS版本 > 更多版本 > 历史版本 > 5.0.0(12) > OS平台能力 > API变更清单 > HarmonyOS NEXT Developer Beta2引入的API"
updated: "2026-11-30 09:44:37"
---
# Device Certificate Kit

| 操作 | 旧版本 | 新版本 | d.ts文件 |
| --- | --- | --- | --- |
| 错误码变更 | 类名：X509Cert； API声明：getSubjectName(): DataBlob; 差异内容：19020001,19020002,19030001 | 类名：X509Cert； API声明：getSubjectName(encodingType?: EncodingType): DataBlob; 差异内容：19020001,19020002,19030001,401 | api/@ohos.security.cert.d.ts |
| 函数变更 | 类名：X509Cert； API声明：getSubjectName(): DataBlob; 差异内容：NA | 类名：X509Cert； API声明：getSubjectName(encodingType?: EncodingType): DataBlob; 差异内容：encodingType?: EncodingType | api/@ohos.security.cert.d.ts |
| 新增API | NA | 类名：cert； API声明： enum EncodingType 差异内容： enum EncodingType | api/@ohos.security.cert.d.ts |
| 新增API | NA | 类名：EncodingType； API声明：ENCODING_UTF8 = 0 差异内容：ENCODING_UTF8 = 0 | api/@ohos.security.cert.d.ts |
