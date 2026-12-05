---
title: "Enabling a Car Key"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/wallet-carkey-operation
fileName: wallet-carkey-operation
lang: en
section: "Guides and API references > Guides > Application Services > Wallet Kit > Digital Car Key"
updated: "2026-12-02 11:48:57"
---
# Enabling a Car Key

To enable a car key, a user needs to add a car key and activate it. The following figure shows the entire interaction process. For details about the relevant APIs, please refer to [Wallet Kit APIs](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/wallet-walletpass).

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b6/v3/BtxjO1-SRDiYASY28qO5ig/en-us_image_0000002800110674.png?HW-CC-KV=V1&HW-CC-Date=20261205T130506Z&HW-CC-Expire=31536000000&HW-CC-Sign=6395F6F4AE9E3E0183BEA4FDEF5F399158BA2B60B5F0D1671F68E491C66F93EA)

1. The car owner app calls the [queryPass](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/wallet-walletpass#querypass) API to check whether the car key is enabled on the device.
2. If the [queryPass](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/wallet-walletpass#querypass) API returns [1010220501 No card found](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/wallet-error-code#section1010220501-no-card-found), the car owner app calls the [canAddPass](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/wallet-walletpass#canaddpass) API to check whether the current device supports adding the car key.
3. If the [queryPass](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/wallet-walletpass#querypass) or [canAddPass](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/wallet-walletpass#canaddpass) API returns [1010200003 Environment of HUAWEI Wallet Is Not Ready](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/wallet-error-code#section1010200003-environment-of-huawei-wallet-is-not-ready), the car owner app calls the [initWalletEnvironment](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/wallet-walletpass#initwalletenvironment) API to initialize HUAWEI Wallet and prompt the user to agree to the agreement for car key enabling or sign in to their account.
4. The car owner app calls the [queryPassDeviceInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/wallet-walletpass#querypassdeviceinfo) API to query the device type and specify the target device ID to enhance security.
5. After presetting the template, the car owner app server applies for a key card and JWE data. For details, please refer to [Conducting Development for the Car Owner App Server](#conducting-development-for-the-car-owner-app-server).
6. When a user initiates a card enabling request, the user is redirected to HUAWEI Wallet and the [addPass](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/wallet-walletpass#addpass) API carrying the encoded JWE data generated in the preceding step is called to enable the car key in HUAWEI Wallet.
7. During card activation, the HUAWEI Wallet server needs to interact with the DK management service to authenticate the device (exchange certificate information with the car key management console), obtain the token for requesting applet personal data from the car key management console, request applet personal data, and write data to the data security chipset. For details, please refer to [Activating the Card on the Car Owner App Server](#activating-the-card-on-the-car-owner-app-server).
8. The car owner app can call the [viewPass](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/wallet-walletpass#viewpass) API to show the car key details page to the user in HUAWEI Wallet.

#### Development Procedure

1. Make the car owner app call the [queryPass](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/wallet-walletpass#querypass) API to check whether the car key has been enabled on the current device based on the service ID registered when [applying for Wallet Kit](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/wallet-preparations) and the unique pass ID defined when [applying for the key card](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/wallet-rest-api-carkey#applying-for-a-key-card).
  ```
  import { common } from '@kit.AbilityKit';
  import { walletPass } from '@kit.WalletKit';
  import { BusinessError } from '@kit.BasicServicesKit';
  
  @Entry
  @Component
  struct Index {
    private walletPassClient: walletPass.WalletPassClient = new walletPass.WalletPassClient(this.getUIContext().getHostContext() as common.UIAbilityContext);
    // Service ID registered when applying for Wallet Kit.
    private passType: string = '';
    // Unique pass ID defined when applying for the key card.
    private serialNumber: string = '';
  
    async queryPass() {
      let passStr = JSON.stringify({
        passType: this.passType,
        serialNumber: this.serialNumber
      });
      this.walletPassClient.queryPass(passStr).then((result: string) => {
        console.info(`Succeeded in querying pass, result: ${result}`);
      }).catch((err: BusinessError) => {
        console.error(`Failed to query pass, code:${err.code}, message:${err.message}`);
      })
    }
  
    build() {
      // your application UI
    }
  }
  ```
2. If the [queryPass](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/wallet-walletpass#querypass) API returns [1010220501 No card found](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/wallet-error-code#section1010220501-no-card-found), the car owner app calls the [canAddPass](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/wallet-walletpass#canaddpass) API to check whether the current device supports adding the car key.
  ```
  import { common } from '@kit.AbilityKit';
  import { walletPass } from '@kit.WalletKit';
  import { BusinessError } from '@kit.BasicServicesKit';
  
  @Entry
  @Component
  struct Index {
    private walletPassClient: walletPass.WalletPassClient = new walletPass.WalletPassClient(this.getUIContext().getHostContext() as common.UIAbilityContext);
    // Service ID registered when applying for Wallet Kit.
    private passType: string = '';
    // Target device type. The value **phone** indicates mobile phone.
    private targetDeviceType: string = '';
  
    async canAddPass() {
      let passStr = JSON.stringify({
        passType: this.passType,
        targetDeviceType: this.targetDeviceType
      });
      this.walletPassClient.canAddPass(passStr).then((result: string) => {
        console.info(`Succeeded in checking addPass, result:${result}`);
      }).catch((err: BusinessError) => {
        console.error(`Failed to check addPass, code:${err.code}, message:${err.message}`);
      })
    }
  
    build() {
      // your application UI
    }
  }
  ```
3. If the [queryPass](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/wallet-walletpass#querypass) or [canAddPass](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/wallet-walletpass#canaddpass) API returns [1010200003 Environment of HUAWEI Wallet Is Not Ready](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/wallet-error-code#section1010200003-environment-of-huawei-wallet-is-not-ready), the car owner app calls the [initWalletEnvironment](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/wallet-walletpass#initwalletenvironment) API to initialize HUAWEI Wallet and prompt the user to agree to the agreement for car key enabling or sign in to their account.
  ```
  import { common } from '@kit.AbilityKit';
  import { walletPass } from '@kit.WalletKit';
  import { BusinessError } from '@kit.BasicServicesKit';
  
  @Entry
  @Component
  struct Index {
    private walletPassClient: walletPass.WalletPassClient = new walletPass.WalletPassClient(this.getUIContext().getHostContext() as common.UIAbilityContext);
    // Target device type. The value **phone** indicates mobile phone.
    private targetDeviceType: string = '';
  
    async initWalletEnvironment() {
      let passStr = JSON.stringify({
        targetDeviceType: this.targetDeviceType
      });
      this.walletPassClient.initWalletEnvironment(passStr).then(() => {
        console.info(`Succeeded in initiating walletEnvironment`);
      }).catch((err: BusinessError) => {
        console.error(`Failed to initiate walletEnvironment, code:${err.code}, message:${err.message}`);
      })
    }
  
    build() {
      // your application UI
    }
  }
  ```
4. The car owner app calls the [queryPassDeviceInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/wallet-walletpass#querypassdeviceinfo) API to query the device type and specify the target device ID.
  ```
  import { common } from '@kit.AbilityKit';
  import { walletPass } from '@kit.WalletKit';
  import { BusinessError } from '@kit.BasicServicesKit';
  
  @Entry
  @Component
  struct Index {
    private walletPassClient: walletPass.WalletPassClient = new walletPass.WalletPassClient(this.getUIContext().getHostContext() as common.UIAbilityContext);
    // Service ID registered when applying for Wallet Kit.
    private passType: string = '';
    // Target device type. The value **phone** indicates mobile phone.
    private targetDeviceType: string = '';
  
    async queryPassDeviceInfo() {
      let passStr = JSON.stringify({
        passType: this.passType,
        targetDeviceType: this.targetDeviceType
      });
      this.walletPassClient.queryPassDeviceInfo(passStr).then((result: string) => {
        console.info(`Succeeded in querying passDeviceInfo, result:${result}`);
      }).catch((err: BusinessError) => {
        console.error(`Failed to query passDeviceInfo, code:${err.code}, message:${err.message}`);
      })
    }
  
    build() {
      // your application UI
    }
  }
  ```
5. After presetting the template, the car owner app server applies for a key card and JWE data. For details, please refer to [Conducting Development for the Car Owner App Server](#conducting-development-for-the-car-owner-app-server).
6. When a user initiates a card enabling request, the user is redirected to HUAWEI Wallet and the [addPass](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/wallet-walletpass#addpass) API carrying the encoded JWE data generated in the preceding step is called to enable the car key in HUAWEI Wallet.
  ```
  import { common } from '@kit.AbilityKit';
  import { walletPass } from '@kit.WalletKit';
  import { BusinessError } from '@kit.BasicServicesKit';
  
  @Entry
  @Component
  struct Index {
    private walletPassClient: walletPass.WalletPassClient = new walletPass.WalletPassClient(this.getUIContext().getHostContext() as common.UIAbilityContext);
    // JWE data generated by referring to Conducting Development for the Car Owner App Server.
    private jweContent: string = '';
  
    async addPass() {
      let passStr = JSON.stringify({
        jweContent: this.jweContent
      });
      this.walletPassClient.addPass(passStr).then((result: string) => {
        console.info(`Succeeded in adding pass, result:${result}`);
      }).catch((err: BusinessError) => {
        console.error(`Failed to add pass, code:${err.code}, message:${err.message}`);
      })
    }
  
    build() {
      // your application UI
    }
  }
  ```
7. During card activation, the HUAWEI Wallet server needs to interact with the DK management service to authenticate the device (exchange certificate information with the car key management console), obtain the token for requesting applet personal data from the car key management console, request applet personal data, and write data to the data security chipset. For details, please refer to [Activating the Card on the Car Owner App Server](#activating-the-card-on-the-car-owner-app-server).
8. The car owner app can call the [viewPass](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/wallet-walletpass#viewpass) API to show the car key details page to the user in HUAWEI Wallet.
  ```
  import { common } from '@kit.AbilityKit';
  import { walletPass } from '@kit.WalletKit';
  
  @Entry
  @Component
  struct Index {
    private walletPassClient: walletPass.WalletPassClient = new walletPass.WalletPassClient(this.getUIContext().getHostContext() as common.UIAbilityContext);
    // Service ID registered when applying for Wallet Kit.
    private passType: string = '';
    // Unique pass ID defined when applying for the key card.
    private serialNumber: string = '';
  
    async viewPass() {
      let passStr = JSON.stringify({
        passType: this.passType,
        serialNumber: this.serialNumber
      });
      try {
        await this.walletPassClient.viewPass(passStr);
        console.info(`Succeeded in viewing pass`);
      } catch (err) {
        console.error(`Failed to view pass, code:${err.code}, message:${err.message}`);
      }
    }
  
    build() {
      // your application UI
    }
  }
  ```

#### Conducting Development for the Car Owner App Server

1. Download the sample code for [Wallet Kit - Card Enabling on the Server](https://gitcode.com/harmonyos_samples/wallet-kit-sample-code-severdemo-java) and open the code using Intellij IDEA. If you do not have Intellij IDEA, download its latest version first. The directory structure of the sample code is as follows. Pay attention to the files enclosed in red boxes.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a6/v3/72oCQK8BSI-_uTn0SYekcA/en-us_image_0000002828550567.png?HW-CC-KV=V1&HW-CC-Date=20261205T130506Z&HW-CC-Expire=31536000000&HW-CC-Sign=B6B47B8E9708E2EB537CA1ADC770EA9F6C6BF5BE80B044F9106CEE5208987A0F)
2. Open the **resources/release.config.properties** file and set the parameters based on the actual app data.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/bc/v3/YIrf2MBRQHu_6Ha6kiQdsg/en-us_image_0000002828670499.png?HW-CC-KV=V1&HW-CC-Date=20261205T130506Z&HW-CC-Expire=31536000000&HW-CC-Sign=AE52E89F301F3BAB346926E4FCFA737F7C237C13D2C7E0D37EC915057CD6A870)
  | Parameter | Description |
  | --- | --- |
  | gw.appid | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c3/v3/2IYTYLoZS6yLNJQueAxiwg/en-us_image_0000002800270612.png?HW-CC-KV=V1&HW-CC-Date=20261205T130506Z&HW-CC-Expire=31536000000&HW-CC-Sign=5C8FB9EFDEC66D6302D5D5EBDB3638840AEA9925B025E9344A2D1435AE4B7DCE) |
  | gw.appid.secret | Set **gw.appid** and **gw.appid.secret** to the client ID and client secret obtained in [AppGallery Connect](https://developer.huawei.com/consumer/en/service/josp/agc/index.html), respectively. |
  | walletServerBaseUrl | Set it to **[https://wallet-passentrust-drcn.cloud.huawei.com.cn/hmspass](https://wallet-passentrust-drcn.cloud.huawei.com.cn/hmspass)**. |
  | servicePrivateKey | Set it to the private key generated in step 5 of [Applying for Wallet Kit](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/wallet-preparations). |
3. Open the **resources/data/StdCarKeyModel.json** file and set the parameters based on the actual app data. For details, please refer to the request parameters in [Preset Template](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/wallet-rest-api-carkey#preset-templates).
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/16/v3/6l7yQ59ERUmAKl3Zzcb0IA/en-us_image_0000002800110676.png?HW-CC-KV=V1&HW-CC-Date=20261205T130506Z&HW-CC-Expire=31536000000&HW-CC-Sign=BC6FAAC724041BBE5685880B0F4723506A47EA48D3ABAC9FEB6ECE088D3FDD76)
4. Open the **stdcarkey/StdCarKeyModelTest.java** file and execute the **createStdCarKeyModel** method. The following information is displayed on the console. For details, please refer to the response parameters in [Preset Template](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/wallet-rest-api-carkey#preset-templates).
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/01/v3/RsIA6Pv_ROeyj5oSMSt_-A/en-us_image_0000002828550569.png?HW-CC-KV=V1&HW-CC-Date=20261205T130506Z&HW-CC-Expire=31536000000&HW-CC-Sign=B8769E65EDF3C962B49BDFBCB0F56A577486422650A563D1F64DD1AF5CABDCF9)
5. Open the **resources/data/StdCarKeyInstance.json** file and set the parameters based on the actual app data. For details, please refer to the request parameters in [Applying for a Key Card](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/wallet-rest-api-carkey#applying-for-a-key-card).
6. Open the **stdcarkey/StdCarKeyInstanceTest.java** file and execute the **addStdCarKeyInstance** method. The following information is displayed on the console. For details, please refer to the response parameters in [Applying for a Key Card](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/wallet-rest-api-carkey#applying-for-a-key-card).
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/cc/v3/OwLx3rf3RN-k6QQNsJdD4w/en-us_image_0000002828670501.png?HW-CC-KV=V1&HW-CC-Date=20261205T130506Z&HW-CC-Expire=31536000000&HW-CC-Sign=00B72859E365303ECE83DFA9D0EAB9D24E477423E0C47744CC10D76E2F95FF94)

#### Activating the Card on the Car Owner App Server

1. Download the sample code for [Wallet Kit - Card Activation on the Server](https://gitcode.com/harmonyos_samples/wallet-kit-sample-code-severdemo-nfc-java) and open the code using Intellij IDEA. Complete the project configuration, and set **SERVER_PUBLIC_KEY** and **SERVER_SECRET_KEY** in the **Constants** class to the public key and private key generated in step 5 of [Applying for Wallet Kit](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/wallet-preparations), respectively. Open the **PassesController** class.
2. Use the **register** method in the **PassesController** class to authenticate the device. For details, please refer to [Device Authentication](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/wallet-rest-api-public#device-authentication).
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/fd/v3/6WIRfrCrTzqwZQ8UtaY96A/en-us_image_0000002800270614.png?HW-CC-KV=V1&HW-CC-Date=20261205T130506Z&HW-CC-Expire=31536000000&HW-CC-Sign=27D1E155438FE9C0793F229A68A250BA804F1D383D86A18EE7BC7D33A9298A17)
3. Use the **requestToken** method in the **PassesController** class to obtain the personal data token. For details, please refer to [Obtaining a Personal Data Token](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/wallet-rest-api-public#obtaining-a-personalization-data-token).
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/77/v3/hI9_Qe0uT6uL-gbr38GLMw/en-us_image_0000002800110678.png?HW-CC-KV=V1&HW-CC-Date=20261205T130506Z&HW-CC-Expire=31536000000&HW-CC-Sign=9149BFAA41F38138D8351E7E10926AEAA29DB0D8DB8CC87B25183EDA52DE5FF3)
4. Use the **getPersonalInfo** method in the **PassesController** class to obtain personal data. For details, please refer to [Obtaining Personal Data](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/wallet-rest-api-public#obtaining-personalization-data). Focus on the **getDevicePassData** method in **dealWithPersonalizeDataRequest** and the **generatePassData** method in **ICCECarKeyDevicePassUnit**. Generate data according to the API description of the **getPersonalizeData** method.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/bd/v3/KggdmnEFRVWxq82e0xaaLg/en-us_image_0000002828550571.png?HW-CC-KV=V1&HW-CC-Date=20261205T130506Z&HW-CC-Expire=31536000000&HW-CC-Sign=F4C3FAB267968FE012C8053183C56F9281A4915184839EF729C0C3BA50DFBA0D)
