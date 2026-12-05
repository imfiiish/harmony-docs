---
title: "Device Certificate Kit"
source: https://developer.huawei.com/consumer/en/doc/doccenter-release-notes/js-apidiff-devicecertificatekit-510
fileName: js-apidiff-devicecertificatekit-510
lang: en
section: "Release Notes > HarmonyOS Version > More Versions > Earlier Versions > 5.1.0(18) > OS Capabilities > API Change List"
updated: "2026-09-14 03:12:12"
---
# Device Certificate Kit

| Change Type | Old Version | New Version | d.ts File |
| --- | --- | --- | --- |
| Error code added | Class Name: cert; API declaration: function createX509Cert(inStream: EncodingBlob, callback: AsyncCallback<X509Cert>): void; Difference: NA | Class Name: cert; API declaration: function createX509Cert(inStream: EncodingBlob, callback: AsyncCallback<X509Cert>): void; Difference: 19030001 | api/@ohos.security.cert.d.ts |
| Error code added | Class Name: cert; API declaration: function createX509Cert(inStream: EncodingBlob): Promise<X509Cert>; Difference: NA | Class Name: cert; API declaration: function createX509Cert(inStream: EncodingBlob): Promise<X509Cert>; Difference: 19030001 | api/@ohos.security.cert.d.ts |
| Error code added | Class Name: cert; API declaration: function createCertExtension(inStream: EncodingBlob, callback: AsyncCallback<CertExtension>): void; Difference: NA | Class Name: cert; API declaration: function createCertExtension(inStream: EncodingBlob, callback: AsyncCallback<CertExtension>): void; Difference: 19030001 | api/@ohos.security.cert.d.ts |
| Error code added | Class Name: cert; API declaration: function createCertExtension(inStream: EncodingBlob): Promise<CertExtension>; Difference: NA | Class Name: cert; API declaration: function createCertExtension(inStream: EncodingBlob): Promise<CertExtension>; Difference: 19030001 | api/@ohos.security.cert.d.ts |
| Error code added | Class Name: certificateManagerDialog; API declaration: function openInstallCertificateDialog(context: common.Context, certType: CertificateType, certScope: CertificateScope, cert: Uint8Array): Promise<string>; Difference: NA | Class Name: certificateManagerDialog; API declaration: function openInstallCertificateDialog(context: common.Context, certType: CertificateType, certScope: CertificateScope, cert: Uint8Array): Promise<string>; Difference: 29700005 | api/@ohos.security.certManagerDialog.d.ts |
| API added | NA | Class Name: CertResult; API declaration: ERR_MAYBE_WRONG_PASSWORD = 19030008 Difference: ERR_MAYBE_WRONG_PASSWORD = 19030008 | api/@ohos.security.cert.d.ts |
| API added | NA | Class Name: cert; API declaration: enum EncodingBaseFormat Difference: enum EncodingBaseFormat | api/@ohos.security.cert.d.ts |
| API added | NA | Class Name: EncodingBaseFormat; API declaration: PEM = 0 Difference: PEM = 0 | api/@ohos.security.cert.d.ts |
| API added | NA | Class Name: EncodingBaseFormat; API declaration: DER = 1 Difference: DER = 1 | api/@ohos.security.cert.d.ts |
| API added | NA | Class Name: cert; API declaration: interface Pkcs12Data Difference: interface Pkcs12Data | api/@ohos.security.cert.d.ts |
| API added | NA | Class Name: Pkcs12Data; API declaration: privateKey?: string \| Uint8Array; Difference: privateKey?: string \| Uint8Array; | api/@ohos.security.cert.d.ts |
| API added | NA | Class Name: Pkcs12Data; API declaration: cert?: X509Cert; Difference: cert?: X509Cert; | api/@ohos.security.cert.d.ts |
| API added | NA | Class Name: Pkcs12Data; API declaration: otherCerts?: Array<X509Cert>; Difference: otherCerts?: Array<X509Cert>; | api/@ohos.security.cert.d.ts |
| API added | NA | Class Name: cert; API declaration: interface Pkcs12ParsingConfig Difference: interface Pkcs12ParsingConfig | api/@ohos.security.cert.d.ts |
| API added | NA | Class Name: Pkcs12ParsingConfig; API declaration: password: string; Difference: password: string; | api/@ohos.security.cert.d.ts |
| API added | NA | Class Name: Pkcs12ParsingConfig; API declaration: needsPrivateKey?: boolean; Difference: needsPrivateKey?: boolean; | api/@ohos.security.cert.d.ts |
| API added | NA | Class Name: Pkcs12ParsingConfig; API declaration: privateKeyFormat?: EncodingBaseFormat; Difference: privateKeyFormat?: EncodingBaseFormat; | api/@ohos.security.cert.d.ts |
| API added | NA | Class Name: Pkcs12ParsingConfig; API declaration: needsCert?: boolean; Difference: needsCert?: boolean; | api/@ohos.security.cert.d.ts |
| API added | NA | Class Name: Pkcs12ParsingConfig; API declaration: needsOtherCerts?: boolean; Difference: needsOtherCerts?: boolean; | api/@ohos.security.cert.d.ts |
| API added | NA | Class Name: cert; API declaration: function parsePkcs12(data: Uint8Array, config: Pkcs12ParsingConfig): Pkcs12Data; Difference: function parsePkcs12(data: Uint8Array, config: Pkcs12ParsingConfig): Pkcs12Data; | api/@ohos.security.cert.d.ts |
| API added | NA | Class Name: cert; API declaration: enum CmsContentType Difference: enum CmsContentType | api/@ohos.security.cert.d.ts |
| API added | NA | Class Name: CmsContentType; API declaration: SIGNED_DATA = 0 Difference: SIGNED_DATA = 0 | api/@ohos.security.cert.d.ts |
| API added | NA | Class Name: cert; API declaration: enum CmsContentDataFormat Difference: enum CmsContentDataFormat | api/@ohos.security.cert.d.ts |
| API added | NA | Class Name: CmsContentDataFormat; API declaration: BINARY = 0 Difference: BINARY = 0 | api/@ohos.security.cert.d.ts |
| API added | NA | Class Name: CmsContentDataFormat; API declaration: TEXT = 1 Difference: TEXT = 1 | api/@ohos.security.cert.d.ts |
| API added | NA | Class Name: cert; API declaration: enum CmsFormat Difference: enum CmsFormat | api/@ohos.security.cert.d.ts |
| API added | NA | Class Name: CmsFormat; API declaration: PEM = 0 Difference: PEM = 0 | api/@ohos.security.cert.d.ts |
| API added | NA | Class Name: CmsFormat; API declaration: DER = 1 Difference: DER = 1 | api/@ohos.security.cert.d.ts |
| API added | NA | Class Name: cert; API declaration: interface PrivateKeyInfo Difference: interface PrivateKeyInfo | api/@ohos.security.cert.d.ts |
| API added | NA | Class Name: PrivateKeyInfo; API declaration: key: string \| Uint8Array; Difference: key: string \| Uint8Array; | api/@ohos.security.cert.d.ts |
| API added | NA | Class Name: PrivateKeyInfo; API declaration: password?: string; Difference: password?: string; | api/@ohos.security.cert.d.ts |
| API added | NA | Class Name: cert; API declaration: interface CmsSignerConfig Difference: interface CmsSignerConfig | api/@ohos.security.cert.d.ts |
| API added | NA | Class Name: CmsSignerConfig; API declaration: mdName: string; Difference: mdName: string; | api/@ohos.security.cert.d.ts |
| API added | NA | Class Name: CmsSignerConfig; API declaration: addCert?: boolean; Difference: addCert?: boolean; | api/@ohos.security.cert.d.ts |
| API added | NA | Class Name: CmsSignerConfig; API declaration: addAttr?: boolean; Difference: addAttr?: boolean; | api/@ohos.security.cert.d.ts |
| API added | NA | Class Name: CmsSignerConfig; API declaration: addSmimeCapAttr?: boolean; Difference: addSmimeCapAttr?: boolean; | api/@ohos.security.cert.d.ts |
| API added | NA | Class Name: cert; API declaration: interface CmsGeneratorOptions Difference: interface CmsGeneratorOptions | api/@ohos.security.cert.d.ts |
| API added | NA | Class Name: CmsGeneratorOptions; API declaration: contentDataFormat?: CmsContentDataFormat; Difference: contentDataFormat?: CmsContentDataFormat; | api/@ohos.security.cert.d.ts |
| API added | NA | Class Name: CmsGeneratorOptions; API declaration: outFormat?: CmsFormat; Difference: outFormat?: CmsFormat; | api/@ohos.security.cert.d.ts |
| API added | NA | Class Name: CmsGeneratorOptions; API declaration: isDetached?: boolean; Difference: isDetached?: boolean; | api/@ohos.security.cert.d.ts |
| API added | NA | Class Name: cert; API declaration: interface CmsGenerator Difference: interface CmsGenerator | api/@ohos.security.cert.d.ts |
| API added | NA | Class Name: CmsGenerator; API declaration: addSigner(cert: X509Cert, keyInfo: PrivateKeyInfo, config: CmsSignerConfig): void; Difference: addSigner(cert: X509Cert, keyInfo: PrivateKeyInfo, config: CmsSignerConfig): void; | api/@ohos.security.cert.d.ts |
| API added | NA | Class Name: CmsGenerator; API declaration: addCert(cert: X509Cert): void; Difference: addCert(cert: X509Cert): void; | api/@ohos.security.cert.d.ts |
| API added | NA | Class Name: CmsGenerator; API declaration: doFinal(data: Uint8Array, options?: CmsGeneratorOptions): Promise<Uint8Array \| string>; Difference: doFinal(data: Uint8Array, options?: CmsGeneratorOptions): Promise<Uint8Array \| string>; | api/@ohos.security.cert.d.ts |
| API added | NA | Class Name: CmsGenerator; API declaration: doFinalSync(data: Uint8Array, options?: CmsGeneratorOptions): Uint8Array \| string; Difference: doFinalSync(data: Uint8Array, options?: CmsGeneratorOptions): Uint8Array \| string; | api/@ohos.security.cert.d.ts |
| API added | NA | Class Name: cert; API declaration: function createCmsGenerator(contentType: CmsContentType): CmsGenerator; Difference: function createCmsGenerator(contentType: CmsContentType): CmsGenerator; | api/@ohos.security.cert.d.ts |
| API added | NA | Class Name: cert; API declaration: interface CsrAttribute Difference: interface CsrAttribute | api/@ohos.security.cert.d.ts |
| API added | NA | Class Name: CsrAttribute; API declaration: type: string; Difference: type: string; | api/@ohos.security.cert.d.ts |
| API added | NA | Class Name: CsrAttribute; API declaration: value: string; Difference: value: string; | api/@ohos.security.cert.d.ts |
| API added | NA | Class Name: cert; API declaration: interface CsrGenerationConfig Difference: interface CsrGenerationConfig | api/@ohos.security.cert.d.ts |
| API added | NA | Class Name: CsrGenerationConfig; API declaration: subject: X500DistinguishedName; Difference: subject: X500DistinguishedName; | api/@ohos.security.cert.d.ts |
| API added | NA | Class Name: CsrGenerationConfig; API declaration: mdName: string; Difference: mdName: string; | api/@ohos.security.cert.d.ts |
| API added | NA | Class Name: CsrGenerationConfig; API declaration: attributes?: Array<CsrAttribute>; Difference: attributes?: Array<CsrAttribute>; | api/@ohos.security.cert.d.ts |
| API added | NA | Class Name: CsrGenerationConfig; API declaration: outFormat?: EncodingBaseFormat; Difference: outFormat?: EncodingBaseFormat; | api/@ohos.security.cert.d.ts |
| API added | NA | Class Name: cert; API declaration: function generateCsr(keyInfo: PrivateKeyInfo, config: CsrGenerationConfig): string \| Uint8Array; Difference: function generateCsr(keyInfo: PrivateKeyInfo, config: CsrGenerationConfig): string \| Uint8Array; | api/@ohos.security.cert.d.ts |
| API added | NA | Class Name: certificateManager; API declaration: function installPrivateCertificate(keystore: Uint8Array, keystorePwd: string, certAlias: string, level: AuthStorageLevel): Promise<CMResult>; Difference: function installPrivateCertificate(keystore: Uint8Array, keystorePwd: string, certAlias: string, level: AuthStorageLevel): Promise<CMResult>; | api/@ohos.security.certManager.d.ts |
| API added | NA | Class Name: certificateManager; API declaration: function getAllUserTrustedCertificates(scope: CertScope): Promise<CMResult>; Difference: function getAllUserTrustedCertificates(scope: CertScope): Promise<CMResult>; | api/@ohos.security.certManager.d.ts |
| API added | NA | Class Name: CMErrorCode; API declaration: CM_ERROR_DEVICE_ENTER_ADVSECMODE = 17500007 Difference: CM_ERROR_DEVICE_ENTER_ADVSECMODE = 17500007 | api/@ohos.security.certManager.d.ts |
| API added | NA | Class Name: CmKeyDigest; API declaration: CM_DIGEST_SM3 = 7 Difference: CM_DIGEST_SM3 = 7 | api/@ohos.security.certManager.d.ts |
| API added | NA | Class Name: certificateManager; API declaration: export enum CertType Difference: export enum CertType | api/@ohos.security.certManager.d.ts |
| API added | NA | Class Name: CertType; API declaration: CA_CERT_SYSTEM = 0 Difference: CA_CERT_SYSTEM = 0 | api/@ohos.security.certManager.d.ts |
| API added | NA | Class Name: CertType; API declaration: CA_CERT_USER = 1 Difference: CA_CERT_USER = 1 | api/@ohos.security.certManager.d.ts |
| API added | NA | Class Name: certificateManager; API declaration: export enum CertScope Difference: export enum CertScope | api/@ohos.security.certManager.d.ts |
| API added | NA | Class Name: CertScope; API declaration: CURRENT_USER = 1 Difference: CURRENT_USER = 1 | api/@ohos.security.certManager.d.ts |
| API added | NA | Class Name: CertScope; API declaration: GLOBAL_USER = 2 Difference: GLOBAL_USER = 2 | api/@ohos.security.certManager.d.ts |
| API added | NA | Class Name: certificateManager; API declaration: export interface CertStoreProperty Difference: export interface CertStoreProperty | api/@ohos.security.certManager.d.ts |
| API added | NA | Class Name: CertStoreProperty; API declaration: certType: CertType; Difference: certType: CertType; | api/@ohos.security.certManager.d.ts |
| API added | NA | Class Name: CertStoreProperty; API declaration: certScope?: CertScope; Difference: certScope?: CertScope; | api/@ohos.security.certManager.d.ts |
| API added | NA | Class Name: certificateManager; API declaration: function getCertificateStorePath(property: CertStoreProperty): string; Difference: function getCertificateStorePath(property: CertStoreProperty): string; | api/@ohos.security.certManager.d.ts |
| API added | NA | Class Name: certificateManager; API declaration: function installUserTrustedCertificateSync(cert: Uint8Array, certScope: CertScope): CMResult; Difference: function installUserTrustedCertificateSync(cert: Uint8Array, certScope: CertScope): CMResult; | api/@ohos.security.certManager.d.ts |
| API added | NA | Class Name: certificateManager; API declaration: function uninstallUserTrustedCertificateSync(certUri: string): void; Difference: function uninstallUserTrustedCertificateSync(certUri: string): void; | api/@ohos.security.certManager.d.ts |
| API added | NA | Class Name: certificateManager; API declaration: export enum AuthStorageLevel Difference: export enum AuthStorageLevel | api/@ohos.security.certManager.d.ts |
| API added | NA | Class Name: AuthStorageLevel; API declaration: EL1 = 1 Difference: EL1 = 1 | api/@ohos.security.certManager.d.ts |
| API added | NA | Class Name: AuthStorageLevel; API declaration: EL2 = 2 Difference: EL2 = 2 | api/@ohos.security.certManager.d.ts |
| API added | NA | Class Name: AuthStorageLevel; API declaration: EL4 = 4 Difference: EL4 = 4 | api/@ohos.security.certManager.d.ts |
| API added | NA | Class Name: CertificateDialogErrorCode; API declaration: ERROR_NOT_COMPLY_SECURITY_POLICY = 29700005 Difference: ERROR_NOT_COMPLY_SECURITY_POLICY = 29700005 | api/@ohos.security.certManagerDialog.d.ts |
| API added | NA | Class Name: CertificateScope; API declaration: NOT_SPECIFIED = 0 Difference: NOT_SPECIFIED = 0 | api/@ohos.security.certManagerDialog.d.ts |
| API added | NA | Class Name: CertificateScope; API declaration: GLOBAL_USER = 2 Difference: GLOBAL_USER = 2 | api/@ohos.security.certManagerDialog.d.ts |
| API added | NA | Class Name: certificateManagerDialog; API declaration: function openUninstallCertificateDialog(context: common.Context, certType: CertificateType, certUri: string): Promise<void>; Difference: function openUninstallCertificateDialog(context: common.Context, certType: CertificateType, certUri: string): Promise<void>; | api/@ohos.security.certManagerDialog.d.ts |
| API added | NA | Class Name: certificateManagerDialog; API declaration: export interface CertificateDialogProperty Difference: export interface CertificateDialogProperty | api/@ohos.security.certManagerDialog.d.ts |
| API added | NA | Class Name: CertificateDialogProperty; API declaration: showInstallButton: boolean; Difference: showInstallButton: boolean; | api/@ohos.security.certManagerDialog.d.ts |
| API added | NA | Class Name: certificateManagerDialog; API declaration: function openCertificateDetailDialog(context: common.Context, cert: Uint8Array, property: CertificateDialogProperty): Promise<void>; Difference: function openCertificateDetailDialog(context: common.Context, cert: Uint8Array, property: CertificateDialogProperty): Promise<void>; | api/@ohos.security.certManagerDialog.d.ts |
