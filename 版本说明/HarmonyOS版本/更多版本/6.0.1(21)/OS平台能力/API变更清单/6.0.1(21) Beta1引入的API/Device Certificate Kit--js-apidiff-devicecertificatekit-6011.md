---
title: "Device Certificate Kit"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-release-notes/js-apidiff-devicecertificatekit-6011
fileName: js-apidiff-devicecertificatekit-6011
lang: cn
section: "版本说明 > HarmonyOS版本 > 更多版本 > 6.0.1(21) > OS平台能力 > API变更清单 > 6.0.1(21) Beta1引入的API"
updated: "2026-11-30 09:44:19"
---
# Device Certificate Kit

| 操作 | 旧版本 | 新版本 | d.ts文件 |
| --- | --- | --- | --- |
| 新增API | NA | 类名：cert； API声明：function parsePkcs12(data: Uint8Array, password: string): Promise<Pkcs12Data>; 差异内容：function parsePkcs12(data: Uint8Array, password: string): Promise<Pkcs12Data>; | api/@ohos.security.cert.d.ts |
| 新增API | NA | 类名：cert； API声明：enum PbesEncryptionAlgorithm 差异内容：enum PbesEncryptionAlgorithm | api/@ohos.security.cert.d.ts |
| 新增API | NA | 类名：PbesEncryptionAlgorithm； API声明：AES_128_CBC = 0 差异内容：AES_128_CBC = 0 | api/@ohos.security.cert.d.ts |
| 新增API | NA | 类名：PbesEncryptionAlgorithm； API声明：AES_192_CBC = 1 差异内容：AES_192_CBC = 1 | api/@ohos.security.cert.d.ts |
| 新增API | NA | 类名：PbesEncryptionAlgorithm； API声明：AES_256_CBC = 2 差异内容：AES_256_CBC = 2 | api/@ohos.security.cert.d.ts |
| 新增API | NA | 类名：cert； API声明：interface PbesParams 差异内容：interface PbesParams | api/@ohos.security.cert.d.ts |
| 新增API | NA | 类名：PbesParams； API声明：saltLen?: number; 差异内容：saltLen?: number; | api/@ohos.security.cert.d.ts |
| 新增API | NA | 类名：PbesParams； API声明：iterations?: number; 差异内容：iterations?: number; | api/@ohos.security.cert.d.ts |
| 新增API | NA | 类名：PbesParams； API声明：encryptionAlgorithm?: PbesEncryptionAlgorithm; 差异内容：encryptionAlgorithm?: PbesEncryptionAlgorithm; | api/@ohos.security.cert.d.ts |
| 新增API | NA | 类名：cert； API声明：enum Pkcs12MacDigestAlgorithm 差异内容：enum Pkcs12MacDigestAlgorithm | api/@ohos.security.cert.d.ts |
| 新增API | NA | 类名：Pkcs12MacDigestAlgorithm； API声明：SHA256 = 0 差异内容：SHA256 = 0 | api/@ohos.security.cert.d.ts |
| 新增API | NA | 类名：Pkcs12MacDigestAlgorithm； API声明：SHA384 = 1 差异内容：SHA384 = 1 | api/@ohos.security.cert.d.ts |
| 新增API | NA | 类名：Pkcs12MacDigestAlgorithm； API声明：SHA512 = 2 差异内容：SHA512 = 2 | api/@ohos.security.cert.d.ts |
| 新增API | NA | 类名：cert； API声明：interface Pkcs12CreationConfig 差异内容：interface Pkcs12CreationConfig | api/@ohos.security.cert.d.ts |
| 新增API | NA | 类名：Pkcs12CreationConfig； API声明：password: string; 差异内容：password: string; | api/@ohos.security.cert.d.ts |
| 新增API | NA | 类名：Pkcs12CreationConfig； API声明：keyEncParams?: PbesParams; 差异内容：keyEncParams?: PbesParams; | api/@ohos.security.cert.d.ts |
| 新增API | NA | 类名：Pkcs12CreationConfig； API声明：encryptCert?: boolean; 差异内容：encryptCert?: boolean; | api/@ohos.security.cert.d.ts |
| 新增API | NA | 类名：Pkcs12CreationConfig； API声明：certEncParams?: PbesParams; 差异内容：certEncParams?: PbesParams; | api/@ohos.security.cert.d.ts |
| 新增API | NA | 类名：Pkcs12CreationConfig； API声明：macSaltLen?: number; 差异内容：macSaltLen?: number; | api/@ohos.security.cert.d.ts |
| 新增API | NA | 类名：Pkcs12CreationConfig； API声明：macIterations?: number; 差异内容：macIterations?: number; | api/@ohos.security.cert.d.ts |
| 新增API | NA | 类名：Pkcs12CreationConfig； API声明：macDigestAlgorithm?: Pkcs12MacDigestAlgorithm; 差异内容：macDigestAlgorithm?: Pkcs12MacDigestAlgorithm; | api/@ohos.security.cert.d.ts |
| 新增API | NA | 类名：cert； API声明：function createPkcs12Sync(data: Pkcs12Data, config: Pkcs12CreationConfig): Uint8Array; 差异内容：function createPkcs12Sync(data: Pkcs12Data, config: Pkcs12CreationConfig): Uint8Array; | api/@ohos.security.cert.d.ts |
| 新增API | NA | 类名：cert； API声明：function createPkcs12(data: Pkcs12Data, config: Pkcs12CreationConfig): Promise<Uint8Array>; 差异内容：function createPkcs12(data: Pkcs12Data, config: Pkcs12CreationConfig): Promise<Uint8Array>; | api/@ohos.security.cert.d.ts |
