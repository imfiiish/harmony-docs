---
title: "Online Authentication Kit"
source: https://developer.huawei.com/consumer/en/doc/doccenter-release-notes/js-apidiff-onlineauthenticationkit-6001
fileName: js-apidiff-onlineauthenticationkit-6001
lang: en
section: "Release Notes > HarmonyOS Version > More Versions > 6.0.0(20) > OS Capabilities > API Change List > APIs Introduced in 6.0.0(20) Beta1"
updated: "2026-09-14 03:12:13"
---
# Online Authentication Kit

| Change Type | Old Version | New Version | d.ts File |
| --- | --- | --- | --- |
| API added | NA | Class Name: global; API declaration: declare namespace fido2 Difference: declare namespace fido2 | api/@hms.security.fido2.d.ts |
| API added | NA | Class Name: fido2; API declaration: interface AuthenticatorAttestationResponse Difference: interface AuthenticatorAttestationResponse | api/@hms.security.fido2.d.ts |
| API added | NA | Class Name: AuthenticatorAttestationResponse; API declaration: readonly attestationObject: Uint8Array; Difference: readonly attestationObject: Uint8Array; | api/@hms.security.fido2.d.ts |
| API added | NA | Class Name: AuthenticatorAttestationResponse; API declaration: readonly clientDataJson: Uint8Array; Difference: readonly clientDataJson: Uint8Array; | api/@hms.security.fido2.d.ts |
| API added | NA | Class Name: AuthenticatorAttestationResponse; API declaration: publicKeyAlgorithm: Algorithm; Difference: publicKeyAlgorithm: Algorithm; | api/@hms.security.fido2.d.ts |
| API added | NA | Class Name: AuthenticatorAttestationResponse; API declaration: publicKey?: Uint8Array; Difference: publicKey?: Uint8Array; | api/@hms.security.fido2.d.ts |
| API added | NA | Class Name: AuthenticatorAttestationResponse; API declaration: authenticatorData: Uint8Array; Difference: authenticatorData: Uint8Array; | api/@hms.security.fido2.d.ts |
| API added | NA | Class Name: AuthenticatorAttestationResponse; API declaration: transports: string[]; Difference: transports: string[]; | api/@hms.security.fido2.d.ts |
| API added | NA | Class Name: fido2; API declaration: interface AuthenticatorAttestationResponseJson Difference: interface AuthenticatorAttestationResponseJson | api/@hms.security.fido2.d.ts |
| API added | NA | Class Name: AuthenticatorAttestationResponseJson; API declaration: clientDataJson: string; Difference: clientDataJson: string; | api/@hms.security.fido2.d.ts |
| API added | NA | Class Name: AuthenticatorAttestationResponseJson; API declaration: authenticatorData: string; Difference: authenticatorData: string; | api/@hms.security.fido2.d.ts |
| API added | NA | Class Name: AuthenticatorAttestationResponseJson; API declaration: transports: Array<string>; Difference: transports: Array<string>; | api/@hms.security.fido2.d.ts |
| API added | NA | Class Name: AuthenticatorAttestationResponseJson; API declaration: publicKey?: string; Difference: publicKey?: string; | api/@hms.security.fido2.d.ts |
| API added | NA | Class Name: AuthenticatorAttestationResponseJson; API declaration: publicKeyAlgorithm: Algorithm; Difference: publicKeyAlgorithm: Algorithm; | api/@hms.security.fido2.d.ts |
| API added | NA | Class Name: AuthenticatorAttestationResponseJson; API declaration: attestationObject: string; Difference: attestationObject: string; | api/@hms.security.fido2.d.ts |
| API added | NA | Class Name: fido2; API declaration: interface AuthenticationExtensionsClientOutputsJson Difference: interface AuthenticationExtensionsClientOutputsJson | api/@hms.security.fido2.d.ts |
| API added | NA | Class Name: fido2; API declaration: interface AuthenticatorAssertionResponseJson Difference: interface AuthenticatorAssertionResponseJson | api/@hms.security.fido2.d.ts |
| API added | NA | Class Name: AuthenticatorAssertionResponseJson; API declaration: clientDataJson: string; Difference: clientDataJson: string; | api/@hms.security.fido2.d.ts |
| API added | NA | Class Name: AuthenticatorAssertionResponseJson; API declaration: authenticatorData: string; Difference: authenticatorData: string; | api/@hms.security.fido2.d.ts |
| API added | NA | Class Name: AuthenticatorAssertionResponseJson; API declaration: signature: string; Difference: signature: string; | api/@hms.security.fido2.d.ts |
| API added | NA | Class Name: AuthenticatorAssertionResponseJson; API declaration: userHandle?: string; Difference: userHandle?: string; | api/@hms.security.fido2.d.ts |
| API added | NA | Class Name: fido2; API declaration: interface AuthenticatorAssertionResponse Difference: interface AuthenticatorAssertionResponse | api/@hms.security.fido2.d.ts |
| API added | NA | Class Name: AuthenticatorAssertionResponse; API declaration: readonly authenticatorData: Uint8Array; Difference: readonly authenticatorData: Uint8Array; | api/@hms.security.fido2.d.ts |
| API added | NA | Class Name: AuthenticatorAssertionResponse; API declaration: readonly signature: Uint8Array; Difference: readonly signature: Uint8Array; | api/@hms.security.fido2.d.ts |
| API added | NA | Class Name: AuthenticatorAssertionResponse; API declaration: readonly userHandle?: Uint8Array; Difference: readonly userHandle?: Uint8Array; | api/@hms.security.fido2.d.ts |
| API added | NA | Class Name: AuthenticatorAssertionResponse; API declaration: readonly clientDataJson: Uint8Array; Difference: readonly clientDataJson: Uint8Array; | api/@hms.security.fido2.d.ts |
| API added | NA | Class Name: fido2; API declaration: interface AuthenticationExtensionsClientOutputs Difference: interface AuthenticationExtensionsClientOutputs | api/@hms.security.fido2.d.ts |
| API added | NA | Class Name: fido2; API declaration: interface PublicKeyAttestationCredential Difference: interface PublicKeyAttestationCredential | api/@hms.security.fido2.d.ts |
| API added | NA | Class Name: PublicKeyAttestationCredential; API declaration: readonly rawId: Uint8Array; Difference: readonly rawId: Uint8Array; | api/@hms.security.fido2.d.ts |
| API added | NA | Class Name: PublicKeyAttestationCredential; API declaration: readonly response: AuthenticatorAttestationResponse; Difference: readonly response: AuthenticatorAttestationResponse; | api/@hms.security.fido2.d.ts |
| API added | NA | Class Name: PublicKeyAttestationCredential; API declaration: readonly authenticatorAttachment?: AuthenticatorAttachment; Difference: readonly authenticatorAttachment?: AuthenticatorAttachment; | api/@hms.security.fido2.d.ts |
| API added | NA | Class Name: PublicKeyAttestationCredential; API declaration: readonly id: string; Difference: readonly id: string; | api/@hms.security.fido2.d.ts |
| API added | NA | Class Name: PublicKeyAttestationCredential; API declaration: readonly type: string; Difference: readonly type: string; | api/@hms.security.fido2.d.ts |
| API added | NA | Class Name: PublicKeyAttestationCredential; API declaration: readonly clientExtensionResults: AuthenticationExtensionsClientOutputs; Difference: readonly clientExtensionResults: AuthenticationExtensionsClientOutputs; | api/@hms.security.fido2.d.ts |
| API added | NA | Class Name: PublicKeyAttestationCredential; API declaration: registrationResponseJson: RegistrationResponseJson; Difference: registrationResponseJson: RegistrationResponseJson; | api/@hms.security.fido2.d.ts |
| API added | NA | Class Name: fido2; API declaration: interface RegistrationResponseJson Difference: interface RegistrationResponseJson | api/@hms.security.fido2.d.ts |
| API added | NA | Class Name: RegistrationResponseJson; API declaration: id: string; Difference: id: string; | api/@hms.security.fido2.d.ts |
| API added | NA | Class Name: RegistrationResponseJson; API declaration: rawId: string; Difference: rawId: string; | api/@hms.security.fido2.d.ts |
| API added | NA | Class Name: RegistrationResponseJson; API declaration: response: AuthenticatorAttestationResponseJson; Difference: response: AuthenticatorAttestationResponseJson; | api/@hms.security.fido2.d.ts |
| API added | NA | Class Name: RegistrationResponseJson; API declaration: authenticatorAttachment?: string; Difference: authenticatorAttachment?: string; | api/@hms.security.fido2.d.ts |
| API added | NA | Class Name: RegistrationResponseJson; API declaration: clientExtensionResults: AuthenticationExtensionsClientOutputsJson; Difference: clientExtensionResults: AuthenticationExtensionsClientOutputsJson; | api/@hms.security.fido2.d.ts |
| API added | NA | Class Name: RegistrationResponseJson; API declaration: type: string; Difference: type: string; | api/@hms.security.fido2.d.ts |
| API added | NA | Class Name: fido2; API declaration: interface PublicKeyCredentialRequestOptions Difference: interface PublicKeyCredentialRequestOptions | api/@hms.security.fido2.d.ts |
| API added | NA | Class Name: PublicKeyCredentialRequestOptions; API declaration: challenge: Uint8Array; Difference: challenge: Uint8Array; | api/@hms.security.fido2.d.ts |
| API added | NA | Class Name: PublicKeyCredentialRequestOptions; API declaration: timeout?: number; Difference: timeout?: number; | api/@hms.security.fido2.d.ts |
| API added | NA | Class Name: PublicKeyCredentialRequestOptions; API declaration: rpId?: string; Difference: rpId?: string; | api/@hms.security.fido2.d.ts |
| API added | NA | Class Name: PublicKeyCredentialRequestOptions; API declaration: allowCredentials?: Array<PublicKeyCredentialDescriptor>; Difference: allowCredentials?: Array<PublicKeyCredentialDescriptor>; | api/@hms.security.fido2.d.ts |
| API added | NA | Class Name: PublicKeyCredentialRequestOptions; API declaration: userVerification?: UserVerificationRequirement; Difference: userVerification?: UserVerificationRequirement; | api/@hms.security.fido2.d.ts |
| API added | NA | Class Name: PublicKeyCredentialRequestOptions; API declaration: hints?: Array<PublicKeyCredentialHint>; Difference: hints?: Array<PublicKeyCredentialHint>; | api/@hms.security.fido2.d.ts |
| API added | NA | Class Name: PublicKeyCredentialRequestOptions; API declaration: extensions?: Map<string, Object>; Difference: extensions?: Map<string, Object>; | api/@hms.security.fido2.d.ts |
| API added | NA | Class Name: fido2; API declaration: interface PublicKeyAssertionCredential Difference: interface PublicKeyAssertionCredential | api/@hms.security.fido2.d.ts |
| API added | NA | Class Name: PublicKeyAssertionCredential; API declaration: readonly rawId: Uint8Array; Difference: readonly rawId: Uint8Array; | api/@hms.security.fido2.d.ts |
| API added | NA | Class Name: PublicKeyAssertionCredential; API declaration: readonly response: AuthenticatorAssertionResponse; Difference: readonly response: AuthenticatorAssertionResponse; | api/@hms.security.fido2.d.ts |
| API added | NA | Class Name: PublicKeyAssertionCredential; API declaration: readonly authenticatorAttachment?: AuthenticatorAttachment; Difference: readonly authenticatorAttachment?: AuthenticatorAttachment; | api/@hms.security.fido2.d.ts |
| API added | NA | Class Name: PublicKeyAssertionCredential; API declaration: readonly id: string; Difference: readonly id: string; | api/@hms.security.fido2.d.ts |
| API added | NA | Class Name: PublicKeyAssertionCredential; API declaration: readonly type: string; Difference: readonly type: string; | api/@hms.security.fido2.d.ts |
| API added | NA | Class Name: PublicKeyAssertionCredential; API declaration: clientExtensionResults: AuthenticationExtensionsClientOutputs; Difference: clientExtensionResults: AuthenticationExtensionsClientOutputs; | api/@hms.security.fido2.d.ts |
| API added | NA | Class Name: PublicKeyAssertionCredential; API declaration: authenticationResponseJson: AuthenticationResponseJson; Difference: authenticationResponseJson: AuthenticationResponseJson; | api/@hms.security.fido2.d.ts |
| API added | NA | Class Name: fido2; API declaration: interface AuthenticationResponseJson Difference: interface AuthenticationResponseJson | api/@hms.security.fido2.d.ts |
| API added | NA | Class Name: AuthenticationResponseJson; API declaration: id: string; Difference: id: string; | api/@hms.security.fido2.d.ts |
| API added | NA | Class Name: AuthenticationResponseJson; API declaration: rawId: string; Difference: rawId: string; | api/@hms.security.fido2.d.ts |
| API added | NA | Class Name: AuthenticationResponseJson; API declaration: response: AuthenticatorAssertionResponseJson; Difference: response: AuthenticatorAssertionResponseJson; | api/@hms.security.fido2.d.ts |
| API added | NA | Class Name: AuthenticationResponseJson; API declaration: authenticatorAttachment?: string; Difference: authenticatorAttachment?: string; | api/@hms.security.fido2.d.ts |
| API added | NA | Class Name: AuthenticationResponseJson; API declaration: clientExtensionResults: AuthenticationExtensionsClientOutputsJson; Difference: clientExtensionResults: AuthenticationExtensionsClientOutputsJson; | api/@hms.security.fido2.d.ts |
| API added | NA | Class Name: AuthenticationResponseJson; API declaration: type: string; Difference: type: string; | api/@hms.security.fido2.d.ts |
| API added | NA | Class Name: fido2; API declaration: enum CredentialMediationRequirement Difference: enum CredentialMediationRequirement | api/@hms.security.fido2.d.ts |
| API added | NA | Class Name: CredentialMediationRequirement; API declaration: SILENT = 'silent' Difference: SILENT = 'silent' | api/@hms.security.fido2.d.ts |
| API added | NA | Class Name: CredentialMediationRequirement; API declaration: OPTIONAL = 'optional' Difference: OPTIONAL = 'optional' | api/@hms.security.fido2.d.ts |
| API added | NA | Class Name: CredentialMediationRequirement; API declaration: CONDITIONAL = 'conditional' Difference: CONDITIONAL = 'conditional' | api/@hms.security.fido2.d.ts |
| API added | NA | Class Name: CredentialMediationRequirement; API declaration: REQUIRED = 'required' Difference: REQUIRED = 'required' | api/@hms.security.fido2.d.ts |
| API added | NA | Class Name: fido2; API declaration: interface CredentialCreationOptions Difference: interface CredentialCreationOptions | api/@hms.security.fido2.d.ts |
| API added | NA | Class Name: CredentialCreationOptions; API declaration: mediation?: CredentialMediationRequirement; Difference: mediation?: CredentialMediationRequirement; | api/@hms.security.fido2.d.ts |
| API added | NA | Class Name: CredentialCreationOptions; API declaration: publicKey: PublicKeyCredentialCreationOptions; Difference: publicKey: PublicKeyCredentialCreationOptions; | api/@hms.security.fido2.d.ts |
| API added | NA | Class Name: fido2; API declaration: interface CredentialRequestOptions Difference: interface CredentialRequestOptions | api/@hms.security.fido2.d.ts |
| API added | NA | Class Name: CredentialRequestOptions; API declaration: mediation?: CredentialMediationRequirement; Difference: mediation?: CredentialMediationRequirement; | api/@hms.security.fido2.d.ts |
| API added | NA | Class Name: CredentialRequestOptions; API declaration: publicKey: PublicKeyCredentialRequestOptions; Difference: publicKey: PublicKeyCredentialRequestOptions; | api/@hms.security.fido2.d.ts |
| API added | NA | Class Name: fido2; API declaration: enum TokenBindingStatus Difference: enum TokenBindingStatus | api/@hms.security.fido2.d.ts |
| API added | NA | Class Name: TokenBindingStatus; API declaration: PRESENT = 'present' Difference: PRESENT = 'present' | api/@hms.security.fido2.d.ts |
| API added | NA | Class Name: TokenBindingStatus; API declaration: SUPPORTED = 'supported' Difference: SUPPORTED = 'supported' | api/@hms.security.fido2.d.ts |
| API added | NA | Class Name: fido2; API declaration: interface TokenBinding Difference: interface TokenBinding | api/@hms.security.fido2.d.ts |
| API added | NA | Class Name: TokenBinding; API declaration: status: TokenBindingStatus; Difference: status: TokenBindingStatus; | api/@hms.security.fido2.d.ts |
| API added | NA | Class Name: TokenBinding; API declaration: id: string; Difference: id: string; | api/@hms.security.fido2.d.ts |
| API added | NA | Class Name: fido2; API declaration: enum AttestationConveyancePreference Difference: enum AttestationConveyancePreference | api/@hms.security.fido2.d.ts |
| API added | NA | Class Name: AttestationConveyancePreference; API declaration: NONE = 'none' Difference: NONE = 'none' | api/@hms.security.fido2.d.ts |
| API added | NA | Class Name: AttestationConveyancePreference; API declaration: INDIRECT = 'indirect' Difference: INDIRECT = 'indirect' | api/@hms.security.fido2.d.ts |
| API added | NA | Class Name: AttestationConveyancePreference; API declaration: DIRECT = 'direct' Difference: DIRECT = 'direct' | api/@hms.security.fido2.d.ts |
| API added | NA | Class Name: AttestationConveyancePreference; API declaration: ENTERPRISE = 'enterprise' Difference: ENTERPRISE = 'enterprise' | api/@hms.security.fido2.d.ts |
| API added | NA | Class Name: fido2; API declaration: enum UserVerificationRequirement Difference: enum UserVerificationRequirement | api/@hms.security.fido2.d.ts |
| API added | NA | Class Name: UserVerificationRequirement; API declaration: REQUIRED = 'required' Difference: REQUIRED = 'required' | api/@hms.security.fido2.d.ts |
| API added | NA | Class Name: UserVerificationRequirement; API declaration: PREFERRED = 'preferred' Difference: PREFERRED = 'preferred' | api/@hms.security.fido2.d.ts |
| API added | NA | Class Name: UserVerificationRequirement; API declaration: DISCOURAGED = 'discouraged' Difference: DISCOURAGED = 'discouraged' | api/@hms.security.fido2.d.ts |
| API added | NA | Class Name: fido2; API declaration: enum ResidentKeyRequirement Difference: enum ResidentKeyRequirement | api/@hms.security.fido2.d.ts |
| API added | NA | Class Name: ResidentKeyRequirement; API declaration: DISCOURAGED = 'discouraged' Difference: DISCOURAGED = 'discouraged' | api/@hms.security.fido2.d.ts |
| API added | NA | Class Name: ResidentKeyRequirement; API declaration: PREFERRED = 'preferred' Difference: PREFERRED = 'preferred' | api/@hms.security.fido2.d.ts |
| API added | NA | Class Name: ResidentKeyRequirement; API declaration: REQUIRED = 'required' Difference: REQUIRED = 'required' | api/@hms.security.fido2.d.ts |
| API added | NA | Class Name: fido2; API declaration: enum AuthenticatorAttachment Difference: enum AuthenticatorAttachment | api/@hms.security.fido2.d.ts |
| API added | NA | Class Name: AuthenticatorAttachment; API declaration: PLATFORM = 'platform' Difference: PLATFORM = 'platform' | api/@hms.security.fido2.d.ts |
| API added | NA | Class Name: AuthenticatorAttachment; API declaration: CROSS_PLATFORM = 'cross-platform' Difference: CROSS_PLATFORM = 'cross-platform' | api/@hms.security.fido2.d.ts |
| API added | NA | Class Name: fido2; API declaration: interface AuthenticatorSelectionCriteria Difference: interface AuthenticatorSelectionCriteria | api/@hms.security.fido2.d.ts |
| API added | NA | Class Name: AuthenticatorSelectionCriteria; API declaration: authenticatorAttachment?: AuthenticatorAttachment; Difference: authenticatorAttachment?: AuthenticatorAttachment; | api/@hms.security.fido2.d.ts |
| API added | NA | Class Name: AuthenticatorSelectionCriteria; API declaration: residentKey?: string; Difference: residentKey?: string; | api/@hms.security.fido2.d.ts |
| API added | NA | Class Name: AuthenticatorSelectionCriteria; API declaration: requireResidentKey?: boolean; Difference: requireResidentKey?: boolean; | api/@hms.security.fido2.d.ts |
| API added | NA | Class Name: AuthenticatorSelectionCriteria; API declaration: userVerification?: UserVerificationRequirement; Difference: userVerification?: UserVerificationRequirement; | api/@hms.security.fido2.d.ts |
| API added | NA | Class Name: fido2; API declaration: enum AuthenticatorTransport Difference: enum AuthenticatorTransport | api/@hms.security.fido2.d.ts |
| API added | NA | Class Name: AuthenticatorTransport; API declaration: USB = 'usb' Difference: USB = 'usb' | api/@hms.security.fido2.d.ts |
| API added | NA | Class Name: AuthenticatorTransport; API declaration: NFC = 'nfc' Difference: NFC = 'nfc' | api/@hms.security.fido2.d.ts |
| API added | NA | Class Name: AuthenticatorTransport; API declaration: BLE = 'ble' Difference: BLE = 'ble' | api/@hms.security.fido2.d.ts |
| API added | NA | Class Name: AuthenticatorTransport; API declaration: SMART_CARD = 'smart-card' Difference: SMART_CARD = 'smart-card' | api/@hms.security.fido2.d.ts |
| API added | NA | Class Name: AuthenticatorTransport; API declaration: HYBRID = 'hybrid' Difference: HYBRID = 'hybrid' | api/@hms.security.fido2.d.ts |
| API added | NA | Class Name: AuthenticatorTransport; API declaration: INTERNAL = 'internal' Difference: INTERNAL = 'internal' | api/@hms.security.fido2.d.ts |
| API added | NA | Class Name: fido2; API declaration: interface PublicKeyCredentialDescriptor Difference: interface PublicKeyCredentialDescriptor | api/@hms.security.fido2.d.ts |
| API added | NA | Class Name: PublicKeyCredentialDescriptor; API declaration: type: PublicKeyCredentialType; Difference: type: PublicKeyCredentialType; | api/@hms.security.fido2.d.ts |
| API added | NA | Class Name: PublicKeyCredentialDescriptor; API declaration: id: Uint8Array; Difference: id: Uint8Array; | api/@hms.security.fido2.d.ts |
| API added | NA | Class Name: PublicKeyCredentialDescriptor; API declaration: transports?: Array<AuthenticatorTransport>; Difference: transports?: Array<AuthenticatorTransport>; | api/@hms.security.fido2.d.ts |
| API added | NA | Class Name: fido2; API declaration: enum Algorithm Difference: enum Algorithm | api/@hms.security.fido2.d.ts |
| API added | NA | Class Name: Algorithm; API declaration: ES256 = -7 Difference: ES256 = -7 | api/@hms.security.fido2.d.ts |
| API added | NA | Class Name: Algorithm; API declaration: ES384 = -35 Difference: ES384 = -35 | api/@hms.security.fido2.d.ts |
| API added | NA | Class Name: Algorithm; API declaration: ES512 = -36 Difference: ES512 = -36 | api/@hms.security.fido2.d.ts |
| API added | NA | Class Name: Algorithm; API declaration: RS256 = -257 Difference: RS256 = -257 | api/@hms.security.fido2.d.ts |
| API added | NA | Class Name: Algorithm; API declaration: RS384 = -258 Difference: RS384 = -258 | api/@hms.security.fido2.d.ts |
| API added | NA | Class Name: Algorithm; API declaration: RS512 = -259 Difference: RS512 = -259 | api/@hms.security.fido2.d.ts |
| API added | NA | Class Name: Algorithm; API declaration: PS256 = -37 Difference: PS256 = -37 | api/@hms.security.fido2.d.ts |
| API added | NA | Class Name: Algorithm; API declaration: PS384 = -38 Difference: PS384 = -38 | api/@hms.security.fido2.d.ts |
| API added | NA | Class Name: Algorithm; API declaration: PS512 = -39 Difference: PS512 = -39 | api/@hms.security.fido2.d.ts |
| API added | NA | Class Name: fido2; API declaration: enum PublicKeyCredentialHint Difference: enum PublicKeyCredentialHint | api/@hms.security.fido2.d.ts |
| API added | NA | Class Name: PublicKeyCredentialHint; API declaration: SECURITY_KEY = 'security-key' Difference: SECURITY_KEY = 'security-key' | api/@hms.security.fido2.d.ts |
| API added | NA | Class Name: PublicKeyCredentialHint; API declaration: CLIENT_DEVICE = 'client-device' Difference: CLIENT_DEVICE = 'client-device' | api/@hms.security.fido2.d.ts |
| API added | NA | Class Name: PublicKeyCredentialHint; API declaration: HYBRID = 'hybrid' Difference: HYBRID = 'hybrid' | api/@hms.security.fido2.d.ts |
| API added | NA | Class Name: fido2; API declaration: enum PublicKeyCredentialType Difference: enum PublicKeyCredentialType | api/@hms.security.fido2.d.ts |
| API added | NA | Class Name: PublicKeyCredentialType; API declaration: PUBLIC_KEY = 'public-key' Difference: PUBLIC_KEY = 'public-key' | api/@hms.security.fido2.d.ts |
| API added | NA | Class Name: fido2; API declaration: interface PublicKeyCredentialParameters Difference: interface PublicKeyCredentialParameters | api/@hms.security.fido2.d.ts |
| API added | NA | Class Name: PublicKeyCredentialParameters; API declaration: type: PublicKeyCredentialType; Difference: type: PublicKeyCredentialType; | api/@hms.security.fido2.d.ts |
| API added | NA | Class Name: PublicKeyCredentialParameters; API declaration: alg: Algorithm; Difference: alg: Algorithm; | api/@hms.security.fido2.d.ts |
| API added | NA | Class Name: fido2; API declaration: interface PublicKeyCredentialUserEntity Difference: interface PublicKeyCredentialUserEntity | api/@hms.security.fido2.d.ts |
| API added | NA | Class Name: PublicKeyCredentialUserEntity; API declaration: id: Uint8Array; Difference: id: Uint8Array; | api/@hms.security.fido2.d.ts |
| API added | NA | Class Name: PublicKeyCredentialUserEntity; API declaration: displayName: string; Difference: displayName: string; | api/@hms.security.fido2.d.ts |
| API added | NA | Class Name: PublicKeyCredentialUserEntity; API declaration: name: string; Difference: name: string; | api/@hms.security.fido2.d.ts |
| API added | NA | Class Name: fido2; API declaration: interface PublicKeyCredentialRpEntity Difference: interface PublicKeyCredentialRpEntity | api/@hms.security.fido2.d.ts |
| API added | NA | Class Name: PublicKeyCredentialRpEntity; API declaration: id?: string; Difference: id?: string; | api/@hms.security.fido2.d.ts |
| API added | NA | Class Name: PublicKeyCredentialRpEntity; API declaration: name: string; Difference: name: string; | api/@hms.security.fido2.d.ts |
| API added | NA | Class Name: fido2; API declaration: interface PublicKeyCredentialCreationOptions Difference: interface PublicKeyCredentialCreationOptions | api/@hms.security.fido2.d.ts |
| API added | NA | Class Name: PublicKeyCredentialCreationOptions; API declaration: rp: PublicKeyCredentialRpEntity; Difference: rp: PublicKeyCredentialRpEntity; | api/@hms.security.fido2.d.ts |
| API added | NA | Class Name: PublicKeyCredentialCreationOptions; API declaration: user: PublicKeyCredentialUserEntity; Difference: user: PublicKeyCredentialUserEntity; | api/@hms.security.fido2.d.ts |
| API added | NA | Class Name: PublicKeyCredentialCreationOptions; API declaration: challenge: Uint8Array; Difference: challenge: Uint8Array; | api/@hms.security.fido2.d.ts |
| API added | NA | Class Name: PublicKeyCredentialCreationOptions; API declaration: pubKeyCredParams: Array<PublicKeyCredentialParameters>; Difference: pubKeyCredParams: Array<PublicKeyCredentialParameters>; | api/@hms.security.fido2.d.ts |
| API added | NA | Class Name: PublicKeyCredentialCreationOptions; API declaration: timeout?: number; Difference: timeout?: number; | api/@hms.security.fido2.d.ts |
| API added | NA | Class Name: PublicKeyCredentialCreationOptions; API declaration: excludeCredentials?: Array<PublicKeyCredentialDescriptor>; Difference: excludeCredentials?: Array<PublicKeyCredentialDescriptor>; | api/@hms.security.fido2.d.ts |
| API added | NA | Class Name: PublicKeyCredentialCreationOptions; API declaration: authenticatorSelection?: AuthenticatorSelectionCriteria; Difference: authenticatorSelection?: AuthenticatorSelectionCriteria; | api/@hms.security.fido2.d.ts |
| API added | NA | Class Name: PublicKeyCredentialCreationOptions; API declaration: hints?: Array<PublicKeyCredentialHint>; Difference: hints?: Array<PublicKeyCredentialHint>; | api/@hms.security.fido2.d.ts |
| API added | NA | Class Name: PublicKeyCredentialCreationOptions; API declaration: attestation?: AttestationConveyancePreference; Difference: attestation?: AttestationConveyancePreference; | api/@hms.security.fido2.d.ts |
| API added | NA | Class Name: PublicKeyCredentialCreationOptions; API declaration: attestationFormats?: Array<string>; Difference: attestationFormats?: Array<string>; | api/@hms.security.fido2.d.ts |
| API added | NA | Class Name: PublicKeyCredentialCreationOptions; API declaration: extensions?: Map<string, Object>; Difference: extensions?: Map<string, Object>; | api/@hms.security.fido2.d.ts |
| API added | NA | Class Name: fido2; API declaration: enum Uvm Difference: enum Uvm | api/@hms.security.fido2.d.ts |
| API added | NA | Class Name: Uvm; API declaration: UVM_FINGERPRINT = 2 Difference: UVM_FINGERPRINT = 2 | api/@hms.security.fido2.d.ts |
| API added | NA | Class Name: Uvm; API declaration: UVM_PIN = 4 Difference: UVM_PIN = 4 | api/@hms.security.fido2.d.ts |
| API added | NA | Class Name: Uvm; API declaration: UVM_FACE = 16 Difference: UVM_FACE = 16 | api/@hms.security.fido2.d.ts |
| API added | NA | Class Name: fido2; API declaration: enum ClientCapability Difference: enum ClientCapability | api/@hms.security.fido2.d.ts |
| API added | NA | Class Name: ClientCapability; API declaration: CONDITIONAL_CREATE = 'conditionalCreate' Difference: CONDITIONAL_CREATE = 'conditionalCreate' | api/@hms.security.fido2.d.ts |
| API added | NA | Class Name: ClientCapability; API declaration: CONDITIONAL_GET = 'conditionalGet' Difference: CONDITIONAL_GET = 'conditionalGet' | api/@hms.security.fido2.d.ts |
| API added | NA | Class Name: ClientCapability; API declaration: HYBRID_TRANSPORT = 'hybridTransport' Difference: HYBRID_TRANSPORT = 'hybridTransport' | api/@hms.security.fido2.d.ts |
| API added | NA | Class Name: ClientCapability; API declaration: PASSKEY_PLATFORM_AUTHENTICATOR = 'passkeyPlatformAuthenticator' Difference: PASSKEY_PLATFORM_AUTHENTICATOR = 'passkeyPlatformAuthenticator' | api/@hms.security.fido2.d.ts |
| API added | NA | Class Name: ClientCapability; API declaration: USER_VERIFYING_PLATFORM_AUTHENTICATOR = 'userVerifyingPlatformAuthenticator' Difference: USER_VERIFYING_PLATFORM_AUTHENTICATOR = 'userVerifyingPlatformAuthenticator' | api/@hms.security.fido2.d.ts |
| API added | NA | Class Name: ClientCapability; API declaration: RELATED_ORIGINS = 'relatedOrigins' Difference: RELATED_ORIGINS = 'relatedOrigins' | api/@hms.security.fido2.d.ts |
| API added | NA | Class Name: ClientCapability; API declaration: SIGNAL_ALL_ACCEPTED_CREDENTIALS = 'signalAllAcceptedCredentials' Difference: SIGNAL_ALL_ACCEPTED_CREDENTIALS = 'signalAllAcceptedCredentials' | api/@hms.security.fido2.d.ts |
| API added | NA | Class Name: ClientCapability; API declaration: SIGNAL_CURRENT_USER_DETAILS = 'signalCurrentUserDetails' Difference: SIGNAL_CURRENT_USER_DETAILS = 'signalCurrentUserDetails' | api/@hms.security.fido2.d.ts |
| API added | NA | Class Name: ClientCapability; API declaration: SIGNAL_UNKNOWN_CREDENTIAL = 'signalUnknownCredential' Difference: SIGNAL_UNKNOWN_CREDENTIAL = 'signalUnknownCredential' | api/@hms.security.fido2.d.ts |
| API added | NA | Class Name: fido2; API declaration: interface AuthenticatorMetadata Difference: interface AuthenticatorMetadata | api/@hms.security.fido2.d.ts |
| API added | NA | Class Name: AuthenticatorMetadata; API declaration: readonly aaguid: string; Difference: readonly aaguid: string; | api/@hms.security.fido2.d.ts |
| API added | NA | Class Name: AuthenticatorMetadata; API declaration: readonly uvm: Uvm; Difference: readonly uvm: Uvm; | api/@hms.security.fido2.d.ts |
| API added | NA | Class Name: AuthenticatorMetadata; API declaration: readonly isAvailable: boolean; Difference: readonly isAvailable: boolean; | api/@hms.security.fido2.d.ts |
| API added | NA | Class Name: fido2; API declaration: function getClientCapabilities(context: common.Context): Promise<Map<ClientCapability, boolean>>; Difference: function getClientCapabilities(context: common.Context): Promise<Map<ClientCapability, boolean>>; | api/@hms.security.fido2.d.ts |
| API added | NA | Class Name: fido2; API declaration: function getPlatformAuthenticators(context: common.Context): Promise<Array<AuthenticatorMetadata>>; Difference: function getPlatformAuthenticators(context: common.Context): Promise<Array<AuthenticatorMetadata>>; | api/@hms.security.fido2.d.ts |
| API added | NA | Class Name: fido2; API declaration: function register(context: common.Context, options: CredentialCreationOptions, tokenBinding?: TokenBinding): Promise<PublicKeyAttestationCredential>; Difference: function register(context: common.Context, options: CredentialCreationOptions, tokenBinding?: TokenBinding): Promise<PublicKeyAttestationCredential>; | api/@hms.security.fido2.d.ts |
| API added | NA | Class Name: fido2; API declaration: function authenticate(context: common.Context, options: CredentialRequestOptions, tokenBinding?: TokenBinding): Promise<PublicKeyAssertionCredential>; Difference: function authenticate(context: common.Context, options: CredentialRequestOptions, tokenBinding?: TokenBinding): Promise<PublicKeyAssertionCredential>; | api/@hms.security.fido2.d.ts |
| Addedkit | Class Name: global; API declaration: Difference: NA | Class Name: global; API declaration: api@hms.security.fido2.d.ts Difference: OnlineAuthenticationKit | api/@hms.security.fido2.d.ts |
