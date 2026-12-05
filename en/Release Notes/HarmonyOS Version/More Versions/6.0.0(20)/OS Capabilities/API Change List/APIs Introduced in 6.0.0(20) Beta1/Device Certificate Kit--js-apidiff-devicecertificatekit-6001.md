---
title: "Device Certificate Kit"
source: https://developer.huawei.com/consumer/en/doc/doccenter-release-notes/js-apidiff-devicecertificatekit-6001
fileName: js-apidiff-devicecertificatekit-6001
lang: en
section: "Release Notes > HarmonyOS Version > More Versions > 6.0.0(20) > OS Capabilities > API Change List > APIs Introduced in 6.0.0(20) Beta1"
updated: "2026-09-14 03:12:12"
---
# Device Certificate Kit

| Change Type | Old Version | New Version | d.ts File |
| --- | --- | --- | --- |
| Error code added | Class Name: certificateManager; API declaration: function getCertificateStorePath(property: CertStoreProperty): string; Difference: NA | Class Name: certificateManager; API declaration: function getCertificateStorePath(property: CertStoreProperty): string; Difference: 17500009 | api/@ohos.security.certManager.d.ts |
| API added | NA | Class Name: CertResult; API declaration: ERR_PARAMETER_CHECK_FAILED = 19020003 Difference: ERR_PARAMETER_CHECK_FAILED = 19020003 | api/@ohos.security.cert.d.ts |
| API added | NA | Class Name: CMErrorCode; API declaration: CM_ERROR_STORE_PATH_NOT_SUPPORTED = 17500009 Difference: CM_ERROR_STORE_PATH_NOT_SUPPORTED = 17500009 | api/@ohos.security.certManager.d.ts |
| API added | NA | Class Name: certificateManager; API declaration: export enum CertAlgorithm Difference: export enum CertAlgorithm | api/@ohos.security.certManager.d.ts |
| API added | NA | Class Name: CertAlgorithm; API declaration: INTERNATIONAL = 1 Difference: INTERNATIONAL = 1 | api/@ohos.security.certManager.d.ts |
| API added | NA | Class Name: CertAlgorithm; API declaration: SM = 2 Difference: SM = 2 | api/@ohos.security.certManager.d.ts |
| API added | NA | Class Name: certificateManagerDialog; API declaration: function openAuthorizeDialog(context: common.Context): Promise<string>; Difference: function openAuthorizeDialog(context: common.Context): Promise<string>; | api/@ohos.security.certManagerDialog.d.ts |
| Optional properties added to an API | Class Name: global; API declaration: Difference: NA | Class Name: CertStoreProperty; API declaration: certAlg?: CertAlgorithm; Difference: certAlg?: CertAlgorithm; | api/@ohos.security.certManager.d.ts |
| Added an overload method whose parameter types overlap with (or are subsets of) the existing method's parameter types to an API | Class Name: X509Cert; API declaration: getIssuerName(): DataBlob; Difference: getIssuerName(): DataBlob; | Class Name: X509Cert; API declaration: getIssuerName(encodingType: EncodingType): string; Difference: getIssuerName(encodingType: EncodingType): string; | api/@ohos.security.cert.d.ts |
| Added an overload method whose parameter types overlap with (or are subsets of) the existing method's parameter types to an API | Class Name: X509Cert; API declaration: toString(): string; Difference: toString(): string; | Class Name: X509Cert; API declaration: toString(encodingType: EncodingType): string; Difference: toString(encodingType: EncodingType): string; | api/@ohos.security.cert.d.ts |
| Added an overload method whose parameter types overlap with (or are subsets of) the existing method's parameter types to an API | Class Name: X509CRLEntry; API declaration: getCertIssuer(): DataBlob; Difference: getCertIssuer(): DataBlob; | Class Name: X509CRLEntry; API declaration: getCertIssuer(encodingType: EncodingType): string; Difference: getCertIssuer(encodingType: EncodingType): string; | api/@ohos.security.cert.d.ts |
| Added an overload method whose parameter types overlap with (or are subsets of) the existing method's parameter types to an API | Class Name: X509CRL; API declaration: getIssuerName(): DataBlob; Difference: getIssuerName(): DataBlob; | Class Name: X509CRL; API declaration: getIssuerName(encodingType: EncodingType): string; Difference: getIssuerName(encodingType: EncodingType): string; | api/@ohos.security.cert.d.ts |
| Added an overload method whose parameter types overlap with (or are subsets of) the existing method's parameter types to an API | Class Name: X509CRL; API declaration: toString(): string; Difference: toString(): string; | Class Name: X509CRL; API declaration: toString(encodingType: EncodingType): string; Difference: toString(encodingType: EncodingType): string; | api/@ohos.security.cert.d.ts |
| Added an overload method whose parameter types overlap with (or are subsets of) the existing method's parameter types to an API | Class Name: X500DistinguishedName; API declaration: getName(): string; Difference: getName(): string; | Class Name: X500DistinguishedName; API declaration: getName(encodingType: EncodingType): string; Difference: getName(encodingType: EncodingType): string; | api/@ohos.security.cert.d.ts |
