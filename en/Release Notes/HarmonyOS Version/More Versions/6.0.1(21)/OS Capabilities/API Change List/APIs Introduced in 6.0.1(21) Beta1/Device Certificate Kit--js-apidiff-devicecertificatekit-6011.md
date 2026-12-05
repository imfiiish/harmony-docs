---
title: "Device Certificate Kit"
source: https://developer.huawei.com/consumer/en/doc/doccenter-release-notes/js-apidiff-devicecertificatekit-6011
fileName: js-apidiff-devicecertificatekit-6011
lang: en
section: "Release Notes > HarmonyOS Version > More Versions > 6.0.1(21) > OS Capabilities > API Change List > APIs Introduced in 6.0.1(21) Beta1"
updated: "2026-09-14 03:12:11"
---
# Device Certificate Kit

| Change Type | Old Version | New Version | d.ts File |
| --- | --- | --- | --- |
| API added | NA | Class Name: cert; API declaration: function parsePkcs12(data: Uint8Array, password: string): Promise<Pkcs12Data>; Difference: function parsePkcs12(data: Uint8Array, password: string): Promise<Pkcs12Data>; | api/@ohos.security.cert.d.ts |
| API added | NA | Class Name: cert; API declaration: enum PbesEncryptionAlgorithm Difference: enum PbesEncryptionAlgorithm | api/@ohos.security.cert.d.ts |
| API added | NA | Class Name: PbesEncryptionAlgorithm; API declaration: AES_128_CBC = 0 Difference: AES_128_CBC = 0 | api/@ohos.security.cert.d.ts |
| API added | NA | Class Name: PbesEncryptionAlgorithm; API declaration: AES_192_CBC = 1 Difference: AES_192_CBC = 1 | api/@ohos.security.cert.d.ts |
| API added | NA | Class Name: PbesEncryptionAlgorithm; API declaration: AES_256_CBC = 2 Difference: AES_256_CBC = 2 | api/@ohos.security.cert.d.ts |
| API added | NA | Class Name: cert; API declaration: interface PbesParams Difference: interface PbesParams | api/@ohos.security.cert.d.ts |
| API added | NA | Class Name: PbesParams; API declaration: saltLen?: number; Difference: saltLen?: number; | api/@ohos.security.cert.d.ts |
| API added | NA | Class Name: PbesParams; API declaration: iterations?: number; Difference: iterations?: number; | api/@ohos.security.cert.d.ts |
| API added | NA | Class Name: PbesParams; API declaration: encryptionAlgorithm?: PbesEncryptionAlgorithm; Difference: encryptionAlgorithm?: PbesEncryptionAlgorithm; | api/@ohos.security.cert.d.ts |
| API added | NA | Class Name: cert; API declaration: enum Pkcs12MacDigestAlgorithm Difference: enum Pkcs12MacDigestAlgorithm | api/@ohos.security.cert.d.ts |
| API added | NA | Class Name: Pkcs12MacDigestAlgorithm; API declaration: SHA256 = 0 Difference: SHA256 = 0 | api/@ohos.security.cert.d.ts |
| API added | NA | Class Name: Pkcs12MacDigestAlgorithm; API declaration: SHA384 = 1 Difference: SHA384 = 1 | api/@ohos.security.cert.d.ts |
| API added | NA | Class Name: Pkcs12MacDigestAlgorithm; API declaration: SHA512 = 2 Difference: SHA512 = 2 | api/@ohos.security.cert.d.ts |
| API added | NA | Class Name: cert; API declaration: interface Pkcs12CreationConfig Difference: interface Pkcs12CreationConfig | api/@ohos.security.cert.d.ts |
| API added | NA | Class Name: Pkcs12CreationConfig; API declaration: password: string; Difference: password: string; | api/@ohos.security.cert.d.ts |
| API added | NA | Class Name: Pkcs12CreationConfig; API declaration: keyEncParams?: PbesParams; Difference: keyEncParams?: PbesParams; | api/@ohos.security.cert.d.ts |
| API added | NA | Class Name: Pkcs12CreationConfig; API declaration: encryptCert?: boolean; Difference: encryptCert?: boolean; | api/@ohos.security.cert.d.ts |
| API added | NA | Class Name: Pkcs12CreationConfig; API declaration: certEncParams?: PbesParams; Difference: certEncParams?: PbesParams; | api/@ohos.security.cert.d.ts |
| API added | NA | Class Name: Pkcs12CreationConfig; API declaration: macSaltLen?: number; Difference: macSaltLen?: number; | api/@ohos.security.cert.d.ts |
| API added | NA | Class Name: Pkcs12CreationConfig; API declaration: macIterations?: number; Difference: macIterations?: number; | api/@ohos.security.cert.d.ts |
| API added | NA | Class Name: Pkcs12CreationConfig; API declaration: macDigestAlgorithm?: Pkcs12MacDigestAlgorithm; Difference: macDigestAlgorithm?: Pkcs12MacDigestAlgorithm; | api/@ohos.security.cert.d.ts |
| API added | NA | Class Name: cert; API declaration: function createPkcs12Sync(data: Pkcs12Data, config: Pkcs12CreationConfig): Uint8Array; Difference: function createPkcs12Sync(data: Pkcs12Data, config: Pkcs12CreationConfig): Uint8Array; | api/@ohos.security.cert.d.ts |
| API added | NA | Class Name: cert; API declaration: function createPkcs12(data: Pkcs12Data, config: Pkcs12CreationConfig): Promise<Uint8Array>; Difference: function createPkcs12(data: Pkcs12Data, config: Pkcs12CreationConfig): Promise<Uint8Array>; | api/@ohos.security.cert.d.ts |
