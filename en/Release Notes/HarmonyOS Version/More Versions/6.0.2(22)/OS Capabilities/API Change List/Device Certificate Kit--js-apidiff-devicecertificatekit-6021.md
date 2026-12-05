---
title: "Device Certificate Kit"
source: https://developer.huawei.com/consumer/en/doc/doccenter-release-notes/js-apidiff-devicecertificatekit-6021
fileName: js-apidiff-devicecertificatekit-6021
lang: en
section: "Release Notes > HarmonyOS Version > More Versions > 6.0.2(22) > OS Capabilities > API Change List"
updated: "2026-09-14 03:12:08"
---
# Device Certificate Kit

| Change Type | Old Version | New Version | d.ts File |
| --- | --- | --- | --- |
| API added | NA | Class Name: RevocationCheckOptions; API declaration: REVOCATION_CHECK_OPTION_CHECK_INTERMEDIATE_CA_ONLINE = 4 Difference: REVOCATION_CHECK_OPTION_CHECK_INTERMEDIATE_CA_ONLINE = 4 | api/@ohos.security.cert.d.ts |
| API added | NA | Class Name: RevocationCheckOptions; API declaration: REVOCATION_CHECK_OPTION_LOCAL_CRL_ONLY_CHECK_END_ENTITY_CERT = 5 Difference: REVOCATION_CHECK_OPTION_LOCAL_CRL_ONLY_CHECK_END_ENTITY_CERT = 5 | api/@ohos.security.cert.d.ts |
| API added | NA | Class Name: CmsContentType; API declaration: ENVELOPED_DATA = 1 Difference: ENVELOPED_DATA = 1 | api/@ohos.security.cert.d.ts |
| API added | NA | Class Name: cert; API declaration: enum CmsRsaSignaturePadding Difference: enum CmsRsaSignaturePadding | api/@ohos.security.cert.d.ts |
| API added | NA | Class Name: CmsRsaSignaturePadding; API declaration: PKCS1_PADDING = 0 Difference: PKCS1_PADDING = 0 | api/@ohos.security.cert.d.ts |
| API added | NA | Class Name: CmsRsaSignaturePadding; API declaration: PKCS1_PSS_PADDING = 1 Difference: PKCS1_PSS_PADDING = 1 | api/@ohos.security.cert.d.ts |
| API added | NA | Class Name: CmsSignerConfig; API declaration: rsaSignaturePadding?: CmsRsaSignaturePadding; Difference: rsaSignaturePadding?: CmsRsaSignaturePadding; | api/@ohos.security.cert.d.ts |
| API added | NA | Class Name: cert; API declaration: enum CmsKeyAgreeRecipientDigestAlgorithm Difference: enum CmsKeyAgreeRecipientDigestAlgorithm | api/@ohos.security.cert.d.ts |
| API added | NA | Class Name: CmsKeyAgreeRecipientDigestAlgorithm; API declaration: SHA256 = 0 Difference: SHA256 = 0 | api/@ohos.security.cert.d.ts |
| API added | NA | Class Name: CmsKeyAgreeRecipientDigestAlgorithm; API declaration: SHA384 = 1 Difference: SHA384 = 1 | api/@ohos.security.cert.d.ts |
| API added | NA | Class Name: CmsKeyAgreeRecipientDigestAlgorithm; API declaration: SHA512 = 2 Difference: SHA512 = 2 | api/@ohos.security.cert.d.ts |
| API added | NA | Class Name: cert; API declaration: enum CmsRecipientEncryptionAlgorithm Difference: enum CmsRecipientEncryptionAlgorithm | api/@ohos.security.cert.d.ts |
| API added | NA | Class Name: CmsRecipientEncryptionAlgorithm; API declaration: AES_128_CBC = 0 Difference: AES_128_CBC = 0 | api/@ohos.security.cert.d.ts |
| API added | NA | Class Name: CmsRecipientEncryptionAlgorithm; API declaration: AES_192_CBC = 1 Difference: AES_192_CBC = 1 | api/@ohos.security.cert.d.ts |
| API added | NA | Class Name: CmsRecipientEncryptionAlgorithm; API declaration: AES_256_CBC = 2 Difference: AES_256_CBC = 2 | api/@ohos.security.cert.d.ts |
| API added | NA | Class Name: CmsRecipientEncryptionAlgorithm; API declaration: AES_128_GCM = 3 Difference: AES_128_GCM = 3 | api/@ohos.security.cert.d.ts |
| API added | NA | Class Name: CmsRecipientEncryptionAlgorithm; API declaration: AES_192_GCM = 4 Difference: AES_192_GCM = 4 | api/@ohos.security.cert.d.ts |
| API added | NA | Class Name: CmsRecipientEncryptionAlgorithm; API declaration: AES_256_GCM = 5 Difference: AES_256_GCM = 5 | api/@ohos.security.cert.d.ts |
| API added | NA | Class Name: cert; API declaration: interface CmsKeyTransRecipientInfo Difference: interface CmsKeyTransRecipientInfo | api/@ohos.security.cert.d.ts |
| API added | NA | Class Name: CmsKeyTransRecipientInfo; API declaration: cert: X509Cert; Difference: cert: X509Cert; | api/@ohos.security.cert.d.ts |
| API added | NA | Class Name: cert; API declaration: interface CmsKeyAgreeRecipientInfo Difference: interface CmsKeyAgreeRecipientInfo | api/@ohos.security.cert.d.ts |
| API added | NA | Class Name: CmsKeyAgreeRecipientInfo; API declaration: cert: X509Cert; Difference: cert: X509Cert; | api/@ohos.security.cert.d.ts |
| API added | NA | Class Name: CmsKeyAgreeRecipientInfo; API declaration: digestAlgorithm?: CmsKeyAgreeRecipientDigestAlgorithm; Difference: digestAlgorithm?: CmsKeyAgreeRecipientDigestAlgorithm; | api/@ohos.security.cert.d.ts |
| API added | NA | Class Name: cert; API declaration: interface CmsRecipientInfo Difference: interface CmsRecipientInfo | api/@ohos.security.cert.d.ts |
| API added | NA | Class Name: CmsRecipientInfo; API declaration: keyTransInfo?: CmsKeyTransRecipientInfo; Difference: keyTransInfo?: CmsKeyTransRecipientInfo; | api/@ohos.security.cert.d.ts |
| API added | NA | Class Name: CmsRecipientInfo; API declaration: keyAgreeInfo?: CmsKeyAgreeRecipientInfo; Difference: keyAgreeInfo?: CmsKeyAgreeRecipientInfo; | api/@ohos.security.cert.d.ts |
| API added | NA | Class Name: CmsGenerator; API declaration: setRecipientEncryptionAlgorithm(algorithm: CmsRecipientEncryptionAlgorithm): void; Difference: setRecipientEncryptionAlgorithm(algorithm: CmsRecipientEncryptionAlgorithm): void; | api/@ohos.security.cert.d.ts |
| API added | NA | Class Name: CmsGenerator; API declaration: addRecipientInfo(recipientInfo: CmsRecipientInfo): Promise<void>; Difference: addRecipientInfo(recipientInfo: CmsRecipientInfo): Promise<void>; | api/@ohos.security.cert.d.ts |
| API added | NA | Class Name: CmsGenerator; API declaration: getEncryptedContentData(): Promise<Uint8Array>; Difference: getEncryptedContentData(): Promise<Uint8Array>; | api/@ohos.security.cert.d.ts |
| API added | NA | Class Name: cert; API declaration: interface CmsVerificationConfig Difference: interface CmsVerificationConfig | api/@ohos.security.cert.d.ts |
| API added | NA | Class Name: CmsVerificationConfig; API declaration: trustCerts: Array<X509Cert>; Difference: trustCerts: Array<X509Cert>; | api/@ohos.security.cert.d.ts |
| API added | NA | Class Name: CmsVerificationConfig; API declaration: signerCerts?: Array<X509Cert>; Difference: signerCerts?: Array<X509Cert>; | api/@ohos.security.cert.d.ts |
| API added | NA | Class Name: CmsVerificationConfig; API declaration: contentData?: Uint8Array; Difference: contentData?: Uint8Array; | api/@ohos.security.cert.d.ts |
| API added | NA | Class Name: CmsVerificationConfig; API declaration: contentDataFormat?: CmsContentDataFormat; Difference: contentDataFormat?: CmsContentDataFormat; | api/@ohos.security.cert.d.ts |
| API added | NA | Class Name: cert; API declaration: interface CmsEnvelopedDecryptionConfig Difference: interface CmsEnvelopedDecryptionConfig | api/@ohos.security.cert.d.ts |
| API added | NA | Class Name: CmsEnvelopedDecryptionConfig; API declaration: keyInfo?: PrivateKeyInfo; Difference: keyInfo?: PrivateKeyInfo; | api/@ohos.security.cert.d.ts |
| API added | NA | Class Name: CmsEnvelopedDecryptionConfig; API declaration: cert?: X509Cert; Difference: cert?: X509Cert; | api/@ohos.security.cert.d.ts |
| API added | NA | Class Name: CmsEnvelopedDecryptionConfig; API declaration: encryptedContentData?: Uint8Array; Difference: encryptedContentData?: Uint8Array; | api/@ohos.security.cert.d.ts |
| API added | NA | Class Name: CmsEnvelopedDecryptionConfig; API declaration: contentDataFormat?: CmsContentDataFormat; Difference: contentDataFormat?: CmsContentDataFormat; | api/@ohos.security.cert.d.ts |
| API added | NA | Class Name: cert; API declaration: enum CmsCertType Difference: enum CmsCertType | api/@ohos.security.cert.d.ts |
| API added | NA | Class Name: CmsCertType; API declaration: SIGNER_CERTS = 0 Difference: SIGNER_CERTS = 0 | api/@ohos.security.cert.d.ts |
| API added | NA | Class Name: CmsCertType; API declaration: ALL_CERTS = 1 Difference: ALL_CERTS = 1 | api/@ohos.security.cert.d.ts |
| API added | NA | Class Name: cert; API declaration: interface CmsParser Difference: interface CmsParser | api/@ohos.security.cert.d.ts |
| API added | NA | Class Name: CmsParser; API declaration: setRawData(data: Uint8Array \| string, cmsFormat: CmsFormat): Promise<void>; Difference: setRawData(data: Uint8Array \| string, cmsFormat: CmsFormat): Promise<void>; | api/@ohos.security.cert.d.ts |
| API added | NA | Class Name: CmsParser; API declaration: getContentType(): CmsContentType; Difference: getContentType(): CmsContentType; | api/@ohos.security.cert.d.ts |
| API added | NA | Class Name: CmsParser; API declaration: verifySignedData(config: CmsVerificationConfig): Promise<void>; Difference: verifySignedData(config: CmsVerificationConfig): Promise<void>; | api/@ohos.security.cert.d.ts |
| API added | NA | Class Name: CmsParser; API declaration: getContentData(): Promise<Uint8Array>; Difference: getContentData(): Promise<Uint8Array>; | api/@ohos.security.cert.d.ts |
| API added | NA | Class Name: CmsParser; API declaration: getCerts(type: CmsCertType): Promise<Array<X509Cert>>; Difference: getCerts(type: CmsCertType): Promise<Array<X509Cert>>; | api/@ohos.security.cert.d.ts |
| API added | NA | Class Name: CmsParser; API declaration: decryptEnvelopedData(config: CmsEnvelopedDecryptionConfig): Promise<Uint8Array>; Difference: decryptEnvelopedData(config: CmsEnvelopedDecryptionConfig): Promise<Uint8Array>; | api/@ohos.security.cert.d.ts |
| API added | NA | Class Name: cert; API declaration: function createCmsParser(): CmsParser; Difference: function createCmsParser(): CmsParser; | api/@ohos.security.cert.d.ts |
| API added | NA | Class Name: CMErrorCode; API declaration: CM_ERROR_ACCESS_UKEY_SERVICE_FAILED = 17500010 Difference: CM_ERROR_ACCESS_UKEY_SERVICE_FAILED = 17500010 | api/@ohos.security.certManager.d.ts |
| API added | NA | Class Name: CMErrorCode; API declaration: CM_ERROR_PARAMETER_VALIDATION_FAILED = 17500011 Difference: CM_ERROR_PARAMETER_VALIDATION_FAILED = 17500011 | api/@ohos.security.certManager.d.ts |
| API added | NA | Class Name: Credential; API declaration: certPurpose?: CertificatePurpose; Difference: certPurpose?: CertificatePurpose; | api/@ohos.security.certManager.d.ts |
| API added | NA | Class Name: CMResult; API declaration: credentialDetailList?: Array<Credential>; Difference: credentialDetailList?: Array<Credential>; | api/@ohos.security.certManager.d.ts |
| API added | NA | Class Name: certificateManager; API declaration: export enum CertificatePurpose Difference: export enum CertificatePurpose | api/@ohos.security.certManager.d.ts |
| API added | NA | Class Name: CertificatePurpose; API declaration: PURPOSE_DEFAULT = 0 Difference: PURPOSE_DEFAULT = 0 | api/@ohos.security.certManager.d.ts |
| API added | NA | Class Name: CertificatePurpose; API declaration: PURPOSE_ALL = 1 Difference: PURPOSE_ALL = 1 | api/@ohos.security.certManager.d.ts |
| API added | NA | Class Name: CertificatePurpose; API declaration: PURPOSE_SIGN = 2 Difference: PURPOSE_SIGN = 2 | api/@ohos.security.certManager.d.ts |
| API added | NA | Class Name: CertificatePurpose; API declaration: PURPOSE_ENCRYPT = 3 Difference: PURPOSE_ENCRYPT = 3 | api/@ohos.security.certManager.d.ts |
| API added | NA | Class Name: certificateManager; API declaration: function getUkeyCertificate(keyUri: string, ukeyInfo: UkeyInfo): Promise<CMResult>; Difference: function getUkeyCertificate(keyUri: string, ukeyInfo: UkeyInfo): Promise<CMResult>; | api/@ohos.security.certManager.d.ts |
| API added | NA | Class Name: certificateManager; API declaration: export interface UkeyInfo Difference: export interface UkeyInfo | api/@ohos.security.certManager.d.ts |
| API added | NA | Class Name: UkeyInfo; API declaration: certPurpose?: CertificatePurpose; Difference: certPurpose?: CertificatePurpose; | api/@ohos.security.certManager.d.ts |
| API added | NA | Class Name: CertificateDialogErrorCode; API declaration: ERROR_PARAMETER_VALIDATION_FAILED = 29700006 Difference: ERROR_PARAMETER_VALIDATION_FAILED = 29700006 | api/@ohos.security.certManagerDialog.d.ts |
| API added | NA | Class Name: CertificateDialogErrorCode; API declaration: ERROR_NO_AVAILABLE_CERTIFICATE = 29700007 Difference: ERROR_NO_AVAILABLE_CERTIFICATE = 29700007 | api/@ohos.security.certManagerDialog.d.ts |
| API added | NA | Class Name: CertificateType; API declaration: CREDENTIAL_USER = 2 Difference: CREDENTIAL_USER = 2 | api/@ohos.security.certManagerDialog.d.ts |
| API added | NA | Class Name: CertificateType; API declaration: CREDENTIAL_APP = 3 Difference: CREDENTIAL_APP = 3 | api/@ohos.security.certManagerDialog.d.ts |
| API added | NA | Class Name: CertificateType; API declaration: CREDENTIAL_UKEY = 4 Difference: CREDENTIAL_UKEY = 4 | api/@ohos.security.certManagerDialog.d.ts |
| API added | NA | Class Name: certificateManagerDialog; API declaration: export interface AuthorizeRequest Difference: export interface AuthorizeRequest | api/@ohos.security.certManagerDialog.d.ts |
| API added | NA | Class Name: AuthorizeRequest; API declaration: certTypes: Array<CertificateType>; Difference: certTypes: Array<CertificateType>; | api/@ohos.security.certManagerDialog.d.ts |
| API added | NA | Class Name: AuthorizeRequest; API declaration: certPurpose?: certificateManager.CertificatePurpose; Difference: certPurpose?: certificateManager.CertificatePurpose; | api/@ohos.security.certManagerDialog.d.ts |
| API added | NA | Class Name: certificateManagerDialog; API declaration: export interface CertReference Difference: export interface CertReference | api/@ohos.security.certManagerDialog.d.ts |
| API added | NA | Class Name: CertReference; API declaration: certType: CertificateType; Difference: certType: CertificateType; | api/@ohos.security.certManagerDialog.d.ts |
| API added | NA | Class Name: CertReference; API declaration: keyUri: string; Difference: keyUri: string; | api/@ohos.security.certManagerDialog.d.ts |
| API added | NA | Class Name: certificateManagerDialog; API declaration: function openUkeyAuthDialog(context: common.Context, ukeyAuthRequest: UkeyAuthRequest): Promise<void>; Difference: function openUkeyAuthDialog(context: common.Context, ukeyAuthRequest: UkeyAuthRequest): Promise<void>; | api/@ohos.security.certManagerDialog.d.ts |
| API added | NA | Class Name: certificateManagerDialog; API declaration: export interface UkeyAuthRequest Difference: export interface UkeyAuthRequest | api/@ohos.security.certManagerDialog.d.ts |
| API added | NA | Class Name: UkeyAuthRequest; API declaration: keyUri: string; Difference: keyUri: string; | api/@ohos.security.certManagerDialog.d.ts |
