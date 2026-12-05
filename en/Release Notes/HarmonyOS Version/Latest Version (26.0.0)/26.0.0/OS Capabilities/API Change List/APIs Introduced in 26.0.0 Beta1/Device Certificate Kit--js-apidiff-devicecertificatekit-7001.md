---
title: "Device Certificate Kit"
source: https://developer.huawei.com/consumer/en/doc/doccenter-release-notes/js-apidiff-devicecertificatekit-7001
fileName: js-apidiff-devicecertificatekit-7001
lang: en
section: "Release Notes > HarmonyOS Version > Latest Version (26.0.0) > 26.0.0 > OS Capabilities > API Change List > APIs Introduced in 26.0.0 Beta1"
updated: "2026-09-14 03:12:05"
---
# Device Certificate Kit

| Change Type | Old Version | New Version | d.ts File |
| --- | --- | --- | --- |
| Error code added | Class Name：certificateManagerDialog； API declaration：function openInstallCertificateDialog(context: common.Context, certType: CertificateType, certScope: CertificateScope, cert: Uint8Array): Promise<string>; Difference：NA | Class Name：certificateManagerDialog； API declaration：function openInstallCertificateDialog(context: common.Context, certType: CertificateType, certScope: CertificateScope, cert: Uint8Array): Promise<string>; Difference：801 | api/@ohos.security.certManagerDialog.d.ts |
| Error code added | Class Name：certificateManagerDialog； API declaration：function openAuthorizeDialog(context: common.Context): Promise<string>; Difference：NA | Class Name：certificateManagerDialog； API declaration：function openAuthorizeDialog(context: common.Context): Promise<string>; Difference：801 | api/@ohos.security.certManagerDialog.d.ts |
| API added | NA | Class Name：CertResult； API declaration：ERR_CERT_UNTRUSTED = 19030009 Difference：ERR_CERT_UNTRUSTED = 19030009 | api/@ohos.security.cert.d.ts |
| API added | NA | Class Name：CertResult； API declaration：ERR_CERT_HAS_REVOKED = 19030010 Difference：ERR_CERT_HAS_REVOKED = 19030010 | api/@ohos.security.cert.d.ts |
| API added | NA | Class Name：CertResult； API declaration：ERR_UNKNOWN_CRITICAL_EXTENSION = 19030011 Difference：ERR_UNKNOWN_CRITICAL_EXTENSION = 19030011 | api/@ohos.security.cert.d.ts |
| API added | NA | Class Name：CertResult； API declaration：ERR_CERT_HOSTNAME_MISMATCH = 19030012 Difference：ERR_CERT_HOSTNAME_MISMATCH = 19030012 | api/@ohos.security.cert.d.ts |
| API added | NA | Class Name：CertResult； API declaration：ERR_CERT_EMAIL_ADDRESS_MISMATCH = 19030013 Difference：ERR_CERT_EMAIL_ADDRESS_MISMATCH = 19030013 | api/@ohos.security.cert.d.ts |
| API added | NA | Class Name：CertResult； API declaration：ERR_CERT_KEYUSAGE_MISMATCH = 19030014 Difference：ERR_CERT_KEYUSAGE_MISMATCH = 19030014 | api/@ohos.security.cert.d.ts |
| API added | NA | Class Name：CertResult； API declaration：ERR_CRL_NOT_FOUND = 19030015 Difference：ERR_CRL_NOT_FOUND = 19030015 | api/@ohos.security.cert.d.ts |
| API added | NA | Class Name：CertResult； API declaration：ERR_CRL_NOT_YET_VALID = 19030016 Difference：ERR_CRL_NOT_YET_VALID = 19030016 | api/@ohos.security.cert.d.ts |
| API added | NA | Class Name：CertResult； API declaration：ERR_CRL_HAS_EXPIRED = 19030017 Difference：ERR_CRL_HAS_EXPIRED = 19030017 | api/@ohos.security.cert.d.ts |
| API added | NA | Class Name：CertResult； API declaration：ERR_CRL_SIGNATURE_FAILURE = 19030018 Difference：ERR_CRL_SIGNATURE_FAILURE = 19030018 | api/@ohos.security.cert.d.ts |
| API added | NA | Class Name：CertResult； API declaration：ERR_CRL_ISSUER_NOT_FOUND = 19030019 Difference：ERR_CRL_ISSUER_NOT_FOUND = 19030019 | api/@ohos.security.cert.d.ts |
| API added | NA | Class Name：CertResult； API declaration：ERR_OCSP_RESPONSE_NOT_FOUND = 19030020 Difference：ERR_OCSP_RESPONSE_NOT_FOUND = 19030020 | api/@ohos.security.cert.d.ts |
| API added | NA | Class Name：CertResult； API declaration：ERR_OCSP_RESPONSE_INVALID = 19030021 Difference：ERR_OCSP_RESPONSE_INVALID = 19030021 | api/@ohos.security.cert.d.ts |
| API added | NA | Class Name：CertResult； API declaration：ERR_OCSP_SIGNATURE_FAILURE = 19030022 Difference：ERR_OCSP_SIGNATURE_FAILURE = 19030022 | api/@ohos.security.cert.d.ts |
| API added | NA | Class Name：CertResult； API declaration：ERR_OCSP_CERT_STATUS_UNKNOWN = 19030023 Difference：ERR_OCSP_CERT_STATUS_UNKNOWN = 19030023 | api/@ohos.security.cert.d.ts |
| API added | NA | Class Name：CertResult； API declaration：ERR_NETWORK_TIMEOUT = 19030024 Difference：ERR_NETWORK_TIMEOUT = 19030024 | api/@ohos.security.cert.d.ts |
| API added | NA | Class Name：cert； API declaration：enum CertRevocationFlag Difference：enum CertRevocationFlag | api/@ohos.security.cert.d.ts |
| API added | NA | Class Name：CertRevocationFlag； API declaration：CERT_REVOCATION_PREFER_OCSP = 0 Difference：CERT_REVOCATION_PREFER_OCSP = 0 | api/@ohos.security.cert.d.ts |
| API added | NA | Class Name：CertRevocationFlag； API declaration：CERT_REVOCATION_CRL_CHECK = 1 Difference：CERT_REVOCATION_CRL_CHECK = 1 | api/@ohos.security.cert.d.ts |
| API added | NA | Class Name：CertRevocationFlag； API declaration：CERT_REVOCATION_OCSP_CHECK = 2 Difference：CERT_REVOCATION_OCSP_CHECK = 2 | api/@ohos.security.cert.d.ts |
| API added | NA | Class Name：CertRevocationFlag； API declaration：CERT_REVOCATION_CHECK_ALL_CERT = 3 Difference：CERT_REVOCATION_CHECK_ALL_CERT = 3 | api/@ohos.security.cert.d.ts |
| API added | NA | Class Name：cert； API declaration：enum OcspDigest Difference：enum OcspDigest | api/@ohos.security.cert.d.ts |
| API added | NA | Class Name：OcspDigest； API declaration：SHA1 = 0 Difference：SHA1 = 0 | api/@ohos.security.cert.d.ts |
| API added | NA | Class Name：OcspDigest； API declaration：SHA224 = 1 Difference：SHA224 = 1 | api/@ohos.security.cert.d.ts |
| API added | NA | Class Name：OcspDigest； API declaration：SHA256 = 2 Difference：SHA256 = 2 | api/@ohos.security.cert.d.ts |
| API added | NA | Class Name：OcspDigest； API declaration：SHA384 = 3 Difference：SHA384 = 3 | api/@ohos.security.cert.d.ts |
| API added | NA | Class Name：OcspDigest； API declaration：SHA512 = 4 Difference：SHA512 = 4 | api/@ohos.security.cert.d.ts |
| API added | NA | Class Name：cert； API declaration：interface X509CertRevokedParams Difference：interface X509CertRevokedParams | api/@ohos.security.cert.d.ts |
| API added | NA | Class Name：X509CertRevokedParams； API declaration：revocationFlags: Array<CertRevocationFlag>; Difference：revocationFlags: Array<CertRevocationFlag>; | api/@ohos.security.cert.d.ts |
| API added | NA | Class Name：X509CertRevokedParams； API declaration：crls?: Array<X509CRL>; Difference：crls?: Array<X509CRL>; | api/@ohos.security.cert.d.ts |
| API added | NA | Class Name：X509CertRevokedParams； API declaration：allowDownloadCrl?: boolean; Difference：allowDownloadCrl?: boolean; | api/@ohos.security.cert.d.ts |
| API added | NA | Class Name：X509CertRevokedParams； API declaration：ocspResponses?: Array<Uint8Array>; Difference：ocspResponses?: Array<Uint8Array>; | api/@ohos.security.cert.d.ts |
| API added | NA | Class Name：X509CertRevokedParams； API declaration：allowOcspCheckOnline?: boolean; Difference：allowOcspCheckOnline?: boolean; | api/@ohos.security.cert.d.ts |
| API added | NA | Class Name：X509CertRevokedParams； API declaration：ocspDigest?: OcspDigest; Difference：ocspDigest?: OcspDigest; | api/@ohos.security.cert.d.ts |
| API added | NA | Class Name：cert； API declaration：interface CertValidationParams Difference：interface CertValidationParams | api/@ohos.security.cert.d.ts |
| API added | NA | Class Name：CertValidationParams； API declaration：untrustedCerts?: Array<X509Cert>; Difference：untrustedCerts?: Array<X509Cert>; | api/@ohos.security.cert.d.ts |
| API added | NA | Class Name：CertValidationParams； API declaration：trustedCerts?: Array<X509Cert>; Difference：trustedCerts?: Array<X509Cert>; | api/@ohos.security.cert.d.ts |
| API added | NA | Class Name：CertValidationParams； API declaration：trustSystemCa?: boolean; Difference：trustSystemCa?: boolean; | api/@ohos.security.cert.d.ts |
| API added | NA | Class Name：CertValidationParams； API declaration：partialChain?: boolean; Difference：partialChain?: boolean; | api/@ohos.security.cert.d.ts |
| API added | NA | Class Name：CertValidationParams； API declaration：allowDownloadIntermediateCa?: boolean; Difference：allowDownloadIntermediateCa?: boolean; | api/@ohos.security.cert.d.ts |
| API added | NA | Class Name：CertValidationParams； API declaration：date?: string; Difference：date?: string; | api/@ohos.security.cert.d.ts |
| API added | NA | Class Name：CertValidationParams； API declaration：validateDate?: boolean; Difference：validateDate?: boolean; | api/@ohos.security.cert.d.ts |
| API added | NA | Class Name：CertValidationParams； API declaration：ignoreErrs?: Array<CertResult>; Difference：ignoreErrs?: Array<CertResult>; | api/@ohos.security.cert.d.ts |
| API added | NA | Class Name：CertValidationParams； API declaration：hostnames?: Array<string>; Difference：hostnames?: Array<string>; | api/@ohos.security.cert.d.ts |
| API added | NA | Class Name：CertValidationParams； API declaration：emailAddresses?: Array<string>; Difference：emailAddresses?: Array<string>; | api/@ohos.security.cert.d.ts |
| API added | NA | Class Name：CertValidationParams； API declaration：keyUsage?: Array<KeyUsageType>; Difference：keyUsage?: Array<KeyUsageType>; | api/@ohos.security.cert.d.ts |
| API added | NA | Class Name：CertValidationParams； API declaration：userId?: Uint8Array; Difference：userId?: Uint8Array; | api/@ohos.security.cert.d.ts |
| API added | NA | Class Name：CertValidationParams； API declaration：revokedParams?: X509CertRevokedParams; Difference：revokedParams?: X509CertRevokedParams; | api/@ohos.security.cert.d.ts |
| API added | NA | Class Name：cert； API declaration：interface CertValidationResult Difference：interface CertValidationResult | api/@ohos.security.cert.d.ts |
| API added | NA | Class Name：CertValidationResult； API declaration：readonly certChain: Array<X509Cert>; Difference：readonly certChain: Array<X509Cert>; | api/@ohos.security.cert.d.ts |
| API added | NA | Class Name：CertChainValidator； API declaration：validateCert(cert: X509Cert, params: CertValidationParams): Promise<CertValidationResult>; Difference：validateCert(cert: X509Cert, params: CertValidationParams): Promise<CertValidationResult>; | api/@ohos.security.cert.d.ts |
| API added | NA | Class Name：X509CertMatchParameters； API declaration：privateKey?: string \| Uint8Array; Difference：privateKey?: string \| Uint8Array; | api/@ohos.security.cert.d.ts |
| API added | NA | Class Name：AuthorizeRequest； API declaration：keyAlgIDs?: Array<string>; Difference：keyAlgIDs?: Array<string>; | api/@ohos.security.certManagerDialog.d.ts |
| API added | NA | Class Name：AuthorizeRequest； API declaration：issuers?: Array<Uint8Array>; Difference：issuers?: Array<Uint8Array>; | api/@ohos.security.certManagerDialog.d.ts |
| API added | NA | Class Name：AuthorizeRequest； API declaration：uri?: string; Difference：uri?: string; | api/@ohos.security.certManagerDialog.d.ts |
| API added | NA | Class Name：certificateManagerDialog； API declaration：function supportsCACertDialog(): boolean; Difference：function supportsCACertDialog(): boolean; | api/@ohos.security.certManagerDialog.d.ts |
| API added | NA | Class Name：CMResult； API declaration：uriList?: Array<string>; Difference：uriList?: Array<string>; | api/@ohos.security.certManager.d.ts |
| API added | NA | Class Name：certificateManager； API declaration：export enum CertFileFormat Difference：export enum CertFileFormat | api/@ohos.security.certManager.d.ts |
| API added | NA | Class Name：CertFileFormat； API declaration：PEM_DER = 0 Difference：PEM_DER = 0 | api/@ohos.security.certManager.d.ts |
| API added | NA | Class Name：CertFileFormat； API declaration：P7B = 1 Difference：P7B = 1 | api/@ohos.security.certManager.d.ts |
| API added | NA | Class Name：certificateManager； API declaration：export interface CertBlob Difference：export interface CertBlob | api/@ohos.security.certManager.d.ts |
| API added | NA | Class Name：CertBlob； API declaration：certData: Uint8Array; Difference：certData: Uint8Array; | api/@ohos.security.certManager.d.ts |
| API added | NA | Class Name：CertBlob； API declaration：certFormat?: CertFileFormat; Difference：certFormat?: CertFileFormat; | api/@ohos.security.certManager.d.ts |
| API added | NA | Class Name：CertBlob； API declaration：certScope?: CertScope; Difference：certScope?: CertScope; | api/@ohos.security.certManager.d.ts |
| API added | NA | Class Name：certificateManager； API declaration：function installUserTrustedCertificate(certificate: CertBlob): Promise<CMResult>; Difference：function installUserTrustedCertificate(certificate: CertBlob): Promise<CMResult>; | api/@ohos.security.certManager.d.ts |
| API added | NA | Class Name：certificateManager； API declaration：function getUkeyCertificateList(ukeyProvider: string, ukeyInfo: UkeyInfo): Promise<CMResult>; Difference：function getUkeyCertificateList(ukeyProvider: string, ukeyInfo: UkeyInfo): Promise<CMResult>; | api/@ohos.security.certManager.d.ts |
| API added | NA | Class Name：certificateManager； API declaration：function importUkeyCertificate(keyUri: string, cert: Uint8Array, ukeyInfo: UkeyInfo): Promise<void>; Difference：function importUkeyCertificate(keyUri: string, cert: Uint8Array, ukeyInfo: UkeyInfo): Promise<void>; | api/@ohos.security.certManager.d.ts |
| Added an overload method whose parameter types overlap with (or are subsets of) the existing method's parameter types to an API | Class Name：X500DistinguishedName； API declaration：getName(): string; Difference：getName(): string; | Class Name：X500DistinguishedName； API declaration：getName(type: string, encodingType: EncodingType): Array<string>; Difference：getName(type: string, encodingType: EncodingType): Array<string>; | api/@ohos.security.cert.d.ts |
