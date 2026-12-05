---
title: "Releasing an In-House App"
source: https://developer.huawei.com/consumer/en/doc/doccenter-submission/agc-help-inhouse-0000002281532696
fileName: agc-help-inhouse-0000002281532696
lang: en
section: "Listing, Distribution & Ops > Release > AppGallery Connect (HarmonyOS 5 or Later) > Releasing an App"
updated: "2025-12-15 08:20:08"
---
# Releasing an In-House App

#### Use Cases

- In-house app release is applicable only to the scenario where dedicated apps are distributed to internal employees on an enterprise intranet. Such apps are not suitable for release on any public channels. With in-house app release, you do not need to submit your app to AppGallery. Instead, you can upload it to your own server or a third-party cloud platform, allowing internal users to download and install the app directly. This gives you greater flexibility in controlling the release pace.
- Currently, only HarmonyOS apps adopting the stage model support in-house release. Atomic services do not support this feature currently.

#### Making Preparations

**Before using in-house release, you need to request permission for your account and app. We will review the request submitted by your company. Based on the enterprise qualification and request reason you submit, AppGallery reserves the right to reject your request.**

1. Prepare a developer account that has not completed identity verification. Register one if necessary.
  ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251215162007.40781821764789601989165340099003:50001231000000:2800:E2EE1C67441FD5A1903CB37A7861D029407E9929DD6F23985C2613056A3AFCB7.png)
  To avoid permission conflicts, permission isolation must be implemented between the original enterprise account and the new account. Therefore, do not use an account that has completed identity verification. An enterprise entity can complete identity verification for an enterprise developer account for in-house app distribution and a regular developer account. Only one account can be created using a mobile number or an email address.
2. Request the in-house app distribution qualification using your new account.
3. After your request is approved, complete identity verification by referring to the instructions for enterprise developer identity verification for in-house app distribution.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251215162007.07519216443868611214630486973102:50001231000000:2800:2294467C3BEBEA93F3DA5C4745A0FFAA79FD62AF37BFFCB79C3808C3FD26F9AA.png)

An in-house account can only be used to debug or release in-house apps. It cannot be used for debugging or releasing apps intended for release on AppGallery.

#### Release Process

You can upload your app to your own server or a third-party cloud platform, and internal users can download it directly. Specifically:

**Step 1:** [Prepare the configuration files required for packaging.](#section16533105614395)

Before generating a package, sign the app to ensure its integrity and authenticity. Before signing the app, you need to prepare the required information.

**Step 2**: [Compile and package the app.](#section16967123194110)

Compile and package the app into a testing version, and then distribute it to team members for testing.

**Step 3**: [Construct a deep link for downloading the app.](#section74503017418)

Upload the compiled package to your own server or third-party cloud platform, and construct a deep link for internal users to download the app through the relevant button on the distribution page.

#### Preparing the Configuration Files for Packaging

To ensure the integrity and authenticity of your app, you need to sign your app before packaging it. Configure the following information before signing your app:

- Key and CSR file: The key file is in .p12 format and contains the public key and private key used in asymmetric encryption. The public key and private key are stored in a keystore file and used for digital signature and verification. The certificate signing request (CSR) file is in .csr format. It includes the public key along with information such as the common name, organization name, and organizational unit. This file is used to request a release certificate. For details, please refer to Generating a Key and CSR.
  ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251215162007.11390228077821818451453000655965:50001231000000:2800:072805D239C5051370C243C0A3D091AEE83D9EEFB335A570BCCE3C91703CE2A2.png)
  Make sure to securely store the key file, as well as the alias, keystore, and all passwords configured during the generation process.
- In-house release certificate: a digital certificate issued by AppGallery Connect in .cer format, used to verify the identity and signature of your app. After requesting an in-house release certificate, download and store it on your local device.
- In-house release profile: a .p7b file that contains the package name, digital certificate information, and requested permissions. After requesting an in-house release profile, download and store it on your local device.

#### Compiling and Packaging the App

After preparing the required configuration files required for packaging, you can start the compilation and packaging.

1. Open DevEco Studio and go to File > Project Structure.
2. In the Project Structure window, click Project in the navigation pane, click the Signing Configs tab, deselect Automatically generate signature, configure the project signing information, and click OK.
  - Store file: Select the .p12 key file you have prepared.
  - Store password: Enter a keystore password, which must be the same as that set when the key is generated.
  - Key alias: Enter an alias of the key, which must be the same as that set when the key is generated.
  - Key password: Enter a key password, which must be the same as that set when the key is generated.
  - Sign alg: This parameter has a fixed value of SHA256withECDSA.
  - Profile file: Select the profile for in-house release.
  - Certpath file: Select the .cer certificate file for in-house release.
  ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251215162007.09918886650770867029550099453503:50001231000000:2800:7C0990B4EAE4F384C3631F3601DA95560DEFC5CD3A07C49007CD474B8A0C0186.png)
3. Compile and package each module in the app project. In-house apps support only the compilation of HAPs and in-app HSPs.
  - Compiling HAPs
    1. Go to Build > Build Hap(s)/APP(s) > Build Hap(s).
    2. Wait for the compilation and building to complete. Then you can obtain the *XXX*-signed.hap file from the build > default > outputs > default directory of each module.
  - Compiling HSPs (only in-app HSPs supported)
    1. Select an HSP module and go to Build > Make Module ${*libraryName*}.
    2. Wait for the compilation and building to complete. Then you can obtain the .hsp file from the build > default > outputs > default directory of the HSP module.

#### Constructing a Deep Link for Downloading the App

1. Upload the HAPs and HSPs generated after compilation to your server or a third-party cloud platform, and obtain the HAP or HSP download URLs. It is recommended that the download URLs start with https.
2. Generate an app descriptor file (whose name can be customized, for example, manifest.json5) based on the app information. The code is as follows:
  ```
  {
    "app": {
      "bundleName": "com.example.demo.a",
      "bundleType": "app",
      "versionCode": 1000000,
      "versionName": "1.0.0",
      "label": "DemoA",
      "deployDomain": "Domain name of the server where the app, icon, and descriptor file are deployed",
      "icons": {
        "normal": "Download URL of a normal icon"
        "large": "Download URL of a large icon"
      },
      "minAPIVersion": "4.1.0(11)",
      "targetAPIVersion": "4.1.0(11)",
      "modules": [
        {
          "name": "module1",
          "type": "entry",
          "deviceTypes": [
            "tablet",
            "phone"
          ],
          "packageUrl": "HAP download URL",
          "packageHash": "SHA-256 value of the HAP"
        },
        {
          "name": "module2",
          "type": "feature",
          "deviceTypes": [
            "tablet",
            "phone"
          ],
          "packageUrl": "HAP download URL",
          "packageHash": "SHA-256 value of the HAP"
        },     
        {
          "name": "module3",
          "type": "shared",
          "deviceTypes": [
            "tablet",
            "phone"
          ],
          "packageUrl": "HSP download URL",
          "packageHash": "SHA-256 value of the HSP"
        }
      ]
    }
  }
  ```
  Configure the app information as follows.
  | Attribute | Data Type | Mandatory | Description |
  | --- | --- | --- | --- |
  | bundleName | String | Yes | Bundle name of the app. |
  | bundleType | String | Yes | Bundle type, which is used to distinguish between HarmonyOS apps and atomic services. Currently, this parameter can only be set to **app**, indicating a HarmonyOS app. |
  | versionCode | Number | Yes | App version code. |
  | versionName | String | Yes | Description about the app version code. |
  | label | String | Yes | [App name](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/application-component-configuration-stage). You are advised to set the name to the actual one. Otherwise, the app name displayed during download will differ from the name displayed during installation. |
  | deployDomain | String | Yes | Domain name of the server where the app, icon, and descriptor file are deployed, which must be the same as those in the URLs specified by the **icons** and **packageUrl** parameters, as well as the download URL of the descriptor file. The domain name must not contain the protocol header or port number, or the download will fail. |
  | icons | String | Yes | URL of the [app icon](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/application-component-configuration-stage). It is recommended that the URL start with **https**. |
  | minAPIVersion | String | Yes | Minimum API version of the SDK required for app operation, which is used to indicate whether the app is compatible with the target device. |
  | targetAPIVersion | String | Yes | Target API version required for app operation, which is used to indicate whether the app is compatible with the target device. |
  | modules | List | Yes | List of app modules, in the form of an array. The list must contain at least one **entry** module. |
  | name | String | Yes | Module name, which must be unique within the app. |
  | type | String | Yes | Type of an app module. The options are as follows: **entry**: main module of the app**feature**: dynamic feature module of the app**shared**: dynamic HSP module (only in-app HSPs supported) |
  | deviceTypes | String | Yes | Types of devices on which the module can run. Currently phones and tablets are supported. |
  | packageUrl | String | Yes | Download URL generated after the module is uploaded to the server. It is recommended that the URL start with **https**. |
  | packageHash | String | Yes | SHA-256 value of the module. For example, you can run the **certutil -hashfile *Package path* SHA256** command on Windows or the **shasum -a 256 *Package path** command on macOS to obtain the SHA-256 value. NOTE: **Package path** is the local path for storing HAPs or HSPs. |
3. Upload the generated app descriptor file to your server or a third-party cloud platform and obtain its download URL.
4. Construct a deep link using the app descriptor file URL for users to download the app. The deep link must meet the following requirements:
  - The app download and installation process must only be launched via taps on pages, not through the deep link entered in the address bar or through the HTML header file.
  - The app download and installation process must be initiated via HUAWEI Browser, and only in response to explicit user taps on the page.
  - Deep link format: store://enterprise/manifest?url=https://*xxx.xxx*/*xxx*.json5
  |  |  |
  | --- | --- |
  | Schema | store:// |
  | Host | enterprise |
  | Path | manifest |
  | Parameter | Download URL generated after the app descriptor file is uploaded to the server. It is recommended that the URL start with **https**. Example: **url=https://*xxx.xxx*/*xxx*.json5** NOTE: If the download URL contains special characters, the special characters need to be encoded through **declare function encodeURIComponent(uriComponent: string \| number \| boolean): string**. |
5. Configure your server as follows:
  1. The server must provide HTTPS download URLs for both the app descriptor file and the installation package. In addition, the domain names in the download URLs must not be an IP address.
  2. The download URLs for both the app descriptor file and the installation package must support HTTP HEAD requests that return file size information.
  3. If the HTTPS download URLs provided by the server use a self-signed certificate, the following conditions must also be met:
    - The user device must install the CA certificate that corresponds to the server's self-signed certificate.
    - The validity period of the self-signed certificate must not exceed 13 months. Replace it promptly if expired.
  4. Configure the server to support segmented downloads. You are advised to verify the configuration by constructing a download request header that contains the range field. If the returned code is 206 (as shown in the following figure), the server supports segmented downloads.
    ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251215162008.59407842644410933326802367292800:50001231000000:2800:0EFB271019E6DB33016D36E08BAD4551CF66251FE0CA50B04D3F40F269B95E33.png)
  5. Configure a response header returned by the server (as shown in the following figure) so that the app descriptor file and package can be correctly transferred and downloaded.
    ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251215162008.89632307106915559180668213932123:50001231000000:2800:80A37E3389F0FF4992EFCD6A93E4DB7A347861869F391EA7F2FE11ED71AF4CD2.png)
6. Implement the download function on the distribution page so that HUAWEI Browser can parse the deep link and trigger the app download and installation process.
  ```
  <html lang="en">
    <head>
      <meta charset="UTF-8">
      <title>Button Open DeepLink Example</title>
      <script>
        function openDeepLink() {
          let url ='store://enterprise/manifest?url=https://xxx.xxx/xxx.json5'
          window.open(url, '_parent')
        }
      </script>
    </head>
    <body>
      <button onclick="openDeepLink()">Download</button>
    </body>
  </html>
  ```
  The following figure shows an example distribution page.
  ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251215162008.81923588808106668284879083615600:50001231000000:2800:341AB158918690B68F165752FE7C2629367680864CDBDD3563B7F7877B8C3468.png)
  In the update scenario, the [openlink](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-application-uiabilitycontext#openlink12) method can be used to directly trigger download and installation.
  ```
  private openDeepLink(deeplink: string): void {
      // For details about the deep link format, please refer to the documentation for developers.
      let context: common.UIAbilityContext = getContext(this) as common.UIAbilityContext;
      context.openLink(deeplink).then(() => {
          console.info('openlink success.')
      }).catch((error: BusinessError) => {
          console.error('openlink failed.')
      });
  }
  ```
  If the app has been successfully installed but fails to run, users should go to **Settings** > **System** > **Enterprise devices & apps** > **Manage apps**, find the in-house app, and tap **Allow**.
  ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251215162008.46305569852804053575967046133379:50001231000000:2800:81E1ACD41EB46EA3208ABAC408311FE2E2E6EEE2F24B2200AED888CC4B0D1A13.png)
  - Regular device: If the app has not yet completed network verification, and a user taps Allow while the device is offline or on an internal network, a prompt will appear, indicating that network verification is required before the app can run. In this case, the user should check their network settings and try again.
  - Managed device: If the app has not yet completed network verification, and a user taps Allow while the device is offline or on an internal network, the app is granted trusted access and allowed to run without completing network verification.
  ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251215162008.66123565242169724060154359148041:50001231000000:2800:D0C0BE506DF42DD7D9F2E99A301A0335293B2135209F82CB41506B1F3A7B92A2.gif)

#### Result Codes

#### Result Codes

| Result Code | Description | Solution |
| --- | --- | --- |
| 204144642 | the app does not have the in-house publishing capability enabled | The app has not requested the in-house app distribution permission. Please [submit your request](https://developer.huawei.com/consumer/en/verified/enterpriseDistribute) first. |

#### Download Result Codes

| Result Code | Description | Solution |
| --- | --- | --- |
| 10000 | Invalid deep link format. | The deep link format must meet the following requirements: The deep link must be in the following format: **store://enterprise/manifest?url= encodeURIComponent(*descriptor file download URL*)**The descriptor file download URL must use the HTTPS protocol.The descriptor file download URL must end with **.json5**.The domain name in the descriptor file download URL must be the same as the value of the **deployDomain** field in the descriptor file.Negative example: The domain name in the descriptor file download URL **https://hosta/*xxx*/*xxx*.json5** is **hosta**, but the value of the **deployDomain** field is **hostb**. Positive example: The domain name in the descriptor file download URL **https://host/*xxx*/*xxx*.json5** is **host**, and the value of the **deployDomain** field is also **host**. |
| 10001 | The descriptor file is oversized. | The descriptor file must not exceed 1 MB. |
| 10002 | Failed to download the descriptor file. | The descriptor file download URL must be accessible. You can copy the descriptor file download URL to the browser to verify the download. |
| 10003 | Failed to parse the descriptor file. | Ensure that the descriptor file is in JSON format. For details, please refer to the [sample descriptor file content](#EN-US_TOPIC_0000002281532696__li16711118193819). |
| 10004 | The descriptor file contains empty fields. | Ensure that fields in the descriptor file are not empty. |
| 10005 | Invalid value of **bundleName**. | Ensure that the value of the **bundleName** field meets the following requirements:It must contain at least three segments, separated by periods (.). Each segment can contain only letters, digits, and underscores (_). Example: **harmony_11.huawei.com**The first segment must start with a letter, and other segments must start with a digit or letter. Each segment must end with a digit or letter. Example: **harmony99.huawei.11_com** Consecutive periods (.) are not allowed, for example, **harmony..huawei.com**. It must contain 7 to 128 characters and cannot contain sensitive words. Reserved characters cannot be used as an independent segment. Take **harmony** as an example. The package name cannot be **harmony.huawei.com**, **com.harmony.huawei**, or **com.huawei.harmony**.The reserved characters are as follows: ohohosharmonyharmonyosopenharmonysystem |
| 10006 | The values of **minAPIVersion** and **targetAPIVersion** do not comply with the requirements. | The values of the fields must be in a valid format. You can use the regular expression **^\\d+\\.\\d+\\.\\d+\\(\\d+\\)$** to check the format.Negative example: "minAPIVersion": "5.0.0.12", "targetAPIVersion": "5.0.0.12" Positive example: "minAPIVersion": "5.0.0(12)", "targetAPIVersion": "5.0.0(12)" The SDK version must be greater than or equal to the value of **minAPIVersion**. |
| 10007 | The value of **bundleType** does not comply with the requirements. | The value of **bundleType** must be **app** (case sensitive). |
| 10008 | The value of **icons** does not comply with the requirements. | The URLs must meet the following requirements: NOTE: The URLs of normal icons and large icons follow the same requirements. The URLs must use the HTTPS protocol.The URLs must not contain parameters and must end with a suffix such as png, webp, jpg, jpeg, gif, svg, or bmp.The domain names in the URLs must be the same as the value of **deployDomain**.Negative example: "deployDomain": "host", "icons": { "normal": "https://hostA/xxx", "large": "https://hostA/xxx" }, Positive example: "deployDomain": "host", "icons": { "normal": "https://host/xxx", "large": "https://host/xxx" }, |
| 10009 | The value of **modules** does not comply with the requirements. | The value of **modules** must meet the following requirements: **modules** must not be empty, or the array length must not be 0.Negative example 1: "modules": [], Negative example 2: "modules":"" Positive example: "modules": [ { "name": "module", "type": "entry", "deviceTypes": [ "tablet", "phone" ], "packageUrl": "https://host:port/uri", "packageHash": "hash..." } ], After you filter by device type, **modules** must not be empty, indicating that at least one module that can be installed exists. For example, if the device that is used for installation is a mobile phone, the value of **deviceType** of at least one module must contain **phone**.After you filter by device type, **modules** must contain at least one HAP. For example, if the device that is used for installation is a mobile phone, at least one HAP (not all HSPs) must contain **phone** in the value of **deviceType** in **modules**. |
| 10010 | The value of **deviceTypes** does not comply with the requirements. | The value of **deviceTypes** must contain the types of the devices that will actually install the app. Negative example: The actual device type is mobile phone, but **deviceTypes** in the descriptor file is set to **tablet**. "deviceTypes": [ "tablet", ], Positive example: The actual device type is mobile phone, and **deviceTypes** in the descriptor file is set to **tablet** and **phone**."deviceTypes": [ "tablet", "phone" ], |
| 10011 | The value of **packageUrl** does not comply with the requirements. | The value of **packageUrl** must meet the following requirements: It must use the HTTPS protocol.It must not contain parameters and must end with a suffix such as hap or hsp.Negative example: "packageUrl": "https://host/xxx/xxx/entry" Positive example: "packageUrl": "https://host/xxx/xxx/entry.hap" The domain name in the URL specified by **packageUrl** must be the same as the value of **deployDomain**.Negative example: "deployDomain": "hostA", "modules":[{ … "packageUrl": "https://hostB/xxx", … }] Positive example: "deployDomain": "host", "modules":[{ … "packageUrl": "https://host/xxx", … }] |
| 10012 | The value of the **name** field in **modules** does not comply with the requirements. | Module names in **modules** must be unique. Negative example: "modules": [ { "name": "module", ... }, { "name": "module", ... } ], Positive example: "modules": [ { "name": "module1", ... }, { "name": "module2", ... } ], |
| 10013 | Failed to process the descriptor file. | System error. Try again later. |
| 10014 | Failed to verify the descriptor file. | System error. Try again later. |
| 10015 | Failed to retrieve the installation package information. | The URL specified by **packageUrl** must be accessible. You can copy the URL specified by **packageUrl** to the browser to verify the download. |
| 10016 | The installation package size exceeds the limit. | The size of a single HAP or HSP cannot exceed 4 GB. |
| 10017 | Failed to download the installation package. | If the installation package is large and takes a long time to download, ensure that the network connection is stable during the download. |
| 10018 | Failed to load the descriptor file. | System error. Try again later. |
| 10019 | Failed to verify the signature of the descriptor file. | The signing keys of the descriptor file and the installation package must be the same.Use a signing tool for local verification. |
| 10020 | Failed to verify the integrity of the installation package. | Use SHA-256 to calculate the package hash. The value of **packageHash** must be the same as the calculated hash of the installation package.If the value of **packageHash** is correct, the possible cause is the network issue. In this case, try again. |
| 10021 | Failed to verify the installation package certificate. | Use the correct [in-house release certificate](https://developer.huawei.com/consumer/en/doc/doccenter-submission/agc-help-inhouse-cert-0000002248337770) and [in-house release profile](https://developer.huawei.com/consumer/en/doc/doccenter-submission/agc-help-inhouse-profile-0000002283340021) for packaging. |
| 10022 | Failed to decompress the installation package. | The installation package must be an HAP or an in-app HSP.The device must have sufficient storage space. |
| 10023 | Failed to read the files in the installation package. | The installation package must be an HAP or an in-app HSP. |
| 10024 | The installation package information is inconsistent with that in the descriptor file. | The value of **bundleName** in the descriptor file must be the same as that in the **module.json** file of the installation package.Negative example: Descriptor file:"bundleName": "com.huawei.enterprise.demoA" module.json:"bundleName": "com.huawei.enterprise.demoB" Positive example: Descriptor file:"bundleName": "com.huawei.enterprise.demo" module.json:"bundleName": "com.huawei.enterprise.demo" The value of **versionCode** in the descriptor file must be the same as that in the **module.json** file of the installation package.Negative example: Descriptor file:"versionCode": 1000001, module.json:"versionCode": 1000000, Positive example: Descriptor file:"versionCode": 1000000, module.json:"versionCode": 1000000, The value of **minAPIVersion** in the descriptor file must be the same as that in the **module.json** file of the installation package.Negative example: Descriptor file:"minAPIVersion": 5.0.0(12) module.json:"minAPIVersion": 50000011 Positive example: Descriptor file:"minAPIVersion": 5.0.0(12) module.json:"minAPIVersion": 50000012 |
| 10025 | Failed to verify the installation package. | System error. Try again later. |
| 10027 | The task statuses are inconsistent. | A download task is in progress while another download task with the same package name is triggered. However, the descriptor file of the new task is inconsistent with that of the ongoing task. The new task needs to wait until the ongoing task is complete. |
| 10028 | Failed to verify the SSL certificate. | The root certificate must have been installed on the device.If the root certificate has been installed on the device, run the following command to check whether the root certificate is correct:openssl verify -CAfile cacert.crt certificate.crt **cacert.crt** is the root certificate and **certificate.crt** is the server certificate. Check whether the server certificate is correct.Locate the server IP address based on the log and contact the server developer to check whether the certificate of the server is correct. |
| 99999 | Unknown system error. | Try again later. |

#### Installation Result Codes

For details, please visit https://gitee.com/openharmony/docs/blob/master/en/application-dev/reference/apis-ability-kit/errorcode-bundle.md.
