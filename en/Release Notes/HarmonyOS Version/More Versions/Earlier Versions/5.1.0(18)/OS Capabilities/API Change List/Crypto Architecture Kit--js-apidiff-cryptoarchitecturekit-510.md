---
title: "Crypto Architecture Kit"
source: https://developer.huawei.com/consumer/en/doc/doccenter-release-notes/js-apidiff-cryptoarchitecturekit-510
fileName: js-apidiff-cryptoarchitecturekit-510
lang: en
section: "Release Notes > HarmonyOS Version > More Versions > Earlier Versions > 5.1.0(18) > OS Capabilities > API Change List"
updated: "2026-09-14 03:12:12"
---
# Crypto Architecture Kit

| Change Type | Old Version | New Version | d.ts File |
| --- | --- | --- | --- |
| Error code added | Class Name: PriKey; API declaration: getAsyKeySpec(itemType: AsyKeySpecItem): bigint \| string \| number; Difference: NA | Class Name: PriKey; API declaration: getAsyKeySpec(itemType: AsyKeySpecItem): bigint \| string \| number; Difference: 801 | api/@ohos.security.cryptoFramework.d.ts |
| Error code added | Class Name: PubKey; API declaration: getAsyKeySpec(itemType: AsyKeySpecItem): bigint \| string \| number; Difference: NA | Class Name: PubKey; API declaration: getAsyKeySpec(itemType: AsyKeySpecItem): bigint \| string \| number; Difference: 801 | api/@ohos.security.cryptoFramework.d.ts |
| Error code added | Class Name: Mac; API declaration: init(key: SymKey, callback: AsyncCallback<void>): void; Difference: NA | Class Name: Mac; API declaration: init(key: SymKey, callback: AsyncCallback<void>): void; Difference: 17620001 | api/@ohos.security.cryptoFramework.d.ts |
| Error code added | Class Name: Mac; API declaration: init(key: SymKey): Promise<void>; Difference: NA | Class Name: Mac; API declaration: init(key: SymKey): Promise<void>; Difference: 17620001 | api/@ohos.security.cryptoFramework.d.ts |
| Error code added | Class Name: Mac; API declaration: initSync(key: SymKey): void; Difference: NA | Class Name: Mac; API declaration: initSync(key: SymKey): void; Difference: 17620001 | api/@ohos.security.cryptoFramework.d.ts |
| Error code added | Class Name: Mac; API declaration: update(input: DataBlob, callback: AsyncCallback<void>): void; Difference: NA | Class Name: Mac; API declaration: update(input: DataBlob, callback: AsyncCallback<void>): void; Difference: 17620001 | api/@ohos.security.cryptoFramework.d.ts |
| Error code added | Class Name: Mac; API declaration: update(input: DataBlob): Promise<void>; Difference: NA | Class Name: Mac; API declaration: update(input: DataBlob): Promise<void>; Difference: 17620001 | api/@ohos.security.cryptoFramework.d.ts |
| Error code added | Class Name: Mac; API declaration: updateSync(input: DataBlob): void; Difference: NA | Class Name: Mac; API declaration: updateSync(input: DataBlob): void; Difference: 17620001 | api/@ohos.security.cryptoFramework.d.ts |
| Error code added | Class Name: Md; API declaration: update(input: DataBlob, callback: AsyncCallback<void>): void; Difference: NA | Class Name: Md; API declaration: update(input: DataBlob, callback: AsyncCallback<void>): void; Difference: 17620001 | api/@ohos.security.cryptoFramework.d.ts |
| Error code added | Class Name: Md; API declaration: update(input: DataBlob): Promise<void>; Difference: NA | Class Name: Md; API declaration: update(input: DataBlob): Promise<void>; Difference: 17620001 | api/@ohos.security.cryptoFramework.d.ts |
| Error code added | Class Name: Md; API declaration: updateSync(input: DataBlob): void; Difference: NA | Class Name: Md; API declaration: updateSync(input: DataBlob): void; Difference: 17620001 | api/@ohos.security.cryptoFramework.d.ts |
| API added | NA | Class Name: cryptoFramework; API declaration: function createMac(macSpec: MacSpec): Mac; Difference: function createMac(macSpec: MacSpec): Mac; | api/@ohos.security.cryptoFramework.d.ts |
| API added | NA | Class Name: cryptoFramework; API declaration: interface KeyEncodingConfig Difference: interface KeyEncodingConfig | api/@ohos.security.cryptoFramework.d.ts |
| API added | NA | Class Name: KeyEncodingConfig; API declaration: password: string; Difference: password: string; | api/@ohos.security.cryptoFramework.d.ts |
| API added | NA | Class Name: KeyEncodingConfig; API declaration: cipherName: string; Difference: cipherName: string; | api/@ohos.security.cryptoFramework.d.ts |
| API added | NA | Class Name: cryptoFramework; API declaration: interface MacSpec Difference: interface MacSpec | api/@ohos.security.cryptoFramework.d.ts |
| API added | NA | Class Name: MacSpec; API declaration: algName: string; Difference: algName: string; | api/@ohos.security.cryptoFramework.d.ts |
| API added | NA | Class Name: cryptoFramework; API declaration: interface HmacSpec Difference: interface HmacSpec | api/@ohos.security.cryptoFramework.d.ts |
| API added | NA | Class Name: HmacSpec; API declaration: mdName: string; Difference: mdName: string; | api/@ohos.security.cryptoFramework.d.ts |
| API added | NA | Class Name: cryptoFramework; API declaration: interface CmacSpec Difference: interface CmacSpec | api/@ohos.security.cryptoFramework.d.ts |
| API added | NA | Class Name: CmacSpec; API declaration: cipherName: string; Difference: cipherName: string; | api/@ohos.security.cryptoFramework.d.ts |
| API added | NA | Class Name: cryptoFramework; API declaration: interface ScryptSpec Difference: interface ScryptSpec | api/@ohos.security.cryptoFramework.d.ts |
| API added | NA | Class Name: ScryptSpec; API declaration: passphrase: string \| Uint8Array; Difference: passphrase: string \| Uint8Array; | api/@ohos.security.cryptoFramework.d.ts |
| API added | NA | Class Name: ScryptSpec; API declaration: salt: Uint8Array; Difference: salt: Uint8Array; | api/@ohos.security.cryptoFramework.d.ts |
| API added | NA | Class Name: ScryptSpec; API declaration: n: number; Difference: n: number; | api/@ohos.security.cryptoFramework.d.ts |
| API added | NA | Class Name: ScryptSpec; API declaration: r: number; Difference: r: number; | api/@ohos.security.cryptoFramework.d.ts |
| API added | NA | Class Name: ScryptSpec; API declaration: p: number; Difference: p: number; | api/@ohos.security.cryptoFramework.d.ts |
| API added | NA | Class Name: ScryptSpec; API declaration: maxMemory: number; Difference: maxMemory: number; | api/@ohos.security.cryptoFramework.d.ts |
| API added | NA | Class Name: ScryptSpec; API declaration: keySize: number; Difference: keySize: number; | api/@ohos.security.cryptoFramework.d.ts |
| Added an overload method whose parameter types overlap with (or are subsets of) the existing method's parameter types to an API | Class Name: PriKey; API declaration: getEncodedPem(format: string): string; Difference: getEncodedPem(format: string): string; | Class Name: PriKey; API declaration: getEncodedPem(format: string, config: KeyEncodingConfig): string; Difference: getEncodedPem(format: string, config: KeyEncodingConfig): string; | api/@ohos.security.cryptoFramework.d.ts |
| Added an overload method whose parameter types overlap with (or are subsets of) the existing method's parameter types to an API | Class Name: AsyKeyGenerator; API declaration: convertPemKey(pubKey: string \| null, priKey: string \| null): Promise<KeyPair>; Difference: convertPemKey(pubKey: string \| null, priKey: string \| null): Promise<KeyPair>; | Class Name: AsyKeyGenerator; API declaration: convertPemKey(pubKey: string \| null, priKey: string \| null, password: string): Promise<KeyPair>; Difference: convertPemKey(pubKey: string \| null, priKey: string \| null, password: string): Promise<KeyPair>; | api/@ohos.security.cryptoFramework.d.ts |
| Added an overload method whose parameter types overlap with (or are subsets of) the existing method's parameter types to an API | Class Name: AsyKeyGenerator; API declaration: convertPemKeySync(pubKey: string \| null, priKey: string \| null): KeyPair; Difference: convertPemKeySync(pubKey: string \| null, priKey: string \| null): KeyPair; | Class Name: AsyKeyGenerator; API declaration: convertPemKeySync(pubKey: string \| null, priKey: string \| null, password: string): KeyPair; Difference: convertPemKeySync(pubKey: string \| null, priKey: string \| null, password: string): KeyPair; | api/@ohos.security.cryptoFramework.d.ts |
