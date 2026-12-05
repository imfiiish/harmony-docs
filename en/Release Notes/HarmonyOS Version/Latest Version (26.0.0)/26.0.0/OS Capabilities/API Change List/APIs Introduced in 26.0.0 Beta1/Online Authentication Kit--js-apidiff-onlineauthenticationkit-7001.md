---
title: "Online Authentication Kit"
source: https://developer.huawei.com/consumer/en/doc/doccenter-release-notes/js-apidiff-onlineauthenticationkit-7001
fileName: js-apidiff-onlineauthenticationkit-7001
lang: en
section: "Release Notes > HarmonyOS Version > Latest Version (26.0.0) > 26.0.0 > OS Capabilities > API Change List > APIs Introduced in 26.0.0 Beta1"
updated: "2026-09-14 03:12:06"
---
# Online Authentication Kit

| Change Type | Old Version | New Version | d.ts File |
| --- | --- | --- | --- |
| API added | NA | Class Name：global； API declaration：declare namespace did Difference：declare namespace did | api/@hms.security.did.d.ts |
| API added | NA | Class Name：did； API declaration：enum KeyAlgo Difference：enum KeyAlgo | api/@hms.security.did.d.ts |
| API added | NA | Class Name：KeyAlgo； API declaration：SM2 = 1 Difference：SM2 = 1 | api/@hms.security.did.d.ts |
| API added | NA | Class Name：KeyAlgo； API declaration：SM4 = 2 Difference：SM4 = 2 | api/@hms.security.did.d.ts |
| API added | NA | Class Name：KeyAlgo； API declaration：P256 = 3 Difference：P256 = 3 | api/@hms.security.did.d.ts |
| API added | NA | Class Name：KeyAlgo； API declaration：ED25519 = 4 Difference：ED25519 = 4 | api/@hms.security.did.d.ts |
| API added | NA | Class Name：KeyAlgo； API declaration：AES128 = 5 Difference：AES128 = 5 | api/@hms.security.did.d.ts |
| API added | NA | Class Name：KeyAlgo； API declaration：AES256 = 6 Difference：AES256 = 6 | api/@hms.security.did.d.ts |
| API added | NA | Class Name：did； API declaration：enum AuthType Difference：enum AuthType | api/@hms.security.did.d.ts |
| API added | NA | Class Name：AuthType； API declaration：UVM_PIN = 1 Difference：UVM_PIN = 1 | api/@hms.security.did.d.ts |
| API added | NA | Class Name：AuthType； API declaration：UVM_FINGERPRINT = 4 Difference：UVM_FINGERPRINT = 4 | api/@hms.security.did.d.ts |
| API added | NA | Class Name：AuthType； API declaration：UVM_FACE = 2 Difference：UVM_FACE = 2 | api/@hms.security.did.d.ts |
| API added | NA | Class Name：did； API declaration：enum KeyPurpose Difference：enum KeyPurpose | api/@hms.security.did.d.ts |
| API added | NA | Class Name：KeyPurpose； API declaration：ENCRYPT = 1 Difference：ENCRYPT = 1 | api/@hms.security.did.d.ts |
| API added | NA | Class Name：KeyPurpose； API declaration：DECRYPT = 2 Difference：DECRYPT = 2 | api/@hms.security.did.d.ts |
| API added | NA | Class Name：KeyPurpose； API declaration：SIGN = 3 Difference：SIGN = 3 | api/@hms.security.did.d.ts |
| API added | NA | Class Name：KeyPurpose； API declaration：VERIFY = 4 Difference：VERIFY = 4 | api/@hms.security.did.d.ts |
| API added | NA | Class Name：did； API declaration：enum CredentialType Difference：enum CredentialType | api/@hms.security.did.d.ts |
| API added | NA | Class Name：CredentialType； API declaration：VC = 1 Difference：VC = 1 | api/@hms.security.did.d.ts |
| API added | NA | Class Name：CredentialType； API declaration：VP = 2 Difference：VP = 2 | api/@hms.security.did.d.ts |
| API added | NA | Class Name：CredentialType； API declaration：SELECTIVE_DISCLOSURE_VC = 3 Difference：SELECTIVE_DISCLOSURE_VC = 3 | api/@hms.security.did.d.ts |
| API added | NA | Class Name：CredentialType； API declaration：SELECTIVE_DISCLOSURE_VP = 4 Difference：SELECTIVE_DISCLOSURE_VP = 4 | api/@hms.security.did.d.ts |
| API added | NA | Class Name：did； API declaration：enum CryptoScheme Difference：enum CryptoScheme | api/@hms.security.did.d.ts |
| API added | NA | Class Name：CryptoScheme； API declaration：IFAA_FIXED_ENVELOPE = 1 Difference：IFAA_FIXED_ENVELOPE = 1 | api/@hms.security.did.d.ts |
| API added | NA | Class Name：CryptoScheme； API declaration：IFAA_SEPARATE_DECLARE_ENVELOPE = 2 Difference：IFAA_SEPARATE_DECLARE_ENVELOPE = 2 | api/@hms.security.did.d.ts |
| API added | NA | Class Name：did； API declaration：enum ApprovalScheme Difference：enum ApprovalScheme | api/@hms.security.did.d.ts |
| API added | NA | Class Name：ApprovalScheme； API declaration：IFAA_OPERATOR_APPROVAL = 1 Difference：IFAA_OPERATOR_APPROVAL = 1 | api/@hms.security.did.d.ts |
| API added | NA | Class Name：did； API declaration：enum AuthMode Difference：enum AuthMode | api/@hms.security.did.d.ts |
| API added | NA | Class Name：AuthMode； API declaration：SINGLE = 1 Difference：SINGLE = 1 | api/@hms.security.did.d.ts |
| API added | NA | Class Name：did； API declaration：interface KeyConfig Difference：interface KeyConfig | api/@hms.security.did.d.ts |
| API added | NA | Class Name：KeyConfig； API declaration：algorithm: KeyAlgo; Difference：algorithm: KeyAlgo; | api/@hms.security.did.d.ts |
| API added | NA | Class Name：KeyConfig； API declaration：purposeList: KeyPurpose[]; Difference：purposeList: KeyPurpose[]; | api/@hms.security.did.d.ts |
| API added | NA | Class Name：did； API declaration：interface AuthenticatorConfig Difference：interface AuthenticatorConfig | api/@hms.security.did.d.ts |
| API added | NA | Class Name：AuthenticatorConfig； API declaration：authTypeList: AuthType[]; Difference：authTypeList: AuthType[]; | api/@hms.security.did.d.ts |
| API added | NA | Class Name：AuthenticatorConfig； API declaration：requireBioId?: boolean; Difference：requireBioId?: boolean; | api/@hms.security.did.d.ts |
| API added | NA | Class Name：AuthenticatorConfig； API declaration：authMode?: AuthMode; Difference：authMode?: AuthMode; | api/@hms.security.did.d.ts |
| API added | NA | Class Name：did； API declaration：interface GenerateKeyRequest Difference：interface GenerateKeyRequest | api/@hms.security.did.d.ts |
| API added | NA | Class Name：GenerateKeyRequest； API declaration：keyAlias: string; Difference：keyAlias: string; | api/@hms.security.did.d.ts |
| API added | NA | Class Name：GenerateKeyRequest； API declaration：keyConfig: KeyConfig; Difference：keyConfig: KeyConfig; | api/@hms.security.did.d.ts |
| API added | NA | Class Name：GenerateKeyRequest； API declaration：authenticatorConfig?: AuthenticatorConfig; Difference：authenticatorConfig?: AuthenticatorConfig; | api/@hms.security.did.d.ts |
| API added | NA | Class Name：GenerateKeyRequest； API declaration：extension?: string; Difference：extension?: string; | api/@hms.security.did.d.ts |
| API added | NA | Class Name：did； API declaration：interface GenerateKeyResponse Difference：interface GenerateKeyResponse | api/@hms.security.did.d.ts |
| API added | NA | Class Name：GenerateKeyResponse； API declaration：publicKey: Uint8Array; Difference：publicKey: Uint8Array; | api/@hms.security.did.d.ts |
| API added | NA | Class Name：GenerateKeyResponse； API declaration：bioId?: string; Difference：bioId?: string; | api/@hms.security.did.d.ts |
| API added | NA | Class Name：GenerateKeyResponse； API declaration：certChain: Array<Uint8Array>; Difference：certChain: Array<Uint8Array>; | api/@hms.security.did.d.ts |
| API added | NA | Class Name：GenerateKeyResponse； API declaration：extension?: string; Difference：extension?: string; | api/@hms.security.did.d.ts |
| API added | NA | Class Name：did； API declaration：interface DidKey Difference：interface DidKey | api/@hms.security.did.d.ts |
| API added | NA | Class Name：DidKey； API declaration：keyAlias?: string; Difference：keyAlias?: string; | api/@hms.security.did.d.ts |
| API added | NA | Class Name：DidKey； API declaration：keyId?: string; Difference：keyId?: string; | api/@hms.security.did.d.ts |
| API added | NA | Class Name：did； API declaration：interface ImportDidRequest Difference：interface ImportDidRequest | api/@hms.security.did.d.ts |
| API added | NA | Class Name：ImportDidRequest； API declaration：isUpdate?: boolean; Difference：isUpdate?: boolean; | api/@hms.security.did.d.ts |
| API added | NA | Class Name：ImportDidRequest； API declaration：did: string; Difference：did: string; | api/@hms.security.did.d.ts |
| API added | NA | Class Name：ImportDidRequest； API declaration：didKeyList: DidKey[]; Difference：didKeyList: DidKey[]; | api/@hms.security.did.d.ts |
| API added | NA | Class Name：ImportDidRequest； API declaration：didDoc?: string; Difference：didDoc?: string; | api/@hms.security.did.d.ts |
| API added | NA | Class Name：ImportDidRequest； API declaration：additionalData?: string; Difference：additionalData?: string; | api/@hms.security.did.d.ts |
| API added | NA | Class Name：did； API declaration：interface SignRequest Difference：interface SignRequest | api/@hms.security.did.d.ts |
| API added | NA | Class Name：SignRequest； API declaration：inData: Uint8Array; Difference：inData: Uint8Array; | api/@hms.security.did.d.ts |
| API added | NA | Class Name：SignRequest； API declaration：keyId: string; Difference：keyId: string; | api/@hms.security.did.d.ts |
| API added | NA | Class Name：did； API declaration：interface SignResponse Difference：interface SignResponse | api/@hms.security.did.d.ts |
| API added | NA | Class Name：SignResponse； API declaration：outData: Uint8Array; Difference：outData: Uint8Array; | api/@hms.security.did.d.ts |
| API added | NA | Class Name：SignResponse； API declaration：bioId?: string; Difference：bioId?: string; | api/@hms.security.did.d.ts |
| API added | NA | Class Name：did； API declaration：interface QueryDidConfig Difference：interface QueryDidConfig | api/@hms.security.did.d.ts |
| API added | NA | Class Name：QueryDidConfig； API declaration：requireDidKey?: boolean; Difference：requireDidKey?: boolean; | api/@hms.security.did.d.ts |
| API added | NA | Class Name：QueryDidConfig； API declaration：requireDidDoc?: boolean; Difference：requireDidDoc?: boolean; | api/@hms.security.did.d.ts |
| API added | NA | Class Name：QueryDidConfig； API declaration：requireAdditionalData?: boolean; Difference：requireAdditionalData?: boolean; | api/@hms.security.did.d.ts |
| API added | NA | Class Name：did； API declaration：interface QueryDidRequest Difference：interface QueryDidRequest | api/@hms.security.did.d.ts |
| API added | NA | Class Name：QueryDidRequest； API declaration：did: string; Difference：did: string; | api/@hms.security.did.d.ts |
| API added | NA | Class Name：QueryDidRequest； API declaration：queryDidConfig?: QueryDidConfig; Difference：queryDidConfig?: QueryDidConfig; | api/@hms.security.did.d.ts |
| API added | NA | Class Name：did； API declaration：interface QueryDidResponse Difference：interface QueryDidResponse | api/@hms.security.did.d.ts |
| API added | NA | Class Name：QueryDidResponse； API declaration：didKeyList?: DidKey[]; Difference：didKeyList?: DidKey[]; | api/@hms.security.did.d.ts |
| API added | NA | Class Name：QueryDidResponse； API declaration：didDoc?: string; Difference：didDoc?: string; | api/@hms.security.did.d.ts |
| API added | NA | Class Name：QueryDidResponse； API declaration：additionalData?: string; Difference：additionalData?: string; | api/@hms.security.did.d.ts |
| API added | NA | Class Name：did； API declaration：interface EncryptConfig Difference：interface EncryptConfig | api/@hms.security.did.d.ts |
| API added | NA | Class Name：EncryptConfig； API declaration：cryptoScheme: CryptoScheme; Difference：cryptoScheme: CryptoScheme; | api/@hms.security.did.d.ts |
| API added | NA | Class Name：EncryptConfig； API declaration：encryptKey: Uint8Array; Difference：encryptKey: Uint8Array; | api/@hms.security.did.d.ts |
| API added | NA | Class Name：EncryptConfig； API declaration：keyId?: string; Difference：keyId?: string; | api/@hms.security.did.d.ts |
| API added | NA | Class Name：EncryptConfig； API declaration：algorithm: KeyAlgo; Difference：algorithm: KeyAlgo; | api/@hms.security.did.d.ts |
| API added | NA | Class Name：did； API declaration：interface ApprovalData Difference：interface ApprovalData | api/@hms.security.did.d.ts |
| API added | NA | Class Name：ApprovalData； API declaration：approvalScheme: ApprovalScheme; Difference：approvalScheme: ApprovalScheme; | api/@hms.security.did.d.ts |
| API added | NA | Class Name：ApprovalData； API declaration：data?: string; Difference：data?: string; | api/@hms.security.did.d.ts |
| API added | NA | Class Name：did； API declaration：interface DecryptConfig Difference：interface DecryptConfig | api/@hms.security.did.d.ts |
| API added | NA | Class Name：DecryptConfig； API declaration：cryptoScheme: CryptoScheme; Difference：cryptoScheme: CryptoScheme; | api/@hms.security.did.d.ts |
| API added | NA | Class Name：DecryptConfig； API declaration：keyId: string; Difference：keyId: string; | api/@hms.security.did.d.ts |
| API added | NA | Class Name：DecryptConfig； API declaration：data?: string; Difference：data?: string; | api/@hms.security.did.d.ts |
| API added | NA | Class Name：did； API declaration：interface ApprovalConfig Difference：interface ApprovalConfig | api/@hms.security.did.d.ts |
| API added | NA | Class Name：ApprovalConfig； API declaration：approvalScheme: ApprovalScheme; Difference：approvalScheme: ApprovalScheme; | api/@hms.security.did.d.ts |
| API added | NA | Class Name：ApprovalConfig； API declaration：publicKey: Uint8Array; Difference：publicKey: Uint8Array; | api/@hms.security.did.d.ts |
| API added | NA | Class Name：ApprovalConfig； API declaration：algorithm: KeyAlgo; Difference：algorithm: KeyAlgo; | api/@hms.security.did.d.ts |
| API added | NA | Class Name：did； API declaration：interface CredentialDisplayConfig Difference：interface CredentialDisplayConfig | api/@hms.security.did.d.ts |
| API added | NA | Class Name：CredentialDisplayConfig； API declaration：credentialDisplayName: string; Difference：credentialDisplayName: string; | api/@hms.security.did.d.ts |
| API added | NA | Class Name：CredentialDisplayConfig； API declaration：issuerDisplayName: string; Difference：issuerDisplayName: string; | api/@hms.security.did.d.ts |
| API added | NA | Class Name：CredentialDisplayConfig； API declaration：propertyDisplayName: string; Difference：propertyDisplayName: string; | api/@hms.security.did.d.ts |
| API added | NA | Class Name：did； API declaration：interface AuthConfig Difference：interface AuthConfig | api/@hms.security.did.d.ts |
| API added | NA | Class Name：AuthConfig； API declaration：requireAuth?: boolean; Difference：requireAuth?: boolean; | api/@hms.security.did.d.ts |
| API added | NA | Class Name：did； API declaration：interface CredentialSecurityConfig Difference：interface CredentialSecurityConfig | api/@hms.security.did.d.ts |
| API added | NA | Class Name：CredentialSecurityConfig； API declaration：approvalConfig?: ApprovalConfig; Difference：approvalConfig?: ApprovalConfig; | api/@hms.security.did.d.ts |
| API added | NA | Class Name：CredentialSecurityConfig； API declaration：decryptConfig?: DecryptConfig; Difference：decryptConfig?: DecryptConfig; | api/@hms.security.did.d.ts |
| API added | NA | Class Name：CredentialSecurityConfig； API declaration：authConfig?: AuthConfig; Difference：authConfig?: AuthConfig; | api/@hms.security.did.d.ts |
| API added | NA | Class Name：did； API declaration：interface ImportDigitalCredentialRequest Difference：interface ImportDigitalCredentialRequest | api/@hms.security.did.d.ts |
| API added | NA | Class Name：ImportDigitalCredentialRequest； API declaration：did: string; Difference：did: string; | api/@hms.security.did.d.ts |
| API added | NA | Class Name：ImportDigitalCredentialRequest； API declaration：credentialType?: CredentialType; Difference：credentialType?: CredentialType; | api/@hms.security.did.d.ts |
| API added | NA | Class Name：ImportDigitalCredentialRequest； API declaration：isUpdate?: boolean; Difference：isUpdate?: boolean; | api/@hms.security.did.d.ts |
| API added | NA | Class Name：ImportDigitalCredentialRequest； API declaration：securityConfig?: CredentialSecurityConfig; Difference：securityConfig?: CredentialSecurityConfig; | api/@hms.security.did.d.ts |
| API added | NA | Class Name：ImportDigitalCredentialRequest； API declaration：credentialData: string; Difference：credentialData: string; | api/@hms.security.did.d.ts |
| API added | NA | Class Name：ImportDigitalCredentialRequest； API declaration：displayConfig: CredentialDisplayConfig; Difference：displayConfig: CredentialDisplayConfig; | api/@hms.security.did.d.ts |
| API added | NA | Class Name：ImportDigitalCredentialRequest； API declaration：extension?: string; Difference：extension?: string; | api/@hms.security.did.d.ts |
| API added | NA | Class Name：did； API declaration：interface ImportDigitalCredentialResponse Difference：interface ImportDigitalCredentialResponse | api/@hms.security.did.d.ts |
| API added | NA | Class Name：ImportDigitalCredentialResponse； API declaration：credentialSummary: string; Difference：credentialSummary: string; | api/@hms.security.did.d.ts |
| API added | NA | Class Name：did； API declaration：interface HolderConfig Difference：interface HolderConfig | api/@hms.security.did.d.ts |
| API added | NA | Class Name：HolderConfig； API declaration：holderDid: string; Difference：holderDid: string; | api/@hms.security.did.d.ts |
| API added | NA | Class Name：HolderConfig； API declaration：holderDidKeyId: string; Difference：holderDidKeyId: string; | api/@hms.security.did.d.ts |
| API added | NA | Class Name：did； API declaration：interface CredentialFilter Difference：interface CredentialFilter | api/@hms.security.did.d.ts |
| API added | NA | Class Name：CredentialFilter； API declaration：credentialId?: string; Difference：credentialId?: string; | api/@hms.security.did.d.ts |
| API added | NA | Class Name：CredentialFilter； API declaration：issuerDid?: string; Difference：issuerDid?: string; | api/@hms.security.did.d.ts |
| API added | NA | Class Name：CredentialFilter； API declaration：credentialProvider?: string; Difference：credentialProvider?: string; | api/@hms.security.did.d.ts |
| API added | NA | Class Name：CredentialFilter； API declaration：credentialDisclosurePropertyList?: string[]; Difference：credentialDisclosurePropertyList?: string[]; | api/@hms.security.did.d.ts |
| API added | NA | Class Name：CredentialFilter； API declaration：credentialDisplayConfig?: CredentialDisplayConfig; Difference：credentialDisplayConfig?: CredentialDisplayConfig; | api/@hms.security.did.d.ts |
| API added | NA | Class Name：CredentialFilter； API declaration：extension?: string; Difference：extension?: string; | api/@hms.security.did.d.ts |
| API added | NA | Class Name：did； API declaration：interface PresentDisplayConfig Difference：interface PresentDisplayConfig | api/@hms.security.did.d.ts |
| API added | NA | Class Name：PresentDisplayConfig； API declaration：verifierDisplayName: string; Difference：verifierDisplayName: string; | api/@hms.security.did.d.ts |
| API added | NA | Class Name：PresentDisplayConfig； API declaration：purpose: string; Difference：purpose: string; | api/@hms.security.did.d.ts |
| API added | NA | Class Name：PresentDisplayConfig； API declaration：extension?: string; Difference：extension?: string; | api/@hms.security.did.d.ts |
| API added | NA | Class Name：did； API declaration：interface GetDigitalCredentialRequest Difference：interface GetDigitalCredentialRequest | api/@hms.security.did.d.ts |
| API added | NA | Class Name：GetDigitalCredentialRequest； API declaration：credentialType?: CredentialType; Difference：credentialType?: CredentialType; | api/@hms.security.did.d.ts |
| API added | NA | Class Name：GetDigitalCredentialRequest； API declaration：displayConfig: PresentDisplayConfig; Difference：displayConfig: PresentDisplayConfig; | api/@hms.security.did.d.ts |
| API added | NA | Class Name：GetDigitalCredentialRequest； API declaration：verifierDid?: string; Difference：verifierDid?: string; | api/@hms.security.did.d.ts |
| API added | NA | Class Name：GetDigitalCredentialRequest； API declaration：encryptConfig?: EncryptConfig; Difference：encryptConfig?: EncryptConfig; | api/@hms.security.did.d.ts |
| API added | NA | Class Name：GetDigitalCredentialRequest； API declaration：approvalData?: ApprovalData; Difference：approvalData?: ApprovalData; | api/@hms.security.did.d.ts |
| API added | NA | Class Name：GetDigitalCredentialRequest； API declaration：holderConfigList: HolderConfig[]; Difference：holderConfigList: HolderConfig[]; | api/@hms.security.did.d.ts |
| API added | NA | Class Name：GetDigitalCredentialRequest； API declaration：credentialFilterList?: CredentialFilter[]; Difference：credentialFilterList?: CredentialFilter[]; | api/@hms.security.did.d.ts |
| API added | NA | Class Name：GetDigitalCredentialRequest； API declaration：extension?: string; Difference：extension?: string; | api/@hms.security.did.d.ts |
| API added | NA | Class Name：did； API declaration：interface QueryDigitalCredentialResponse Difference：interface QueryDigitalCredentialResponse | api/@hms.security.did.d.ts |
| API added | NA | Class Name：QueryDigitalCredentialResponse； API declaration：credentialSummaryList: string[]; Difference：credentialSummaryList: string[]; | api/@hms.security.did.d.ts |
| API added | NA | Class Name：did； API declaration：interface GetDigitalCredentialResponse Difference：interface GetDigitalCredentialResponse | api/@hms.security.did.d.ts |
| API added | NA | Class Name：GetDigitalCredentialResponse； API declaration：credentialData: string; Difference：credentialData: string; | api/@hms.security.did.d.ts |
| API added | NA | Class Name：GetDigitalCredentialResponse； API declaration：bioId?: string; Difference：bioId?: string; | api/@hms.security.did.d.ts |
| API added | NA | Class Name：did； API declaration：function generateKey(context: common.Context, generateKeyRequest: GenerateKeyRequest): Promise<GenerateKeyResponse>; Difference：function generateKey(context: common.Context, generateKeyRequest: GenerateKeyRequest): Promise<GenerateKeyResponse>; | api/@hms.security.did.d.ts |
| API added | NA | Class Name：did； API declaration：function importDid(context: common.Context, importDidRequest: ImportDidRequest): Promise<void>; Difference：function importDid(context: common.Context, importDidRequest: ImportDidRequest): Promise<void>; | api/@hms.security.did.d.ts |
| API added | NA | Class Name：did； API declaration：function queryDid(context: common.Context, queryDidRequest: QueryDidRequest): Promise<QueryDidResponse>; Difference：function queryDid(context: common.Context, queryDidRequest: QueryDidRequest): Promise<QueryDidResponse>; | api/@hms.security.did.d.ts |
| API added | NA | Class Name：did； API declaration：function deleteDid(context: common.Context, did: string): Promise<void>; Difference：function deleteDid(context: common.Context, did: string): Promise<void>; | api/@hms.security.did.d.ts |
| API added | NA | Class Name：did； API declaration：function sign(context: common.Context, signRequest: SignRequest): Promise<SignResponse>; Difference：function sign(context: common.Context, signRequest: SignRequest): Promise<SignResponse>; | api/@hms.security.did.d.ts |
| API added | NA | Class Name：did； API declaration：function importDigitalCredential(context: common.Context, importDigitalCredentialRequest: ImportDigitalCredentialRequest): Promise<ImportDigitalCredentialResponse>; Difference：function importDigitalCredential(context: common.Context, importDigitalCredentialRequest: ImportDigitalCredentialRequest): Promise<ImportDigitalCredentialResponse>; | api/@hms.security.did.d.ts |
| API added | NA | Class Name：did； API declaration：function queryDigitalCredential(context: common.Context, did?: string, credentialId?: string): Promise<QueryDigitalCredentialResponse>; Difference：function queryDigitalCredential(context: common.Context, did?: string, credentialId?: string): Promise<QueryDigitalCredentialResponse>; | api/@hms.security.did.d.ts |
| API added | NA | Class Name：did； API declaration：function deleteDigitalCredential(context: common.Context, did?: string, credentialId?: string): Promise<void>; Difference：function deleteDigitalCredential(context: common.Context, did?: string, credentialId?: string): Promise<void>; | api/@hms.security.did.d.ts |
| API added | NA | Class Name：did； API declaration：function getDigitalCredential(context: common.Context, getDigitalCredentialRequest: GetDigitalCredentialRequest): Promise<GetDigitalCredentialResponse>; Difference：function getDigitalCredential(context: common.Context, getDigitalCredentialRequest: GetDigitalCredentialRequest): Promise<GetDigitalCredentialResponse>; | api/@hms.security.did.d.ts |
| API added | NA | Class Name：ClientCapability； API declaration：EXTENSION_LARGEBLOB = 'extension:largeblob' Difference：EXTENSION_LARGEBLOB = 'extension:largeblob' | api/@hms.security.fido2.d.ts |
| Addedkit | Class Name：global； API declaration： Difference：NA | Class Name：global； API declaration：api@hms.security.did.d.ts Difference：OnlineAuthenticationKit | api/@hms.security.did.d.ts |
