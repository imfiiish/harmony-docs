---
title: "FIDO Passwordless Authentication"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/onlineauthentication-fido
fileName: onlineauthentication-fido
lang: en
section: "Guides and API references > Guides > System > Security > Online Authentication Kit > Passwordless Authentication"
updated: "2026-12-02 11:52:56"
---
# FIDO Passwordless Authentication

#### Use Cases

- Enable FIDO passwordless authentication based on existing biometric features of users.
- Perform FIDO passwordless authentication based on existing biometric features of users.
- Disable FIDO passwordless authentication based on existing biometric features of users.

#### Constraints

This function can be used only when the following conditions are met:

- Mobile devices must support biometric features (fingerprints or 3D faces). Check whether a mobile device supports the ATL4 authentication trust level.
  ```
  import { BusinessError } from '@kit.BasicServicesKit';
  import { userAuth } from '@kit.UserAuthenticationKit';
  // ...
  function getAvailableStatus(){
    try {
      // Example: Check whether the device supports the ATL4 authentication trust level for facial recognition.
      userAuth.getAvailableStatus(userAuth.UserAuthType.FACE, userAuth.AuthTrustLevel.ATL4);
      console.info('current auth trust level is supported');
    } catch (error) {
      const err: BusinessError = error as BusinessError;
      console.error(`current auth trust level is not supported. Code is ${err?.code}, message is ${err?.message}`);
    }
  }
  ```
- The FIDO service needs to be connected to the Internet to provide a complete online identity authentication service. Before calling FIDO service APIs, your app must explicitly inform users of the Internet connection behavior required by the FIDO service and obtain user consent.
- The FIDO service returns anonymized personal information such as fingerprint ID and facial ID to the app to provide passwordless authentication capabilities based on specific biometric features. Before uploading personal information to the cloud, an app must explicitly inform the user and obtain their consent. For details, see [Personal Data Processing Description](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/onlineauthentication-personal-data-processing-description).

#### Service Process

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/15/v3/rg7btiekQrivmLHsuDohGA/en-us_image_0000002800109828.png?HW-CC-KV=V1&HW-CC-Date=20261205T130435Z&HW-CC-Expire=31536000000&HW-CC-Sign=98F6061ABF89340304E981F042012CAC9C8BF7C2D58D7BC1871DBF448314BBE7)

**Registration Process:**

1. An app client calls the discover API to initialize the authenticator and obtain available authenticator data.
2. The app client requests the policy check packet from the app server and obtain the packet data.
3. The app client calls the checkPolicy API to check the user's registration status.
4. The app client requests the registration packet from the app server and obtain the packet data.
5. The app client calls the processUAFOperation API to register with FIDO and obtain the response packet.
6. The app client reports the registration response packet to the app server. The app server verifies the packet and returns the registration result.
7. The app client calls the notifyUAFResult API to report the registration result.

**Authentication Process:**

1. An app client calls the discover API to initialize the authenticator and obtain available authenticator data.
2. The app client requests the policy check packet from the app server and obtain the packet data.
3. The app client calls the checkPolicy API to check the user's registration status.
4. The app client requests the authentication packet from the app server and obtain the packet data.
5. The app client calls the processUAFOperation API to perform FIDO authentication and obtain the authentication response packet.
6. The app client reports the authentication response packet to the app server. The app server verifies the packet and returns the authentication result.

**Deregistration Process:**

1. An app client calls the discover API to initialize the authenticator and obtain available authenticator data.
2. The app client obtains the deregistration packet from the app server.
3. The app client calls the processUAFOperation API to perform FIDO deregistration and obtain the deregistration response packet.
4. The app client reports the deregistration response packet to the app server. The app server deletes the data and returns the result.

#### API Description

The following table lists the APIs required for registering, performing, and deregistering FIDO passwordless authentication. For details about the APIs, see [API Reference](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/onlineauthentication-fido-api#fidodiscover).

| API | Description |
| --- | --- |
| [discover](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/onlineauthentication-fido-api#fidodiscover)(context: [common.Context](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-application-context#context)): Promise<[DiscoveryData](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/onlineauthentication-fido-api#discoverydata)> | Discovers the authentication capability of a device and returns the authenticator data supported by the current device software. This API returns the result asynchronously through a promise. |
| [checkPolicy](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/onlineauthentication-fido-api#fidocheckpolicy)(context: common.Context, uafRequest: [UAFMessage](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/onlineauthentication-fido-api#uafmessage)): Promise<void> | Checks whether a message complies with an operation-specific policy. This API returns the result asynchronously through a promise. |
| [processUAFOperation](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/onlineauthentication-fido-api#fidoprocessuafoperation)(context: common.Context, uafRequest: [UAFMessage](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/onlineauthentication-fido-api#uafmessage), channelBindings?: [ChannelBinding](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/onlineauthentication-fido-api#channelbinding)): Promise<[UAFMessage](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/onlineauthentication-fido-api#uafmessage)> | User UAF operation API, which processes UAF protocol messages. This API returns the result asynchronously through a promise. |
| [notifyUAFResult](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/onlineauthentication-fido-api#fidonotifyuafresult)(context: common.Context, uafResponse: [UAFMessage](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/onlineauthentication-fido-api#uafmessage)): Promise<void> | Notifies a FIDO authenticator of the enabling result of FIDO passwordless authentication. This API returns the result asynchronously through a promise. |

#### Development Procedure

1. Deploy the FIDO server in accordance with FIDO standards.
2. Import required modules.
  ```
  import { fido } from '@kit.OnlineAuthenticationKit';
  import { common } from '@kit.AbilityKit';
  import { BusinessError } from '@kit.BasicServicesKit';
  ```
3. Enable FIDO passwordless authentication.
  1. Initialize authenticators.
    ```
    @Entry
    @Component
    struct Index {
      private uiContext: common.UIAbilityContext = this.getUIContext().getHostContext() as common.UIAbilityContext;
      // ...
      private async discover() {
        try {
          // Initialize authenticators.
          let discoverData = await fido.discover(this.uiContext);
          console.info('Succeeded in discover, supportedUAFVersions:', discoverData.supportedUAFVersions,
            'clientVendor:', discoverData.clientVendor, 'clientVersion:', discoverData.clientVersion,
            'availableAuthenticators:', discoverData.availableAuthenticators);
          // Service processing discoverData.
          // ...
        } catch (error) {
          const err: BusinessError = error as BusinessError;
          console.error(`Failed to call discover. Code is ${err.code}, message is ${err.message}`);
          // Determine the error type based on the error code and rectify the fault accordingly. For details, please refer to the error code reference.
          // ...
        }
      }
      // ...
      build() {
        // ...
      }
    }
    ```
  2. Access the FIDO server, obtain the message for policy check, and check whether the user has enabled FIDO authentication.
    ```
    private async checkPolicy(policyMessage: string) {
      let policyUafMessage: fido.UAFMessage = {
        /*
         * Format of the policy check message policyMessage: [{"header":{"upv":{"major":1,"minor":0},"op":"Auth","appID":"",
         * "serverData":"test server data"},"challenge":"test challenge","policy":{"accepted":[[{"aaid":["001B#1001"],
         * "keyIDs":["test keyIDs"],"authenticationAlgorithms":[1]}]]}}]
         */
        uafProtocolMessage: policyMessage, // Policy check message obtained from the FIDO server.
        additionalData: " // (Optional) Additional information.
      };
      try {
        // Check whether FIDO authentication is enabled.
        await fido.checkPolicy(this.uiContext, policyUafMessage).then(() => {
          console.info('Succeeded in doing checkPolicy.');
          // ...
        })
      } catch (error) {
        const err: BusinessError = error as BusinessError;
        console.error(`Failed to call checkPolicy. Code is ${err.code}, message is ${err.message}`);
        // Determine the status based on the error code and rectify the fault accordingly.
        // ...
      }
    }
    ```
  3. Access the FIDO server, obtain the registration message, and call the processUAFOperation API for FIDO registration.
    ```
    private async register(regMessage: string) {
      try {
        let regUafMessage: fido.UAFMessage = {
          /*
           * Format of the registration message regMessage: [{"header":{"upv":{"major":1,"minor":0},"op":"Reg","appID":"",
           * "serverData":"test server data"},"challenge":"test challenge","username":"test user name",
           * "policy":{"accepted":[[{"aaid":["001B#1001"],"attachmentHint":1,"authenticationAlgorithms":[1],
           * "authenticatorVersion":1}]]}}]
           */
          uafProtocolMessage: regMessage, // Registration message obtained from the FIDO server.
          additionalData: " // (Optional) Additional information.
        };
        // (Optional) Pass transmission channel parameters.
        let channelBinding: fido.ChannelBinding = {};
        // Call the processUAFOperation API for FIDO registration.
        let messageResp: fido.UAFMessage =
          await fido.processUAFOperation(this.uiContext, regUafMessage, channelBinding);
        console.info('Succeeded in register, uafProtocolMessage:',
          messageResp.uafProtocolMessage, 'additionalData:', messageResp.additionalData);
        // ...
      } catch (error) {
        const err: BusinessError = error as BusinessError;
        console.error(`Failed to register. Code is ${err.code}, message is ${err.message}`);
        // Determine the error type based on the error code and rectify the fault accordingly.
        // ...
      }
    }
    ```
  4. Send a registration response message to the FIDO server for verification and obtain the registration result message.
    ```
    let notifyUafMessage: fido.UAFMessage = {
      /*
       * Format of the notification message notifyMessage: {"authenticatorsSucceeded":[{"description":"Attention completed successfully.",
       * "aaid":"001B#1001","keyID":"test keyID"}]}
       */
      uafProtocolMessage: notifyMessage, // Registration result message obtained from the FIDO server.
      additionalData: " // (Optional) Additional information.
    };
    ```
  5. Call notifyUAFResult to send the registration result notification.
    ```
    try {
      // Call notifyUAFResult to send the result notification.
      await fido.notifyUAFResult(this.uiContext, notifyUafMessage).then(() => {
        console.info('Succeeded in doing notifyUAFResult.');
      });
    } catch (error) {
      const err: BusinessError = error as BusinessError;
      console.error(`Failed to call notifyUAFResult. Code is ${err.code}, message is ${err.message}`);
      // Determine the error type based on the error code and rectify the fault accordingly.
    }
    ```
4. Perform FIDO passwordless authentication.
  1. Initialize authenticators. (Skip this step if you have performed the initialization.)
    ```
    @Entry
    @Component
    struct Index {
      private uiContext: common.UIAbilityContext = this.getUIContext().getHostContext() as common.UIAbilityContext;
      // ...
      private async discover() {
        try {
          // Initialize authenticators.
          let discoverData = await fido.discover(this.uiContext);
          console.info('Succeeded in discover, supportedUAFVersions:', discoverData.supportedUAFVersions,
            'clientVendor:', discoverData.clientVendor, 'clientVersion:', discoverData.clientVersion,
            'availableAuthenticators:', discoverData.availableAuthenticators);
          // Service processing discoverData.
          // ...
        } catch (error) {
          const err: BusinessError = error as BusinessError;
          console.error(`Failed to call discover. Code is ${err.code}, message is ${err.message}`);
          // Determine the error type based on the error code and rectify the fault accordingly. For details, please refer to the error code reference.
          // ...
        }
      }
      // ...
      build() {
        // ...
      }
    }
    ```
  2. Access the FIDO server, obtain the message for policy check, and check whether the user has enabled FIDO authentication.
    ```
    private async checkPolicy(policyMessage: string) {
      let policyUafMessage: fido.UAFMessage = {
        /*
         * Format of the policy check message policyMessage: [{"header":{"upv":{"major":1,"minor":0},"op":"Auth","appID":"",
         * "serverData":"test server data"},"challenge":"test challenge","policy":{"accepted":[[{"aaid":["001B#1001"],
         * "keyIDs":["test keyIDs"],"authenticationAlgorithms":[1]}]]}}]
         */
        uafProtocolMessage: policyMessage, // Policy check message obtained from the FIDO server.
        additionalData: " // (Optional) Additional information.
      };
      try {
        // Check whether FIDO authentication is enabled.
        await fido.checkPolicy(this.uiContext, policyUafMessage).then(() => {
          console.info('Succeeded in doing checkPolicy.');
          // ...
        })
      } catch (error) {
        const err: BusinessError = error as BusinessError;
        console.error(`Failed to call checkPolicy. Code is ${err.code}, message is ${err.message}`);
        // Determine the status based on the error code and rectify the fault accordingly.
        // ...
      }
    }
    ```
  3. Access the FIDO server, obtain the authentication message, and call the processUAFOperation API for FIDO authentication.
    ```
    private async authenticate(authMessage: string) {
      try {
        let authUafMessage: fido.UAFMessage = {
          /*
           * Format of the authentication message authMessage: [{"header":{"upv":{"major":1,"minor":0},"op":"Auth","appID":"",
           * "serverData":"test server data"},"challenge":"test challenge","policy":{"accepted":[[{"aaid":["001B#1001"],
           * "keyIDs":["test keyIDs"],"authenticationAlgorithms":[1]}]]}}]
           */
          uafProtocolMessage: authMessage, // Authentication message obtained from the FIDO server.
          additionalData: " // (Optional) Additional information.
        };
        // (Optional) Pass channel binding parameters.
        let channelBinding: fido.ChannelBinding = {};
        let messageResp: fido.UAFMessage = await fido.processUAFOperation(this.uiContext, authUafMessage, channelBinding);
        console.info('Succeeded in authenticate, uafProtocolMessage:',
          messageResp.uafProtocolMessage, 'additionalData:', messageResp.additionalData);
        // ...
      } catch (error) {
        const err: BusinessError = error as BusinessError;
        console.error(`Failed to authenticate. Code is ${err.code}, message is ${err.message}`);
        // Determine the status based on the error code and rectify the fault accordingly.
        // ...
      }
      // Send an authentication response message to the FIDO server for verification and return the authentication result.
    }
    ```
5. Disable FIDO passwordless authentication.
  1. Initialize authenticators. (Skip this step if you have performed the initialization.)
    ```
    @Entry
    @Component
    struct Index {
      private uiContext: common.UIAbilityContext = this.getUIContext().getHostContext() as common.UIAbilityContext;
      // ...
      private async discover() {
        try {
          // Initialize authenticators.
          let discoverData = await fido.discover(this.uiContext);
          console.info('Succeeded in discover, supportedUAFVersions:', discoverData.supportedUAFVersions,
            'clientVendor:', discoverData.clientVendor, 'clientVersion:', discoverData.clientVersion,
            'availableAuthenticators:', discoverData.availableAuthenticators);
          // Service processing discoverData.
          // ...
        } catch (error) {
          const err: BusinessError = error as BusinessError;
          console.error(`Failed to call discover. Code is ${err.code}, message is ${err.message}`);
          // Determine the error type based on the error code and rectify the fault accordingly. For details, please refer to the error code reference.
          // ...
        }
      }
      // ...
      build() {
        // ...
      }
    }
    ```
  2. Access the FIDO server, obtain the deregistration message, and call the processUAFOperation API for FIDO deregistration.
    ```
    private async deRegister(deRegMessage: string) {
      try {
        let deRegUafMessage: fido.UAFMessage = {
          /*
           * Format of the deregistration message deRegmessage: [{"header":{"upv":{"major":1,"minor":0},"op":"Dereg","appID":""},
           * "authenticators":[{"aaid":"001B#1001","keyID":"test keyID"}]}]
           */
          uafProtocolMessage: deRegMessage, // Deregistration message obtained from the FIDO server.
          additionalData: " // (Optional) Additional information.
        };
        // (Optional) Pass channel binding parameters.
        let channelBinding: fido.ChannelBinding = {};
        let messageResp: fido.UAFMessage =
          await fido.processUAFOperation(this.uiContext, deRegUafMessage, channelBinding);
        console.info('Succeeded in deRegister, uafProtocolMessage:',
          messageResp.uafProtocolMessage, 'additionalData:', messageResp.additionalData);
        // ...
      } catch (error) {
        // ...
        const err: BusinessError = error as BusinessError;
        console.error(`Failed to call processUAFOperation. Code is ${err.code}, message is ${err.message}`);
        // Determine the error type based on the error code and rectify the fault accordingly.
      }
      // Send an authentication response message to the FIDO server for verification and return the authentication result.
    }
    ```
