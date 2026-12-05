---
title: "Crypto Architecture Kit"
source: https://developer.huawei.com/consumer/en/doc/doccenter-release-notes/js-apidiff-cryptoarchitecturekit-7002
fileName: js-apidiff-cryptoarchitecturekit-7002
lang: en
section: "Release Notes > HarmonyOS Version > Latest Version (26.0.0) > 26.0.0 > OS Capabilities > API Change List > APIs Introduced in 26.0.0 Beta2"
updated: "2026-09-14 03:12:05"
---
# Crypto Architecture Kit

| Change Type | Old Version | New Version | d.ts File |
| --- | --- | --- | --- |
| Error code added | Class Name：PubKey； API declaration：getEncodedDer(format: string): DataBlob; Difference：NA | Class Name：PubKey； API declaration：getEncodedDer(format: string): DataBlob; Difference：17620003 | api/@ohos.security.cryptoFramework.d.ts |
| Error code added | Class Name：Sign； API declaration：setSignSpec(itemType: SignSpecItem, itemValue: number \| Uint8Array): void; Difference：NA | Class Name：Sign； API declaration：setSignSpec(itemType: SignSpecItem, itemValue: number \| Uint8Array): void; Difference：17620002,17620003,17620004 | api/@ohos.security.cryptoFramework.d.ts |
| Error code added | Class Name：Verify； API declaration：setVerifySpec(itemType: SignSpecItem, itemValue: number \| Uint8Array): void; Difference：NA | Class Name：Verify； API declaration：setVerifySpec(itemType: SignSpecItem, itemValue: number \| Uint8Array): void; Difference：17620002,17620003,17620004 | api/@ohos.security.cryptoFramework.d.ts |
| API added | NA | Class Name：SignSpecItem； API declaration：ML_DSA_DETERMINISTIC_BOOL = 106 Difference：ML_DSA_DETERMINISTIC_BOOL = 106 | api/@ohos.security.cryptoFramework.d.ts |
| API added | NA | Class Name：SignSpecItem； API declaration：ML_DSA_MU_BOOL = 107 Difference：ML_DSA_MU_BOOL = 107 | api/@ohos.security.cryptoFramework.d.ts |
| API added | NA | Class Name：SignSpecItem； API declaration：ML_DSA_CONTEXT_UINT8ARR = 108 Difference：ML_DSA_CONTEXT_UINT8ARR = 108 | api/@ohos.security.cryptoFramework.d.ts |
| API added | NA | Class Name：AsyKeyDataItem； API declaration：ML_DSA_PRIVATE_SEED = 0 Difference：ML_DSA_PRIVATE_SEED = 0 | api/@ohos.security.cryptoFramework.d.ts |
| API added | NA | Class Name：AsyKeyDataItem； API declaration：ML_DSA_PRIVATE_RAW = 1 Difference：ML_DSA_PRIVATE_RAW = 1 | api/@ohos.security.cryptoFramework.d.ts |
| API added | NA | Class Name：AsyKeyDataItem； API declaration：ML_DSA_PUBLIC_RAW = 2 Difference：ML_DSA_PUBLIC_RAW = 2 | api/@ohos.security.cryptoFramework.d.ts |
| API added | NA | Class Name：AsyKeyDataItem； API declaration：ML_KEM_PRIVATE_SEED = 3 Difference：ML_KEM_PRIVATE_SEED = 3 | api/@ohos.security.cryptoFramework.d.ts |
| API added | NA | Class Name：AsyKeyDataItem； API declaration：ML_KEM_PRIVATE_RAW = 4 Difference：ML_KEM_PRIVATE_RAW = 4 | api/@ohos.security.cryptoFramework.d.ts |
| API added | NA | Class Name：AsyKeyDataItem； API declaration：ML_KEM_PUBLIC_RAW = 5 Difference：ML_KEM_PUBLIC_RAW = 5 | api/@ohos.security.cryptoFramework.d.ts |
| API added | NA | Class Name：cryptoFramework； API declaration：enum KemAlgNameId Difference：enum KemAlgNameId | api/@ohos.security.cryptoFramework.d.ts |
| API added | NA | Class Name：KemAlgNameId； API declaration：ML_KEM_512 = 0 Difference：ML_KEM_512 = 0 | api/@ohos.security.cryptoFramework.d.ts |
| API added | NA | Class Name：KemAlgNameId； API declaration：ML_KEM_768 = 1 Difference：ML_KEM_768 = 1 | api/@ohos.security.cryptoFramework.d.ts |
| API added | NA | Class Name：KemAlgNameId； API declaration：ML_KEM_1024 = 2 Difference：ML_KEM_1024 = 2 | api/@ohos.security.cryptoFramework.d.ts |
| API added | NA | Class Name：cryptoFramework； API declaration：interface KemEncapResult Difference：interface KemEncapResult | api/@ohos.security.cryptoFramework.d.ts |
| API added | NA | Class Name：KemEncapResult； API declaration：sharedSecret: Uint8Array; Difference：sharedSecret: Uint8Array; | api/@ohos.security.cryptoFramework.d.ts |
| API added | NA | Class Name：KemEncapResult； API declaration：wrappedKey: Uint8Array; Difference：wrappedKey: Uint8Array; | api/@ohos.security.cryptoFramework.d.ts |
| API added | NA | Class Name：cryptoFramework； API declaration：interface Kem Difference：interface Kem | api/@ohos.security.cryptoFramework.d.ts |
| API added | NA | Class Name：Kem； API declaration：encapsulate(pubKey: PubKey, ikme: Uint8Array \| null): Promise<KemEncapResult>; Difference：encapsulate(pubKey: PubKey, ikme: Uint8Array \| null): Promise<KemEncapResult>; | api/@ohos.security.cryptoFramework.d.ts |
| API added | NA | Class Name：Kem； API declaration：encapsulateSync(pubKey: PubKey, ikme: Uint8Array \| null): KemEncapResult; Difference：encapsulateSync(pubKey: PubKey, ikme: Uint8Array \| null): KemEncapResult; | api/@ohos.security.cryptoFramework.d.ts |
| API added | NA | Class Name：Kem； API declaration：decapsulate(priKey: PriKey, wrappedKey: Uint8Array): Promise<Uint8Array>; Difference：decapsulate(priKey: PriKey, wrappedKey: Uint8Array): Promise<Uint8Array>; | api/@ohos.security.cryptoFramework.d.ts |
| API added | NA | Class Name：Kem； API declaration：decapsulateSync(priKey: PriKey, wrappedKey: Uint8Array): Uint8Array; Difference：decapsulateSync(priKey: PriKey, wrappedKey: Uint8Array): Uint8Array; | api/@ohos.security.cryptoFramework.d.ts |
| API added | NA | Class Name：cryptoFramework； API declaration：function createKem(algNameId: KemAlgNameId): Kem; Difference：function createKem(algNameId: KemAlgNameId): Kem; | api/@ohos.security.cryptoFramework.d.ts |
| Added an overload method whose parameter types overlap with (or are subsets of) the existing method's parameter types to an API | Class Name：Sign； API declaration：setSignSpec(itemType: SignSpecItem, itemValue: number \| Uint8Array): void; Difference：setSignSpec(itemType: SignSpecItem, itemValue: number \| Uint8Array): void; | Class Name：Sign； API declaration：setSignSpec(itemType: SignSpecItem, itemValue: number \| Uint8Array \| boolean): void; Difference：setSignSpec(itemType: SignSpecItem, itemValue: number \| Uint8Array \| boolean): void; | api/@ohos.security.cryptoFramework.d.ts |
| Added an overload method whose parameter types overlap with (or are subsets of) the existing method's parameter types to an API | Class Name：Verify； API declaration：setVerifySpec(itemType: SignSpecItem, itemValue: number \| Uint8Array): void; Difference：setVerifySpec(itemType: SignSpecItem, itemValue: number \| Uint8Array): void; | Class Name：Verify； API declaration：setVerifySpec(itemType: SignSpecItem, itemValue: number \| Uint8Array \| boolean): void; Difference：setVerifySpec(itemType: SignSpecItem, itemValue: number \| Uint8Array \| boolean): void; | api/@ohos.security.cryptoFramework.d.ts |
