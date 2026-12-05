---
title: "Crypto Architecture Kit"
source: https://developer.huawei.com/consumer/en/doc/doccenter-release-notes/js-apidiff-cryptoarchitecturekit-6021
fileName: js-apidiff-cryptoarchitecturekit-6021
lang: en
section: "Release Notes > HarmonyOS Version > More Versions > 6.0.2(22) > OS Capabilities > API Change List"
updated: "2026-09-14 03:12:08"
---
# Crypto Architecture Kit

| Change Type | Old Version | New Version | d.ts File |
| --- | --- | --- | --- |
| Error code added | Class Name: Cipher; API declaration: init(opMode: CryptoMode, key: Key, params: ParamsSpec, callback: AsyncCallback<void>): void; Difference: NA | Class Name: Cipher; API declaration: init(opMode: CryptoMode, key: Key, params: ParamsSpec, callback: AsyncCallback<void>): void; Difference: 17620003 | api/@ohos.security.cryptoFramework.d.ts |
| Error code added | Class Name: Cipher; API declaration: init(opMode: CryptoMode, key: Key, params: ParamsSpec \| null, callback: AsyncCallback<void>): void; Difference: NA | Class Name: Cipher; API declaration: init(opMode: CryptoMode, key: Key, params: ParamsSpec \| null, callback: AsyncCallback<void>): void; Difference: 17620003 | api/@ohos.security.cryptoFramework.d.ts |
| Error code added | Class Name: Cipher; API declaration: init(opMode: CryptoMode, key: Key, params: ParamsSpec): Promise<void>; Difference: NA | Class Name: Cipher; API declaration: init(opMode: CryptoMode, key: Key, params: ParamsSpec): Promise<void>; Difference: 17620003 | api/@ohos.security.cryptoFramework.d.ts |
| Error code added | Class Name: Cipher; API declaration: init(opMode: CryptoMode, key: Key, params: ParamsSpec \| null): Promise<void>; Difference: NA | Class Name: Cipher; API declaration: init(opMode: CryptoMode, key: Key, params: ParamsSpec \| null): Promise<void>; Difference: 17620003 | api/@ohos.security.cryptoFramework.d.ts |
| Error code added | Class Name: Cipher; API declaration: initSync(opMode: CryptoMode, key: Key, params: ParamsSpec \| null): void; Difference: NA | Class Name: Cipher; API declaration: initSync(opMode: CryptoMode, key: Key, params: ParamsSpec \| null): void; Difference: 17620003 | api/@ohos.security.cryptoFramework.d.ts |
| Error code added | Class Name: Cipher; API declaration: update(data: DataBlob, callback: AsyncCallback<DataBlob>): void; Difference: NA | Class Name: Cipher; API declaration: update(data: DataBlob, callback: AsyncCallback<DataBlob>): void; Difference: 17620003 | api/@ohos.security.cryptoFramework.d.ts |
| Error code added | Class Name: Cipher; API declaration: update(data: DataBlob): Promise<DataBlob>; Difference: NA | Class Name: Cipher; API declaration: update(data: DataBlob): Promise<DataBlob>; Difference: 17620003 | api/@ohos.security.cryptoFramework.d.ts |
| Error code added | Class Name: Cipher; API declaration: updateSync(data: DataBlob): DataBlob; Difference: NA | Class Name: Cipher; API declaration: updateSync(data: DataBlob): DataBlob; Difference: 17620003 | api/@ohos.security.cryptoFramework.d.ts |
| Error code added | Class Name: Cipher; API declaration: doFinal(data: DataBlob, callback: AsyncCallback<DataBlob>): void; Difference: NA | Class Name: Cipher; API declaration: doFinal(data: DataBlob, callback: AsyncCallback<DataBlob>): void; Difference: 17620003 | api/@ohos.security.cryptoFramework.d.ts |
| Error code added | Class Name: Cipher; API declaration: doFinal(data: DataBlob \| null, callback: AsyncCallback<DataBlob>): void; Difference: NA | Class Name: Cipher; API declaration: doFinal(data: DataBlob \| null, callback: AsyncCallback<DataBlob>): void; Difference: 17620003 | api/@ohos.security.cryptoFramework.d.ts |
| Error code added | Class Name: Cipher; API declaration: doFinal(data: DataBlob): Promise<DataBlob>; Difference: NA | Class Name: Cipher; API declaration: doFinal(data: DataBlob): Promise<DataBlob>; Difference: 17620003 | api/@ohos.security.cryptoFramework.d.ts |
| Error code added | Class Name: Cipher; API declaration: doFinal(data: DataBlob \| null): Promise<DataBlob>; Difference: NA | Class Name: Cipher; API declaration: doFinal(data: DataBlob \| null): Promise<DataBlob>; Difference: 17620003 | api/@ohos.security.cryptoFramework.d.ts |
| Error code added | Class Name: Cipher; API declaration: doFinalSync(data: DataBlob \| null): DataBlob; Difference: NA | Class Name: Cipher; API declaration: doFinalSync(data: DataBlob \| null): DataBlob; Difference: 17620003 | api/@ohos.security.cryptoFramework.d.ts |
| Error code added | Class Name: Cipher; API declaration: setCipherSpec(itemType: CipherSpecItem, itemValue: Uint8Array): void; Difference: NA | Class Name: Cipher; API declaration: setCipherSpec(itemType: CipherSpecItem, itemValue: Uint8Array): void; Difference: 17620003 | api/@ohos.security.cryptoFramework.d.ts |
| Error code added | Class Name: Cipher; API declaration: getCipherSpec(itemType: CipherSpecItem): string \| Uint8Array; Difference: NA | Class Name: Cipher; API declaration: getCipherSpec(itemType: CipherSpecItem): string \| Uint8Array; Difference: 17620003 | api/@ohos.security.cryptoFramework.d.ts |
| Error code added | Class Name: Kdf; API declaration: generateSecret(params: KdfSpec, callback: AsyncCallback<DataBlob>): void; Difference: NA | Class Name: Kdf; API declaration: generateSecret(params: KdfSpec, callback: AsyncCallback<DataBlob>): void; Difference: 17620003 | api/@ohos.security.cryptoFramework.d.ts |
| Error code added | Class Name: Kdf; API declaration: generateSecret(params: KdfSpec): Promise<DataBlob>; Difference: NA | Class Name: Kdf; API declaration: generateSecret(params: KdfSpec): Promise<DataBlob>; Difference: 17620003 | api/@ohos.security.cryptoFramework.d.ts |
| Error code added | Class Name: Kdf; API declaration: generateSecretSync(params: KdfSpec): DataBlob; Difference: NA | Class Name: Kdf; API declaration: generateSecretSync(params: KdfSpec): DataBlob; Difference: 17620003 | api/@ohos.security.cryptoFramework.d.ts |
| API added | NA | Class Name: cryptoFramework; API declaration: interface Poly1305ParamsSpec Difference: interface Poly1305ParamsSpec | api/@ohos.security.cryptoFramework.d.ts |
| API added | NA | Class Name: Poly1305ParamsSpec; API declaration: iv: DataBlob; Difference: iv: DataBlob; | api/@ohos.security.cryptoFramework.d.ts |
| API added | NA | Class Name: Poly1305ParamsSpec; API declaration: aad: DataBlob; Difference: aad: DataBlob; | api/@ohos.security.cryptoFramework.d.ts |
| API added | NA | Class Name: Poly1305ParamsSpec; API declaration: authTag: DataBlob; Difference: authTag: DataBlob; | api/@ohos.security.cryptoFramework.d.ts |
| API added | NA | Class Name: cryptoFramework; API declaration: interface X963KdfSpec Difference: interface X963KdfSpec | api/@ohos.security.cryptoFramework.d.ts |
| API added | NA | Class Name: X963KdfSpec; API declaration: key: string \| Uint8Array; Difference: key: string \| Uint8Array; | api/@ohos.security.cryptoFramework.d.ts |
| API added | NA | Class Name: X963KdfSpec; API declaration: info: Uint8Array; Difference: info: Uint8Array; | api/@ohos.security.cryptoFramework.d.ts |
| API added | NA | Class Name: X963KdfSpec; API declaration: keySize: number; Difference: keySize: number; | api/@ohos.security.cryptoFramework.d.ts |
