---
title: "(Optional) Configuring the App Signing Certificate Fingerprint"
source: https://developer.huawei.com/consumer/en/doc/doccenter-distribution/agc-help-signature-info-0000001628566748
fileName: agc-help-signature-info-0000001628566748
lang: en
section: "Listing, Distribution & Ops > Distribution > AppGallery Connect Help Center > Developing an App"
updated: "2025-11-06 01:46:22"
---
# (Optional) Configuring the App Signing Certificate Fingerprint

The signing certificate fingerprint is the digest of the app signing certificate (.cer file) and is used to verify app authenticity. If Huawei services (such as Account Kit) integrated into your app depend on the signing certificate fingerprint, you need to configure the signing certificate fingerprint in AppGallery Connect before debugging or releasing the app.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251106094621.16833861714421799121753738436232:50001231000000:2800:76B40F7719B7C793DEA80EF6651EC4033043C7E7DA5DEB9C325B83CB72A98925.png)

The signing certificates for debugging and release are different. Therefore, you need to configure the certificate fingerprint based on the certificate to be used before debugging and release.

The configuration method varies according to the app type.

- Android app
- HarmonyOS app or atomic service (earlier than API version 9)
- HarmonyOS app or atomic service (API version 9 or later)

#### For Android Apps

For an Android app, you need to generate a signing certificate fingerprint in CLI mode and configure the fingerprint certificate in AppGallery Connect. You can add a maximum of 10 signing certificate fingerprints for each Android app.

#### Generating a Signing Certificate Fingerprint

Before generating a signing certificate fingerprint, ensure that:

- You have created a signing certificate for the app.
- You have installed the JDK on your PC.

To generate a signing certificate fingerprint, do as follows:

- Windows
  1. Open the CLI using the cmd command, and run the cd command to go to the directory where keytool.exe is located. In the following example, the JDK is installed in the Program Files folder in drive C.
    ```
    cd C:\Program Files\Java\jdk\bin
    ```
  2. Run keytool -list -v -keystore <keystore-file> and respond as prompted. In the command, <keystore-file> indicates the absolute path to the app's signing certificate.
    Example:
    ```
    keytool -list -v -keystore C:\TestApp.jks
    ```
  3. Obtain the SHA-256 certificate fingerprint.
    ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251106094621.35457340531874417802346749474922:50001231000000:2800:DD6B1E519668FBB28A877C3354114BF52D90059E0BC1F2C34D5047C9D3170C20.png)
- macOS
  1. Open the Terminal.
    ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251106094621.82808713174194202934806893966723:50001231000000:2800:75758E72D3CAE77D07C41E4FBBCDDE202B98498ADA7EF76E83462F6CBA8E1749.png)
  2. Run keytool -list -v -keystore <keystore-file> and respond as prompted. In the command, <keystore-file> indicates the absolute path to the app's signing certificate.
    Example:
    ```
    keytool -list -v -keystore /Users/admin/Downloads/HmsDemo.jks
    ```
  3. Obtain the SHA-256 certificate fingerprint.
    ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251106094621.48574554370503166557153491357178:50001231000000:2800:761AD834EC2A74338551799D259A79D099C4DD6891AF8B4A876B47ADF5F3EB79.png)

#### Configuring the Signing Certificate Fingerprint

1. Sign in to AppGallery Connect and go to the project list.
2. Find your project in the project list and click the desired app.
3. Go to **Project settings** > **General information**. In the **App information** area, click **Add** next to **SHA-256 certificate fingerprint**.
  ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251106094621.93636499579078200865836988820808:50001231000000:2800:1171F0198A0B9A7C9013161C6AF0E0CF33EAB27C77D4A2E788EF2A34D0A2A3C9.png)
4. Enter the signing certificate fingerprint obtained in 3 in the text box and click Save.
  ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251106094621.33038824354921733123782603992140:50001231000000:2800:5D0A6D00A0A49C320C7240973CBA9FEF736D5F3E80BBC696084FC3B1D6BB1F52.png)
  The fingerprint configuration takes effect in about 10 minutes.
  ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251106094621.50039592051800383238288107254165:50001231000000:2800:71B4214D75AE4923C33CA2E09988B993A819B8D2D6917590A211560B40BB7723.png)

#### (Optional) Deleting a Signing Certificate Fingerprint

You can delete unnecessary fingerprints.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251106094621.54853713016697308847937714736806:50001231000000:2800:19E3F156B9CB3ADFA8FB37E0EED825904F91B3ECE2BB73A4DB3E067571FA98EB.png)

Deleting fingerprints will cause all API calls that need to verify app authenticity to fail. Exercise caution when performing this operation.

1. Sign in to AppGallery Connect and go to the project list.
2. Find your project in the project list and click the desired app.
3. Go to Project settings > General information, find the fingerprint to be deleted next to SHA-256 certificate fingerprint in the App information area, and click ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251106094621.08222813605903785349654725078097:50001231000000:2800:11457973A848EC502E737445DBDBCE255720FAC7B5A20FA9C83CCF5EC21B8B52.png).
  ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251106094621.30200750178367199722488100362551:50001231000000:2800:4575AB86D2122776CFF13B96C62480A0DDF89764884580C8A56D72EF7B14FADE.png)
4. In the displayed dialog box, confirm the fingerprint information and click OK.
  ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251106094621.56231873007500036024040050868324:50001231000000:2800:32B0143F028B212EB72992C0AFD7FD14DA1BF24C642823558A970D7D379D88B3.png)

#### For HarmonyOS Apps or Atomic Services (Earlier than API Version 9)

If the API version supported by your HarmonyOS app or atomic service is earlier than API version 9, you can manually generate a signing certificate fingerprint in CLI mode or use DevEco Studio to automatically generate a signing certificate fingerprint, and then configure the obtained fingerprint certificate in AppGallery Connect. You can add a maximum of 10 signing certificate fingerprints for each app or atomic service.

#### Manually Generating a Signing Certificate Fingerprint

Before you do this, ensure that the [keystore file (in .p12 format) and CSR file (in .csr format)](https://developer.huawei.com/consumer/en/doc/harmonyos-guides-V2/publish_app-0000001053223745-V2#section9752152162813) have been generated using DevEco Studio or the CLI.

To generate a signing certificate fingerprint, do as follows:

- Windows
  1. Open the CLI using the cmd command, and run the cd command to go to the directory where keytool.exe is located. In the following example, the JDK is installed in the Program Files folder in drive C.
    ```
    cd C:\Program Files\Java\jdk\bin
    ```
  2. Run keytool -list -v -keystore <keystore-file> and respond as prompted. In the command, <keystore-file> indicates the absolute path to the app's or atomic service's signing certificate.
    Example:
    ```
    keytool -list -v -keystore D:\harmony\key\myApplication.p12
    ```
  3. Obtain the SHA-256 certificate fingerprint.
    ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251106094621.39617441118822226136209739974703:50001231000000:2800:AEF836F2B1E95C29EB73CF5333CB59BBA681BE7353D24AD4A49E334125417996.png)
- macOS
  1. Open the Terminal.
    ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251106094621.15688611135042353464162200178651:50001231000000:2800:6A972D869D9F82486E44B990FDFE9E03FA320FAFDA70858FA629A5A47D3CF433.png)
  2. Run keytool -list -v -keystore <keystore-file> and respond as prompted. In the command, <keystore-file> indicates the absolute path to the app's or atomic service's signing certificate.
    Example:
    ```
    keytool -list -v -keystore /Users/xxxxxx/Downloads/myApplication.p12
    ```
  3. Obtain the SHA-256 certificate fingerprint.
    ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251106094621.35911350577185557452002933400098:50001231000000:2800:8C621C0B3EA10B569562E079EF511AE602B0EBE0561DCA932B85D4CC36812523.png)

#### Automatically Generating a Signing Certificate Fingerprint

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251106094621.06118780535784898335932125908307:50001231000000:2800:EAD6F45FF24B4655F763A971410ADA00A6E2940311F9AE02D85DA1C670B38DD5.png)

A signing certificate fingerprint can be automatically generated only in DevEco Studio 3.0 Beta2 3.0.0.803 or later.

1. Open DevEco Studio, click the Signing Configs tab, and click the fingerprint icon next to Store file(*.p12).
  ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251106094621.77677503266471703065013794886320:50001231000000:2800:F8E52D95B56F5FD03A9A2677CA1ADB864A5C3CED5EC9090F30B3924C460CA10C.png)
2. Copy and save the automatically generated signing certificate fingerprint that is displayed in the Certificate Fingerprint window.
  ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251106094622.21336972064331372311727662060786:50001231000000:2800:46588C021D19B68A71A0B6CCB616E4F32795FDD0D3E76D988C7E5A864904A339.png)

#### Configuring the Signing Certificate Fingerprint

1. Sign in to AppGallery Connect and go to the project list.
2. Find your project in the project list and click the desired app or atomic service.
3. Go to Project settings > General information. In the App information area, click Add public key fingerprint next to SHA-256 certificate fingerprint/public key fingerprint.
  ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251106094622.10133975278417046075466093450543:50001231000000:2800:C4A61FE66CCDC46BB387EB3F154DA7F8F29C0D1447C59F4C542CC3E03E1D121F.png)
4. In the Add SHA-256 public key fingerprint dialog box, set How to add to Enter fingerprint, enter the signing certificate fingerprint you have obtained in the text box, and click OK.
  ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251106094622.16594500245115302264290014303265:50001231000000:2800:34944CEB42ABDF82704E3910BBB8F35A0232ECF7F89DAFD39F4B926818E1B28F.png)
5. After the fingerprint is added, you can find it next to SHA-256 certificate fingerprint/public key fingerprint.
  ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251106094622.29542195897771729594328945513612:50001231000000:2800:844B0E705E29B01A44F98ED101C183E56569D4116401121FCCC25D638B94F961.png)
  The fingerprint will take effect within 25 hours after being added. If you need the fingerprint to take effect more quickly, go to the next step.
  ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251106094622.66025497246739257764310278743626:50001231000000:2800:489D2CA6EA88C21D945C7CE6D8DEAEA40C79FC6326FA343C4FFF7756C616187F.png)
6. (Optional) If you want the public key fingerprint to take effect more quickly, change the value of versionCode in the app.json5 file of the app or atomic service project 10 minutes after the fingerprint is added. For example, change the original value 1000000 to 1000001.
  ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251106094622.38544444192314380405308493380282:50001231000000:2800:3EBE283B6962A92F1D4F295A654DA86123E1EAC021CEF1E34B55A37C32AD892C.png)

#### (Optional) Deleting a Signing Certificate Fingerprint

You can delete unnecessary fingerprints.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251106094622.29275070525178510170165935954395:50001231000000:2800:35D0DF53FB058C57C42805586DE888E8E7B3C803B62E17FCBF81B8745A697268.png)

Deleting fingerprints will cause all API calls that need to verify app authenticity to fail. Exercise caution when performing this operation.

1. Sign in to AppGallery Connect and go to the project list.
2. Find your project in the project list and click the desired app or atomic service.
3. Go to Project settings > General information, find the public key fingerprint to be deleted next to SHA-256 certificate fingerprint/public key fingerprint in the App information area, and click ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251106094622.64574557234950114901454453648184:50001231000000:2800:7791EADB17EA5FE4525AF1CE5D70AA20BF1E29A33C5C8108B9A7ABC57A9B151D.png).
  ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251106094622.89515022592179715330617724611577:50001231000000:2800:F0D88D75313E8EBB7352D3532B811A32F8F4BD8D04E9D298E8C66E4A14AF7B94.png)
4. In the displayed dialog box, confirm the fingerprint information and click OK.
  ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251106094622.26576881597512197588004104142302:50001231000000:2800:9A9CEE1FA3363369BF2F2E755B5BA6E09D3407CC1228A1A125B5D93A35DEDDDE.png)

#### For HarmonyOS Apps or Atomic Services (API Version 9 or Later)

For details about how to configure fingerprints for HarmonyOS apps or atomic services (API version 9 or later), please refer to [Configuring a Public Key Fingerprint](https://developer.huawei.com/consumer/en/doc/doccenter-submission/agc-help-cert-fingerprint-0000002278002933).
