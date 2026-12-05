---
title: "Signing Your App/Atomic Service Manually"
source: https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-signing-manual
fileName: ide-signing-manual
lang: en
section: "Tools > Development tool > DevEco Studio (Windows/macOS Edition) > Coding and Debugging > Configuring a Debug Signature"
updated: "2026-12-03 06:50:46"
---
# Signing Your App/Atomic Service Manually

#### Function Description

HarmonyOS uses digital certificates (.cer) and profiles (.p7b) to ensure app/atomic service integrity. Before requesting a debug certificate and a profile, you need to use DevEco Studio to generate a key stored within a .p12 keystore file and a CSR file (in .csr format).

Basic concepts

- Key: a public and private key pair saved in a .p12 keystore file, used in asymmetric encryption for digital signature and verification.
- CSR: a .csr file containing the public key from the key pair, as well as the common name, organization name, organizational unit, and other information. It is used to request a digital certificate from AppGallery Connect.
- Digital certificate: a .cer certificate issued by AppGallery Connect.
- Profile: a .p7b file that contains information such as the HarmonyOS app/atomic service's bundle name, digital certificate information, list of certificate permissions that can be requested by the app/atomic service, and list of devices where the app/atomic service can be debugged (if the app/atomic service type is Release, the device list will be empty). Each app/atomic service package must contain a profile.

#### Generating a Key and CSR

**DevEco Studio 6.1.0 Beta2 or later**

1. On the menu bar, choose **Build** > **Generate Key and CSR**.
2. In the **Generate Key and CSR** dialog box, click **Select an existing key** to select an existing keystore file (.p12 file that contains a key). If no keystore file is available, create one. The following describes how to generate a key using the created keystore file.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b1/v3/O3Bd1N32RiaAdOiodnTi_g/en-us_image_0000002792862780.png?HW-CC-KV=V1&HW-CC-Date=20261205T130403Z&HW-CC-Expire=31536000000&HW-CC-Sign=6F588A313B59114E3F19DB21E6666F016BA98B0E117B5CE1FDD4E5976EC32D2B)
3. In the **Generate Key** interface, set the following parameters and click **Next**.
  - Keystore Name: name of the .p12 file. The value can contain only letters, digits, underscores (_), hyphens (-), and periods (.).
  - Select file save path: path for storing the keystore file.
  - Key store password: keystore password, which must be at least 8 characters long and contain characters from at least two of the following categories: uppercase letters, lowercase letters, digits, and special characters. Make a note of the password. You will need it when configuring the signature.
  - Confirm password: Enter the keystore password again.
  - Alias: key alias. Make a note of the alias. You will need it when configuring the signature.
  - Advance Setting: (optional) advanced settings of the keystore file.
    - Validity(years): (optional) certificate validity period. A validity period of 25 years or longer is recommended to cover the entire lifecycle of your app/atomic service.
    - First and last name: (optional) common name, which can be the app name or your name.
    - Organizational unit: (optional) organizational unit, which can be the department name or, for individual developers, your name.
    - Organization: (optional) organization name, which can be the full name of your company or your name.
    - City or locality: (optional) city or region.
    - State or province: (optional) state or province.
    - Country code(XX): (optional) country/region code.
    The values of **First and last name**, **Organizational unit**, **Organization**, **City or locality**, and **State or province** must contain fewer than 64 characters and cannot contain double quotation marks ("), backslashes (\), or backticks (`).
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/45/v3/O8CErXFTTjaCDVx3uJ5kQg/en-us_image_0000002821822683.png?HW-CC-KV=V1&HW-CC-Date=20261205T130403Z&HW-CC-Expire=31536000000&HW-CC-Sign=A603ADA9B2FECD261784E22618DCC9097C674AB662FE75B1B2A8B5D9C8793B5B)
4. In the **Generate Certificate Request File (CSR)** interface, set the CSR file name and storage path, and click **Finish**.
  - CSR File Name: name of the CSR file. The value can contain only letters, digits, underscores (_), hyphens (-), and periods (.).
  - Select file save path: path for storing the CSR file.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1d/v3/Um_qEBBZSdiAqB5NA213_w/en-us_image_0000002792862784.png?HW-CC-KV=V1&HW-CC-Date=20261205T130403Z&HW-CC-Expire=31536000000&HW-CC-Sign=76C32622D4A6DBC61C4A5FA3D44C084DE28CAC93E2DFA29B316590E460BAE21D)
5. The CSR file is created successfully. You can obtain the generated keystore file (.p12) and CSR file (.csr) from the storage path.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7f/v3/2e_w1DygSNKo5klq8TBseQ/en-us_image_0000002793022740.png?HW-CC-KV=V1&HW-CC-Date=20261205T130403Z&HW-CC-Expire=31536000000&HW-CC-Sign=497F1DBCCDAD1C964E47F7A73B8767D87C17BF4B3F609A2E6B49EAE0981A788A)

**Versions earlier than DevEco Studio 6.1.0 Beta2**

1. On the menu bar, choose **Build** > **Generate Key and CSR**.
  If you have a local key, click **Skip** in the **Generate Key** interface and use the local key to generate a CSR file.
2. For **Key store file**, click **Choose Existing** to select an existing .p12 keystore file or **New** to create one. The following describes how to generate a key using the created keystore file.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3a/v3/kD5roqLwRQ-Y7joeOL5CYQ/en-us_image_0000002793022744.png?HW-CC-KV=V1&HW-CC-Date=20261205T130403Z&HW-CC-Expire=31536000000&HW-CC-Sign=40EF78347C6640F2D91C89D02698C25A88403771EDA5E5E090FF3FC78F58DE5D)
3. In the **Create Key Store** dialog box, set the following parameters and click **OK**.
  - Key store File: Select the path for storing the keystore and enter the .p12 file name.
  - Password: Set the keystore password, which must contain at least 8 characters that include two types of the following: uppercase letters, lowercase letters, digits, and special characters. Make a note of the password. You will need it when configuring the signature.
  - Confirm password: Enter the keystore password again.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a4/v3/vEDe5xwUSdadLUZUWDwA-Q/en-us_image_0000002821742683.png?HW-CC-KV=V1&HW-CC-Date=20261205T130403Z&HW-CC-Expire=31536000000&HW-CC-Sign=CCD3803A3A5B35A77EB404EB9CF39C2A0DEA26F55EC4C9B3D28E4612BD9CCB92)
4. In the **Generate Key and CSR** dialog box, set the following parameters and click **Next**.
  - Alias: (mandatory) alias of the key. Make a note of the alias. You will need it when configuring the signature.
  - Password: (mandatory) password of the key, which is automatically filled in and the same as the keystore password.
  - Validity(years): (optional) certificate validity period. A validity period of 25 years or longer is recommended to cover the entire lifecycle of your app/atomic service.
  - First and last name: (optional) common name, which can be the app name or your name.
  - Organizational unit: (optional) organizational unit, which can be the department name or, for individual developers, your name.
  - Organization: (optional) organization name, which can be the full name of your company or your name.
  - City or locality: (optional) city or region.
  - State or province: (optional) state or province.
  - Country code(XX): (optional) country/region code.
  The values of **First and last name**, **Organizational unit**, **Organization**, **City or locality**, and **State or province** must not contain double quotation marks ("), backslashes (\), or backticks (`), with their lengths in the range (0, 64).
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/69/v3/r4Y3K26KRx2pBetTpaa8Uw/en-us_image_0000002793022748.png?HW-CC-KV=V1&HW-CC-Date=20261205T130403Z&HW-CC-Expire=31536000000&HW-CC-Sign=9B877234657EF8B69FCDDD2B7819BB9E21EBB2B825818F74CF26BF09BFCBA765)
5. In the **Generate Key and CSR** dialog box, set the CSR directory, including the file name.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/96/v3/w0VYNu9zTj-PcNd477jFEg/en-us_image_0000002821822685.png?HW-CC-KV=V1&HW-CC-Date=20261205T130403Z&HW-CC-Expire=31536000000&HW-CC-Sign=61B92FA060AD99EFB2B8A10762A47013C9B81A99D82F63C95CEBF9A2EA50C9E5)
6. Click **Finish**. You can then obtain the generated keystore file (.p12), CSR (.csr), and **material** folder (for storing password encryption materials) from the storage path.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/dc/v3/x-lrUds2StaWsMYvMz4nYw/en-us_image_0000002793022752.png?HW-CC-KV=V1&HW-CC-Date=20261205T130403Z&HW-CC-Expire=31536000000&HW-CC-Sign=72B7B9C1D7EE70389479FC63017255E0F461B32E59B3BDC9F6BDAD050EE8BA2A)

#### Requesting a Debug Certificate

Use the generated CSR file (.csr) to request and download a debug certificate in AppGallery Connect, and save the generated certificate to your local device for requesting a debug profile. For details, see

Requesting a Debug Certificate

.

If you haven't registered the app in AppGallery Connect, complete registration before proceeding. For details, see [Creating a HarmonyOS App](https://developer.huawei.com/consumer/en/doc/doccenter-submission/agc-help-create-app-0000002247955506).

#### Requesting a Debug Profile and Adding Permission Information

1. (Optional) [Request ACL permissions](https://developer.huawei.com/consumer/en/doc/doccenter-submission/agc-help-apply-acl-0000002394212138) (if required) in AppGallery Connect. Then, add the permission information to the configuration file in DevEco Studio.
  - If your app requires the use of restricted permissions for special scenarios, request them at this step; otherwise, the app will be rejected during review. For details about the scenarios where the restricted permissions can be used, see Restricted Permissions.
  - Ensure that the information about the scenarios and functionalities you provided for requesting the restricted permissions is accurate. If the usage of restricted permissions within your app exceeds the scope you requested, or the scenarios or functionalities that use the permissions are beyond the scope specified when you requested the permissions, your app's release will be affected.
  To declare required permissions, add the
  requestPermissions
  or
  reqPermissions
  field in your module's
  module.json5
  (stage model) or
  config.json
  (FA model) file. Here is an example for adding the
  ohos.permission.ACCESS_DDK_USB
  permission to a stage model project:
  ```
  {
    "module": {
      "requestPermissions": [{
        "name": "ohos.permission.ACCESS_DDK_USB",
      }],
    }
  }
  ```
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d5/v3/NheLaXVAS3agK4fOHQBuSQ/en-us_image_0000002821742693.png?HW-CC-KV=V1&HW-CC-Date=20261205T130403Z&HW-CC-Expire=31536000000&HW-CC-Sign=F3F937D9B82BAD30F2F0DC1171C1B2C9E465BF8E45A721AB505AC2BAA62DECE7)
2. Use the generated debug certificate to request and download a profile in AppGallery Connect, and save the generated profile to your local device for signature configuration. For details, see [Requesting a Debug Profile](https://developer.huawei.com/consumer/en/doc/doccenter-submission/agc-help-debug-profile-0000002248181278).

#### Configuring Signature Information

1. Choose File > Project Structure > Project > Signing Configs, deselect Automatically generate signature and Associate with registered application, and configure paths and other information for the key (.p12 file), profile (.p7b file), and digital certificate (.cer file). After the configuration is complete, click Apply.
  - Store file: Select the .p12 keystore file generated in Generating a Key and CSR.
  - Store password: Enter the key store password, which must match the keystore password entered when generating a key and CSR.
  - Key alias: Enter the alias of the key, which must match the alias entered when generating a key and CSR.
  - Key password: Enter the key password, which must match the store password entered when generating a key and CSR.
  - Sign alg: Specify the signing algorithm, fixed to SHA256withECDSA.
  - Profile file: Select the .p7b profile file generated when requesting a debug profile and adding permission information.
  - Certpath file: Select the .cer digital certificate generated in Requesting a Debug Certificate.
  - The Store file, Profile file, and Certpath file fields support relative paths, starting from the root directory of the project.
  - The keystore file, keystore password, key alias, key password, profile file, and certificate file must form a matching set to ensure successful signing. If a failure occurs, check the error message, modify your configuration accordingly, and retry the signing process.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/76/v3/Ym5san_XTdaCNBOiilj2Dw/en-us_image_0000002821742689.png?HW-CC-KV=V1&HW-CC-Date=20261205T130403Z&HW-CC-Expire=31536000000&HW-CC-Sign=89592FD75201945101EADF119E4601EFD89D8A9813A7131AA24EA8815649BF2D)
2. View the signing configuration.
  Method 1: After configuration, hover over ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a2/v3/LE2vXULGSWSXidKMSNxhEA/en-us_image_0000002792862776.png?HW-CC-KV=V1&HW-CC-Date=20261205T130403Z&HW-CC-Expire=31536000000&HW-CC-Sign=C96393A53ABC0C742719E31304B08D84B515FC1667FBA399BBB422440093BB13) next to **Provisioning Profile: DevEco Manage Profile** to view details such as the certificate validity period, bundle name, common name (enterprise name), ACL permissions, and open capabilities.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/87/v3/d9WBUEv_TE-hEw1dxKQkAQ/en-us_image_0000002792862772.png?HW-CC-KV=V1&HW-CC-Date=20261205T130403Z&HW-CC-Expire=31536000000&HW-CC-Sign=4B387D59104EF2386032EA33422D018A3BC903D6DEF4731B4741628E9AB0D797)
  Method 2: For versions earlier than 26.0.1, open the project-level **build-profile.json5** file and check the signing configuration under **signingConfigs**. For 26.0.1 and later versions, check the configuration in the signing file (**build-profile.json5** or **sign-config.json5**) containing the signing scheme **${default}**.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d2/v3/ljJCdg9fQJa0NJa192m28Q/en-us_image_0000002821742681.png?HW-CC-KV=V1&HW-CC-Date=20261205T130403Z&HW-CC-Expire=31536000000&HW-CC-Sign=C9FA56E2E5CFBE40AA4A195F9C4006621FAAFBD5D08FB8FE8FFEFBCA0B5B4DCC)
