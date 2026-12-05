---
title: "How Do I Obtain the App Fingerprint?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/wearengine_faq-9
fileName: wearengine_faq-9
lang: en
section: "Guides and API references > Guides > System > Hardware > Wear Engine Kit > FAQs About Wear Engine"
updated: "2026-12-02 11:53:10"
---
# How Do I Obtain the App Fingerprint?

#### Apps on iOS Phones

Apps on iOS phones do not have fingerprint information. You need to enter a non-empty character string as the fingerprint. For details, please refer to [Sending P2P Messages from Your Phone App](https://developer.huawei.com/consumer/en/doc/connectivity-Guides/phone-send-message-ios-0000001875158886#section795719274334).

#### Apps on Android Phones

During app development on Android phones, the app fingerprint is an SHA-256 fingerprint. The procedure is as follows:

1. Generate a signing certificate. For details, please refer to [Configuring the Signing Certificate](https://developer.huawei.com/consumer/en/doc/connectivity-Guides/addingappid-packagename-0000001050818013#section1041814153312).
2. Use the Keytool in the JDK to export the SHA-256 information from the signing certificate.
  **Windows**
  a. Open the cmd command line tool and run the **cd** command to go to the directory where **keytool.exe** is located.
  b. Run the **keytool -list -v -keystore <keystore-file>** command, where **<keystore-file>** indicates the absolute path to the app's signing certificate.
  Example:
  ```
  cd C:\Program Files\Java\jdk\bin
  keytool -list -v -keystore C:\TestApp.jks
  ```
  **macOS**
  Open the Terminal, run the **keytool -list -v -keystore <keystore-file>** command, where **<keystore-file>** indicates the absolute path to the app's signing certificate, and follow the instructions.
  Example:
  ```
  keytool -list -v -keystore /Users/admin/Downloads/Demo.jks
  ```
3. Obtain the SHA-256 fingerprint. The following figure shows an example on Windows.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8b/v3/U6DzvoLvQGilrA19gntjcg/en-us_image_0000002828669755.png?HW-CC-KV=V1&HW-CC-Date=20261205T130443Z&HW-CC-Expire=31536000000&HW-CC-Sign=82A34BEEEE8E8CB255FC137DF800785E7C658400EFE08104F257CA148EE0C800)

#### Apps on Phones Running Versions Earlier Than HarmonyOS 5.0

For app development on phones running versions earlier than HarmonyOS 5.0 (such as HarmonyOS 2.x/3.x/4.x), the app fingerprint is an SHA-256 fingerprint. For details, please refer to [Apps on Android Phones](#apps-on-android-phones).

#### Apps on Devices Running HarmonyOS 5.0 or Later

- For apps on phones, tablets, and wearables, the app fingerprint is the app ID provided by AppGallery Connect.
  Sign in to [AppGallery Connect](https://developer.huawei.com/consumer/en/service/josp/agc/index.html), choose **Development and services**, find your desired app, and click it to access the **Project settings** page. On the **General information** tab page, find the app ID under **App information**.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/41/v3/EJfaiWihRXaI8TYq3sPgLg/en-us_image_0000002800269870.png?HW-CC-KV=V1&HW-CC-Date=20261205T130443Z&HW-CC-Expire=31536000000&HW-CC-Sign=F861F09B6CFDBACAF251AC0223E25074C30F88EB7D08ADD8EEF0CCF9C033E860)
- For apps on lite wearables, the app fingerprint is the app bundle name followed by **_base64Encode(Public key)**. The procedure is as follows:
  1. Open the [digital certificate (.cer) file](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-signing) in a text editor. Then copy the last **BEGIN CERTIFICATE** block, including **BEGIN CERTIFICATE**, **END CERTIFICATE**, and all content between them, to a new text file to create a new .cer file.
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/53/v3/LC6y6QVOQa-jqw6WPLNN2g/en-us_image_0000002800109934.png?HW-CC-KV=V1&HW-CC-Date=20261205T130443Z&HW-CC-Expire=31536000000&HW-CC-Sign=BF7FDB593A970092CA8CD8F1BE60EBF300C45ED2FB34B3AEA33C4B3D1DB22312)
  2. Obtain the public key (**pubKey**).
    **Windows**: Open the .cer file, and click **Details** and **Public key** to obtain the public key.
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/78/v3/eenB1UrbRZCyJuEJP6mKcA/en-us_image_0000002828549829.png?HW-CC-KV=V1&HW-CC-Date=20261205T130443Z&HW-CC-Expire=31536000000&HW-CC-Sign=03F940E7E4C7FBE8B9DD5707672022C5CAD9733029848C7E45EE6FFA7A332B43)
    **macOS**: Run the **openssl x509 -in test.cer -text -noout** command, where **test.cer** is the name of the new .cer file.
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7d/v3/nDUPOPurQU6qW4_GqRYYxA/en-us_image_0000002828669757.png?HW-CC-KV=V1&HW-CC-Date=20261205T130443Z&HW-CC-Expire=31536000000&HW-CC-Sign=2D8B846E96CA9EAE65D98FB1B7449A8499C4E512202C0583271D9070D2F0382C)
  3. Base64-encode the **pubKey**.
    Remove all spaces and colons from the public key obtained in the previous step. For example, after removal, the value becomes **04d929a057d784d95dcf7a15dcdea9d88aeb0a7b86fdafdf5b83bc5435917f2a3dcaa6f97b355462bc5301e00c4ed8aa4165e2111ec77f4b03abca02b06a212b**. Then Base64-encode this value to obtain **BNkXKaBX14TZXc96FdzeqdiK6wp7hv2v31uDvFQ1kX8qPcqm+Xs1VGK8UwHgDE7YqkFl4hEex39LA6vKArBqISs=**. You can use a third-party website (for example, [tomeko.net](https://www.tomeko.net/online_tools/hex_to_base64.php?lang=en)) to perform transcoding.
  4. The fingerprint is the app bundle name followed by **_base64Encode(pubKey)**, for example: **com.huawei.wearengine_BC5Z9/29Yn93xSa9XkQ2HN5GikugmXjor9se0VwnOENK9t4uFK4VlRpOHv4B3lphjIa7P6Sh61CFRsT0MZNhuV8=**.
