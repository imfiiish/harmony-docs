---
title: "Online Authentication Kit"
source: https://developer.huawei.com/consumer/en/doc/doccenter-release-notes/js-apidiff-onlineauthenticationkit-7002
fileName: js-apidiff-onlineauthenticationkit-7002
lang: en
section: "Release Notes > HarmonyOS Version > Latest Version (26.0.0) > 26.0.0 > OS Capabilities > API Change List > APIs Introduced in 26.0.0 Beta2"
updated: "2026-09-14 03:12:06"
---
# Online Authentication Kit

| Change Type | Old Version | New Version | d.ts File |
| --- | --- | --- | --- |
| Error code added | Class Name：did； API declaration：function importDigitalCredential(context: common.Context, importDigitalCredentialRequest: ImportDigitalCredentialRequest): Promise<ImportDigitalCredentialResponse>; Difference：NA | Class Name：did； API declaration：function importDigitalCredential(context: common.Context, importDigitalCredentialRequest: ImportDigitalCredentialRequest): Promise<ImportDigitalCredentialResponse>; Difference：201 | api/@hms.security.did.d.ts |
| Error code added | Class Name：did； API declaration：function deleteDigitalCredential(context: common.Context, did?: string, credentialId?: string): Promise<void>; Difference：NA | Class Name：did； API declaration：function deleteDigitalCredential(context: common.Context, did?: string, credentialId?: string): Promise<void>; Difference：201 | api/@hms.security.did.d.ts |
| Error code added | Class Name：fido； API declaration：function processUAFOperation(context: common.Context, uafRequest: UAFMessage, channelBindings?: ChannelBinding): Promise<UAFMessage>; Difference：NA | Class Name：fido； API declaration：function processUAFOperation(context: common.Context, uafRequest: UAFMessage, channelBindings?: ChannelBinding): Promise<UAFMessage>; Difference：1005900018 | api/@hms.security.fido.d.ts |
| Error code added | Class Name：fido2； API declaration：function getClientCapabilities(context: common.Context): Promise<Map<ClientCapability, boolean>>; Difference：NA | Class Name：fido2； API declaration：function getClientCapabilities(context: common.Context): Promise<Map<ClientCapability, boolean>>; Difference：1021300009 | api/@hms.security.fido2.d.ts |
| Error code added | Class Name：fido2； API declaration：function getPlatformAuthenticators(context: common.Context): Promise<Array<AuthenticatorMetadata>>; Difference：NA | Class Name：fido2； API declaration：function getPlatformAuthenticators(context: common.Context): Promise<Array<AuthenticatorMetadata>>; Difference：1021300009 | api/@hms.security.fido2.d.ts |
| Error code added | Class Name：fido2； API declaration：function authenticate(context: common.Context, options: CredentialRequestOptions, tokenBinding?: TokenBinding): Promise<PublicKeyAssertionCredential>; Difference：NA | Class Name：fido2； API declaration：function authenticate(context: common.Context, options: CredentialRequestOptions, tokenBinding?: TokenBinding): Promise<PublicKeyAssertionCredential>; Difference：1021300013 | api/@hms.security.fido2.d.ts |
| Permission changed | Class Name：did； API declaration：function importDigitalCredential(context: common.Context, importDigitalCredentialRequest: ImportDigitalCredentialRequest): Promise<ImportDigitalCredentialResponse>; Difference：NA | Class Name：did； API declaration：function importDigitalCredential(context: common.Context, importDigitalCredentialRequest: ImportDigitalCredentialRequest): Promise<ImportDigitalCredentialResponse>; Difference：ohos.permission.ACCESS_DIGITAL_IDENTITY | api/@hms.security.did.d.ts |
| Permission changed | Class Name：did； API declaration：function deleteDigitalCredential(context: common.Context, did?: string, credentialId?: string): Promise<void>; Difference：NA | Class Name：did； API declaration：function deleteDigitalCredential(context: common.Context, did?: string, credentialId?: string): Promise<void>; Difference：ohos.permission.ACCESS_DIGITAL_IDENTITY | api/@hms.security.did.d.ts |
| API added | NA | Class Name：CredentialFilter； API declaration：credentialCategory?: string; Difference：credentialCategory?: string; | api/@hms.security.did.d.ts |
| API added | NA | Class Name：ClientCapability； API declaration：EXTENSION_AUTH_TYPE_LIST = 'extension:authTypeList' Difference：EXTENSION_AUTH_TYPE_LIST = 'extension:authTypeList' | api/@hms.security.fido2.d.ts |
