---
title: "Authentication Using Passkeys (ArkTS)"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/onlineauthentication-passkey-arkts
fileName: onlineauthentication-passkey-arkts
lang: en
section: "Guides and API references > Guides > System > Security > Online Authentication Kit > Passwordless Authentication > Passkeys"
updated: "2026-12-02 11:53:26"
---
# Authentication Using Passkeys (ArkTS)

#### API Description

The following table lists the main APIs provided by the passkey service.

| API | Description |
| --- | --- |
| [getClientCapabilities](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/onlineauthentication-passkey-api#fido2getclientcapabilities)(context: [common.Context](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-application-context#context)): Promise<Map<[ClientCapability](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/onlineauthentication-passkey-api#clientcapability), boolean>> | Queries the client capabilities supported by the current device. |
| [getPlatformAuthenticators](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/onlineauthentication-passkey-api#fido2getplatformauthenticators)(context: common.Context): Promise<Array<[AuthenticatorMetadata](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/onlineauthentication-passkey-api#authenticatormetadata)>> | Queries the platform authenticator capabilities (face, fingerprint, and PIN) supported by the current device. |
| [register](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/onlineauthentication-passkey-api#fido2register)(context: common.Context, options: [CredentialCreationOptions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/onlineauthentication-passkey-api#credentialcreationoptions), tokenBinding?: [TokenBinding](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/onlineauthentication-passkey-api#tokenbinding)): Promise<[PublicKeyAttestationCredential](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/onlineauthentication-passkey-api#publickeyattestationcredential)> | Registers a passkey. |
| [authenticate](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/onlineauthentication-passkey-api#fido2authenticate)(context: common.Context, options: [CredentialRequestOptions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/onlineauthentication-passkey-api#credentialrequestoptions), tokenBinding?: [TokenBinding](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/onlineauthentication-passkey-api#tokenbinding)): Promise<[PublicKeyAssertionCredential](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/onlineauthentication-passkey-api#publickeyassertioncredential)> | Performs authentication using a passkey. |

#### Development Procedure

The passkey service provides a FIDO client implementation based on FIDO2 standards. The following only demonstrates the usage of FIDO client APIs. You are responsible for implementing the logic related to the FIDO server. For details, please refer to the [FIDO2 standard protocol](https://fidoalliance.org/passkeys/) (see [website link disclaimer](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/onlineauthentication-website-disclaimer)).

1. Deploy the FIDO server in accordance with FIDO2 standards.
2. Import required modules.
  ```
  import { common } from '@kit.AbilityKit';
  import { fido2 } from '@kit.OnlineAuthenticationKit';
  import { BusinessError } from '@kit.BasicServicesKit';
  ```
3. Register a passkey.
  1. Obtain capability information. Call the getClientCapabilities API to obtain the client capability list, and call the getPlatformAuthenticators API to obtain the platform authenticator capability list.
    ```
    @Entry
    @Component
    struct Index {
      private context: common.UIAbilityContext = this.getUIContext().getHostContext() as common.UIAbilityContext;
      // ...
      private async invokeGetClientCapabilities() {
        try {
          // Obtain the client capability list.
          let clientCapabilities: Map<fido2.ClientCapability, boolean> = await fido2.getClientCapabilities(this.context);
          console.info('Succeeded in doing getClientCapabilities.');
          // Service processing clientCapabilities.
        } catch (error) {
          const err: BusinessError = error as BusinessError;
          console.error(`Failed to call getClientCapabilities. Code is ${err.code}, message is ${err.message}`);
          // Determine the error type based on the error code and rectify the fault accordingly. For details, please refer to the error code reference.
        }
      }
    
      private async invokeGetPlatformAuthenticators() {
        try {
          // Obtain the platform authenticator capability list.
          let platformAuthenticators: fido2.AuthenticatorMetadata[] =
            await fido2.getPlatformAuthenticators(this.context);
          console.info('Succeeded in doing getPlatformAuthenticators.');
          // Service processing platformAuthenticators.
        } catch (error) {
          const err: BusinessError = error as BusinessError;
          console.error(`Failed to call getPlatformAuthenticators. Code is ${err.code}, message is ${err.message}`);
          // Determine the error type based on the error code and rectify the fault accordingly. For details, please refer to the error code reference.
        }
      }
      // ...
      build() {
        // ...
      }
    }
    ```
  2. Access the FIDO server, obtain the registration message, and call the register API for registration.
    ```
    private async register(pkOptions: fido2.PublicKeyCredentialCreationOptions) {
      try {
        // pkOptions is the registration message obtained by the app from the FIDO server, and credentialCreationOp is the registration information assembled by the app.
        let credentialCreationOp: fido2.CredentialCreationOptions = {
          publicKey: pkOptions
        };
        // Call register to register a passkey.
        // ...
        let publicKeyAttestationCredential: fido2.PublicKeyAttestationCredential =
          await fido2.register(this.context, credentialCreationOp);
        // ...
      } catch (error) {
        let message = (error as BusinessError).message;
        let code = (error as BusinessError).code;
        console.error(`Failed to call register error code is ${code}, message is ${message}`);
        // Determine the error type based on the error code and rectify the fault accordingly. For details, please refer to the error code reference.
      }
    }
    ```
  3. Assemble a registration response message based on the registration result (publicKeyAttestationCredential), send the message to the FIDO server for verification, and obtain the registration result message.
4. Use the password for authentication.
  1. Obtain capability information. Call the getClientCapabilities API to obtain the client capability list, and call the getPlatformAuthenticators API to obtain the platform authenticator capability list.
    ```
    @Entry
    @Component
    struct Index {
      private context: common.UIAbilityContext = this.getUIContext().getHostContext() as common.UIAbilityContext;
      // ...
      private async invokeGetClientCapabilities() {
        try {
          // Obtain the client capability list.
          let clientCapabilities: Map<fido2.ClientCapability, boolean> = await fido2.getClientCapabilities(this.context);
          console.info('Succeeded in doing getClientCapabilities.');
          // Service processing clientCapabilities.
        } catch (error) {
          const err: BusinessError = error as BusinessError;
          console.error(`Failed to call getClientCapabilities. Code is ${err.code}, message is ${err.message}`);
          // Determine the error type based on the error code and rectify the fault accordingly. For details, please refer to the error code reference.
        }
      }
    
      private async invokeGetPlatformAuthenticators() {
        try {
          // Obtain the platform authenticator capability list.
          let platformAuthenticators: fido2.AuthenticatorMetadata[] =
            await fido2.getPlatformAuthenticators(this.context);
          console.info('Succeeded in doing getPlatformAuthenticators.');
          // Service processing platformAuthenticators.
        } catch (error) {
          const err: BusinessError = error as BusinessError;
          console.error(`Failed to call getPlatformAuthenticators. Code is ${err.code}, message is ${err.message}`);
          // Determine the error type based on the error code and rectify the fault accordingly. For details, please refer to the error code reference.
        }
      }
      // ...
      build() {
        // ...
      }
    }
    ```
  2. Access the FIDO server, obtain the authentication message, and call the authenticate API for authentication.
    ```
    private async authenticate(authPub: fido2.PublicKeyCredentialRequestOptions) {
      try {
        // authPub is the authentication message obtained by the app from the FIDO server, and authCredentialRequestOptions is the authentication information assembled by the app.
        let authCredentialRequestOptions: fido2.CredentialRequestOptions = {
          publicKey: authPub,
          mediation: 'conditional' as fido2.CredentialMediationRequirement
        };
        // ...
        let pkAssertionCredential: fido2.PublicKeyAssertionCredential =
          await fido2.authenticate(this.context, authCredentialRequestOptions);
        // ...
      } catch (error) {
        let message = (error as BusinessError).message;
        let code = (error as BusinessError).code;
        console.error(`Failed to call authenticateerror code is ${code}, message is ${message}`);
        // Determine the error type based on the error code and rectify the fault accordingly. For details, please refer to the error code reference.
      }
    }
    ```
  3. Assemble an authentication response message based on the authentication result (pkAssertionCredential), send the message to the FIDO server for verification, and obtain the authentication result message.
