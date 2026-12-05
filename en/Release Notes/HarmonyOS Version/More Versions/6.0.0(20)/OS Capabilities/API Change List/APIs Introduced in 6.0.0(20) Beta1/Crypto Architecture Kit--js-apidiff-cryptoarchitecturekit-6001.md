---
title: "Crypto Architecture Kit"
source: https://developer.huawei.com/consumer/en/doc/doccenter-release-notes/js-apidiff-cryptoarchitecturekit-6001
fileName: js-apidiff-cryptoarchitecturekit-6001
lang: en
section: "Release Notes > HarmonyOS Version > More Versions > 6.0.0(20) > OS Capabilities > API Change List > APIs Introduced in 6.0.0(20) Beta1"
updated: "2026-09-14 03:12:11"
---
# Crypto Architecture Kit

| Change Type | Old Version | New Version | d.ts File |
| --- | --- | --- | --- |
| API added | NA | Class Name: Result; API declaration: ERR_PARAMETER_CHECK_FAILED = 17620003 Difference: ERR_PARAMETER_CHECK_FAILED = 17620003 | api/@ohos.security.cryptoFramework.d.ts |
| API added | NA | Class Name: cryptoFramework; API declaration: interface EccSignatureSpec Difference: interface EccSignatureSpec | api/@ohos.security.cryptoFramework.d.ts |
| API added | NA | Class Name: EccSignatureSpec; API declaration: r: bigint; Difference: r: bigint; | api/@ohos.security.cryptoFramework.d.ts |
| API added | NA | Class Name: EccSignatureSpec; API declaration: s: bigint; Difference: s: bigint; | api/@ohos.security.cryptoFramework.d.ts |
| API added | NA | Class Name: cryptoFramework; API declaration: class SignatureUtils Difference: class SignatureUtils | api/@ohos.security.cryptoFramework.d.ts |
| API added | NA | Class Name: SignatureUtils; API declaration: static genEccSignatureSpec(data: Uint8Array): EccSignatureSpec; Difference: static genEccSignatureSpec(data: Uint8Array): EccSignatureSpec; | api/@ohos.security.cryptoFramework.d.ts |
| API added | NA | Class Name: SignatureUtils; API declaration: static genEccSignature(spec: EccSignatureSpec): Uint8Array; Difference: static genEccSignature(spec: EccSignatureSpec): Uint8Array; | api/@ohos.security.cryptoFramework.d.ts |
