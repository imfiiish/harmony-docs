---
title: "Configuring a Signature"
source: https://developer.huawei.com/consumer/en/doc/doccenter-atomic-service/configuring-signature
fileName: configuring-signature
lang: en
section: "Development and testing > Atomic service development > Guides > Developing an Atomic Service with ASCF > Development Process"
updated: "2026-11-19 02:50:09"
---
# Configuring a Signature

There are three ways to configure a signature for your atomic service, matching different development methods: DevEco Studio, CLI tool, and ASCF Assistant.

For details about how to configure a signature for an atomic service developed in DevEco Studio, see [Configuring a Debug Signature](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-signing).

To configure a release signature in DevEco Studio, you need to set **signingConfigs**, with the **name** field set to **release**.

The following sections describe how to configure a signature when the CLI tool or ASCF Assistant is used for development.

#### Signature

Digital certificates (.cer) and profiles (.p7b) are used to ensure atomic service integrity. Before requesting a digital certificate and a profile, you need to generate a keystore file (in .p12 format) and a certificate signing request (CSR) file (in .csr format).

**Basic concepts**

- **Keystore file**: a .p12 file containing a public-private key pair used in asymmetric encryption for generating and verifying digital signatures.
- **CSR file**: a .csr file that contains the public key, common name, organization name, and organizational unit in the key pair. It is used to request a digital certificate from AppGallery Connect.
- **Digital certificate**: a .cer certificate issued by AppGallery Connect.
- **Profile**: a .p7b file that contains information such as an atomic service's bundle name, digital certificate information, list of certificate permissions that can be requested by the atomic service, and list of devices where the atomic service can be debugged (if the atomic service type is Release, the device list will be empty). Each atomic service package must contain a profile.

The signature configuration process is as follows: Generate a keystore file and CSR file > Apply for and download the debug certificate and profile in AppGallery Connect > Configure the signing information.

#### Generating a Keystore File and CSR File

#### Generating a Keystore File and CSR File Using Commands

Run the following command to generate a keystore file:

```
ascf generate-p12 --keyAlias <key-alias> --keystore <keystore-path> --keystorePwd <keystore-password> --keyPwd <key-password>
```

**generate-p12 used to generate a keystore file**

| Parameter | Supported Value | Description |
| --- | --- | --- |
| generate-p12 | - | Command for generating a .p12 keystore file. |
| --keyAlias | - | Key alias. |
| --keystore | - | Path of the keystore file. The file name extension is .p12. |
| --keystorePwd | - | Keystore password. |
| --keyPwd | - | Key password. |

Run the following command to generate a CSR file:

```
ascf generate-csr --keyAlias <key-alias> --keystore <keystore-path> --keystorePwd <keystore-password> --keyPwd <key-password> --outFile <output-csr-path>
```

**generate-csr used to generate a CSR file**

| Parameter | Supported Value | Description |
| --- | --- | --- |
| generate-csr | - | Command for generating a CSR file. |
| --keyAlias | - | Key alias. |
| --keystore | - | Keystore file path. |
| --keystorePwd | - | Keystore password. |
| --keyPwd | - | Key password. |
| --outFile | - | Path of the CSR file. The file name extension is .csr. |

#### Generating a Keystore File and CSR File in ASCF Assistant

In the atomic service project, click the atomic service icon ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1a/v3/exVWtWhSQgGUnNKINNAR2w/en-us_image_0000002818315033.png?HW-CC-KV=V1&HW-CC-Date=20261205T130650Z&HW-CC-Expire=31536000000&HW-CC-Sign=1364C65DC1EC86169C5B4347448DA3ACC052B34FC4066350EE1FD4D42FB86E18) to display the **Developer Home** page. Click **Configure** on the **Signature** row.

Click ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/97/v3/G_BRKhVtSDGWXVWoFuWNZQ/en-us_image_0000002789195640.png?HW-CC-KV=V1&HW-CC-Date=20261205T130650Z&HW-CC-Expire=31536000000&HW-CC-Sign=8CE50165376CDFA10B00D733C5C276155D3FB16818C5852C42E272EE948B6028), enter the required information on the dialog displayed, and click **Next**. A new keystore file is generated or an existing one is used.

Enter the required information and click **Finish**. Then the CSR file is generated.

#### Requesting a Debug Certificate and Profile

#### Prerequisites

You have prepared a CSR file.

#### Procedure

1. Sign in to [AppGallery Connect](https://developer.huawei.com/consumer/en/service/josp/agc/index.html) and choose **Certificates, app IDs, and profiles**.
2. In the navigation tree on the left, choose **Certificates** and click **New certificate**.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c4/v3/PkcODVLOQruy9L2IUfzcRQ/en-us_image_0000002818195103.png?HW-CC-KV=V1&HW-CC-Date=20261205T130650Z&HW-CC-Expire=31536000000&HW-CC-Sign=A99BBCADB68C7EF3C1C5F60AF833312D9A86B075441CEECA00833F0A48B74306)
3. Enter the certificate information in the **New certificate** window, and click **Submit**.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/28/v3/FSlxZPg7TUKgl1cTtS2DlQ/en-us_image_0000002789035704.png?HW-CC-KV=V1&HW-CC-Date=20261205T130650Z&HW-CC-Expire=31536000000&HW-CC-Sign=D04932997B615295C1EDBB1450622F64F82E1CC6466B826785A2A374E19357EE)
  | Parameter | Description |
  | --- | --- |
  | Certificate name | Custom certificate name, which contains a maximum of 100 characters. |
  | Certificate type | Select **Debug certificate**. |
  | CSR file | Upload the CSR file you have prepared. |
4. After the certificate request is approved, check information like the certificate name on the **Certificates** page. Click **Download** to save the generated certificate to the local device for subsequent signing and debugging.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3e/v3/fJ_UbJdsSRmXte8AMfA9YQ/en-us_image_0000002818315035.png?HW-CC-KV=V1&HW-CC-Date=20261205T130650Z&HW-CC-Expire=31536000000&HW-CC-Sign=8C1267550140800B8B025C837B7D709B3EF76CB2450537D2CBCE8A0A013F190A)

- A certificate becomes valid once it is successfully requested. Currently, for a developer who has completed identity verification, the debug certificate is valid for 180 days. For a developer who has not completed identity verification, the debug certificate is valid for 14 days. If issues such as the atomic service launch being blocked or an atomic service expiration message occur during debugging, first check whether the debug certificate has expired. Once the certificate expires, the atomic service can no longer be properly signed for debugging.
- In the debugging phase, if you update the debug certificate or configure a public key fingerprint, you need to update the debug profile.
- If the certificate becomes invalid or is revoked, it will no longer be available, and all profiles requested using the certificate will also become invalid or revoked. In this case, you need to request a new certificate and profile.
- A revoked certificate cannot be restored and all profiles requested using the certificate will become invalid. Exercise caution when performing this operation.

#### Configuring the Signing Information

Access the **Developer Home** page and check the atomic service signature configuration.

Click **Configure**.

After entering the required information, click **Apply** or **OK**. The configuration will be generated under the signingConfigs field in the **build-profile.json5** file.
