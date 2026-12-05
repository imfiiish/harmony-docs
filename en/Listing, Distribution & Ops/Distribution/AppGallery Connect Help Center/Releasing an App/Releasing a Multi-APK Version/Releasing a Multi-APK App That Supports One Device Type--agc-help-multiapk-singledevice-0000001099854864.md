---
title: "Releasing a Multi-APK App That Supports One Device Type"
source: https://developer.huawei.com/consumer/en/doc/doccenter-distribution/agc-help-multiapk-singledevice-0000001099854864
fileName: agc-help-multiapk-singledevice-0000001099854864
lang: en
section: "Listing, Distribution & Ops > Distribution > AppGallery Connect Help Center > Releasing an App > Releasing a Multi-APK Version"
updated: "2025-11-06 01:46:49"
---
# Releasing a Multi-APK App That Supports One Device Type

During actual development, a single APK of an app sometimes cannot cover all target devices, or an APK is too large as it contains resource files with different configurations. To solve this, AppGallery Connect supports the release of multi-APK apps that support one device type.

You can release multiple APKs for an app that supports a single device type. Each APK is a complete app version configured for different devices. The APKs are independent of each other, but share the same app information and must use the same package name and signature.

AppGallery Connect distributes the configurations specially made for each APK and those completed in AppGallery Connect to devices covered by the APK. A user can search for only one APK version on AppGallery.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251106094647.33120836874620869356235824968448:50001231000000:2800:220BA146E71FC72C10C7692FCBEB46968EA41A17F0E3485115EA43B3D26C83C5.png)

- A multi-APK version is maintenance-intensive. Therefore, it is strongly recommended that you use only one APK or App Bundle to support all devices.
- Currently, multi-APK distribution is supported only for Android apps.

#### Multi-APK Distribution Rules

AppGallery Connect controls the distribution of the multi-APK version by using the combination of following filter criteria:

- CPU architecture
  You can release different APKs for the 32-bit and 64-bit CPU architectures by adding the libraries required by the corresponding CPU architecture to each APK.
  When multiple APKs are distributed only based on the CPU architecture, the distribution scopes of the APKs may overlap. For example, one APK supports only the 32-bit CPU architecture, and the other APK supports both the 32-bit and 64-bit CPU architectures.
  If only the CPU architecture is used as the filter criterion, you can set different version codes for the APKs. Devices within the overlapping range will receive the APK with the highest version code.
  If the devices supported by each APK overlap and the version codes are the same, you need to [manually confirm the distribution CPU architecture](#EN-US_TOPIC_0000001099854864__li155941748291) when uploading the APKs. Otherwise, you cannot submit the APKs for review.

- uses-sdk: platform version, that is, the API level supported by an APK.
  The **android:minSdkVersion** attribute is used to declare the earliest system version supported by the APK. For example, you can set the lowest API levels to 16 and 21 for two APKs.
  ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251106094647.11194971879486985456692554285075:50001231000000:2800:D9B5B1A2C0F8D7FD077FE36E5A29E93250D651B68402DB0158AA8D466B812348.png)
  If you use **uses-sdk**, set **versionCode** to a later version for APKs that support a larger **android:minSdkVersion** to ensure that users can update your app.
  If only **uses-sdk** is used as the filter criterion, the APKs' version codes must be different. Devices within the overlapping range will receive the APK with the highest version code.

#### Multi-APK Release Process

The process of releasing a multi-APK app that supports a single device is as follows.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251106094647.16224556292466790747946903703703:50001231000000:2800:CBF2425143506E33D957E627C61DD2F5EC91472760721B69A1683AF7D05BC062.png)

#### Creating a Multi-APK App That Supports One Device Type

For details, please refer to [Creating an Android App](https://developer.huawei.com/consumer/en/doc/doccenter-distribution/agc-help-createapk-0000001912873100).

#### Releasing a Multi-APK App That Supports One Device Type

1. Create multiple APKs and configure the version code and filter criteria for each APK. For details, please refer to Multi-APK Distribution Rules.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251106094647.66334088031027921382949260047974:50001231000000:2800:BFB3A0D5C7FB061188D950434ABCEBC7E9833953561940801507F6B427791240.png)

The APKs must share the same package name and signature key.

1. Sign in to AppGallery Connect and click Apps and atomic services.
2. Click the Android tab and click your app to be released from the list. You will be taken to the App information page.
  ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251106094647.00374142971527313076693198534029:50001231000000:2800:956AD35E6C09E5FB87DCB05EB2A453CEDBDEAAB0B7113ABEFF4ECC71DFBE9FE6.png)
3. Configure the app and click Next. The Draft page is displayed.
  ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251106094647.31991249028989534169131533740687:50001231000000:2800:B134BBBB69E53CA35408E6383B78714CFFCF5BBC424E211CADACAFF96D91B993.png)
  Multiple APKs share the same app information.

1. In the App version (Support multiple APKs) area, click Manage packages. In the displayed dialog box, click Upload.
  ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251106094647.03816461729661127353398046676890:50001231000000:2800:D19069E95F2D8B5667DA74066A85A1C1DF36F0C4E9027E16AFFC6E3DDC9A6022.png)

1. On the Upload package page, click + to upload multiple APKs.
  ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251106094648.48090660720569168130147337030630:50001231000000:2800:9F7E7A36EE2BC4E623183EF1766B0DB36DF877E41D36FFE9D59137796DBBD369.png)
  A multi-APK version supports up to 20 APKs. The size of each APK cannot exceed 4 GB.
  Ensure that the SHA-256 value of each APK is unique.
  For details about the error messages that may be displayed during package upload, please refer to [Error Messages](#section683614616498).

1. After the APKs are uploaded, the ABI column displays the CPU architecture supported by each APK. If one APK's supported CPU architecture is not detected, both 32-bit device and 64-bit device are selected by default.
  You can manually change the CPU architecture supported by each APK. However, ensure that the selected CPU architecture is the same as the actual one supported by the APK. Otherwise, the operation will fail. For example, you can select a 32-bit device, 64-bit device, or both for an APK that supports the 32-bit architecture, but you cannot select a 32-bit device for an APK that supports the 64-bit architecture.
  ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251106094648.33698250057892801076946138673012:50001231000000:2800:8931CC4F53A2B8DA57FBF9FFC5F8FBC31C98D092579A2D6C2C79A666DDB3339A.png)
  If you do not manually specify the CPU architecture supported by each APK, the system will distribute the APK based on the automatically detected CPU architecture. If you manually specify the CPU architecture, your APKs will be distributed based on your settings.
  If the devices supported by each APK overlap and the version codes are the same, you are advised to specify the distribution devices of each APK. Otherwise, you cannot submit the APKs for review.
  ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251106094648.59384034225235414147378153557305:50001231000000:2800:95C84A774535D5D31396C3C9F633F207D9BFB670FA8D083E4E583E223F9CF2D2.png)
  The app package list is displayed.
  ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251106094648.04808912806956692188609927844322:50001231000000:2800:C0D129A0F2F4534E930B251D5DD1D3FED88E249C502B9090E8384C99B13C8D4D.png)
2. Fill in other release information by referring to Releasing an App (APK) and click Submit.
  ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251106094648.81052266630026112219947016365003:50001231000000:2800:B483A4985D251AC7B38261BEDEE0995BC26440038DDF9BDBD8B5AAA241D0526C.png)
  If the devices supported by different APKs overlap and the version codes are the same, but you do not manually distinguish the devices after uploading the APKs, the system will display a dialog box, asking you to manually confirm the distribution devices. To modify them, click **Change now** in the dialog box. For details, please refer to [7](#EN-US_TOPIC_0000001099854864__li155941748291).
  For details about the error messages that may be displayed when you submit the APKs for review, please refer to [Error Messages](#section683614616498).
  After the app is submitted, you can view its status in
  Status
  on the
  Version information
  page. The app will be successfully released after being approved.
  ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251106094648.44312927379984474453497504094813:50001231000000:2800:76E9D415AD2BF2C4BE7A9F6FFC4BB04DB813D94E47114D3A94D3FD4F5EF6A215.png)
  Your app is approved only when all submitted APKs meet the requirements. After your app is released, users can find it on AppGallery.

#### Updating a Multi-APK App That Supports One Device Type

After your multi-APK app is released, you can update it.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251106094648.43981189422571758046118296607918:50001231000000:2800:3D9773FDFED5155DA9AEE9860E1515C40084E680EC08937A7036B96A70A96FBD.png)

In AppGallery Connect, multi-APK versions, common APK versions, and App Bundle versions can be updated to each other. For example, you can use a common APK to release an app for the first time, and then update it in multi-APK version release mode. You can also enable App Signing and release the app in App Bundle format for subsequent updates.

#### Version Update Rules

To update a multi-APK app for a single device, set the version code of the new version complying with the following requirements:

- If the filter dimensions of the new version and released version do not overlap, the minimum version code of the new version must be greater than the maximum version code of the released version.
- If the filter dimensions of the new version and released version completely overlap, the version code of the new version must be greater than or equal to that of the released version in each overlapping dimension.
  For example, if the supported CPU architecture is configured as a filter criterion for both the new and released version, A1 and A are completely overlapped, B1 and B are completely overlapped, and the version code must meet the following requirements.
  | Version | App Package | Supported CPU Architecture | Version Code Requirements |
  | --- | --- | --- | --- |
  | Released version | A | 32-bit | - |
  | B | 64-bit | - |  |
  | New version | A1 | 32-bit | A1 ≥ A |
  | B1 | 64-bit | B1 ≥ B |  |
- If the filter dimensions of the new version and released version partially overlap, the version code of the new version must be greater than or equal to that of the released version in each overlapping dimension.
  The following uses the supported CPU architecture and GMS/HMS restrictions as an example. If the filter dimensions of A1, A, and B partially overlap, and those of B1, A, and B partially overlap, the version code must meet the following requirements.
  | Version | App Package | Supported CPU Architecture | GMS/HMS Restrictions | Version Code Requirements |
  | --- | --- | --- | --- | --- |
  | Released version | A | 32-bit | GMS | - |
  | B | 64-bit | HMS | - |  |
  | New version | A1 | 32-bit | HMS | A1 ≥ A A1 ≥ B |
  | B1 | 64-bit | GMS | B1 ≥ A B1 ≥ B |  |
- To update a common APK to a multi-APK app that supports one device type, set the version code of each APK of the new version greater than that of the released version.
- To update a multi-APK app that supports one device type to a common APK, set the version code of the new version greater than that of each APK of the multi-APK app.

#### Procedure

1. Sign in to AppGallery Connect and click Apps and atomic services.
2. Click the Android tab, find your multi-APK app from the list, and click the version to be updated.
3. Click Upgrade in the upper right corner. The New version - Draft menu appears in the navigation tree on the left.
  ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251106094648.73767653136572250361684754340121:50001231000000:2800:1FDFBD5477B88A4A2765BA1D561CE736EC2902341A662D3DEED331C04DD1914E.png)
4. If you need to modify your app information, choose App information in the navigation tree on the left. Click Next. The New version - Draft page is displayed.
  ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251106094648.89049551750371045805717181689747:50001231000000:2800:3C1175E8C406CE2AB94A03F5C78523A4178AE4662F7873FD7D74D662576C95CE.png)
5. In the App version area, click Manage packages. In the displayed dialog box, upload or select the app package for the new version.
  - If you do not need to update the app package, select the app package of the current released version from the list and click Select.
  - If you need to update the app package, click Upload to upload a new package.
  ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251106094648.01392306574810613623992482352963:50001231000000:2800:A2A8F15D38583DD5032059D8757EA3623E03F7A4D5DF2EE4633EFA2A1CFDA300.png)
  Ensure that the version code of the new version meets the [version update rules](#section11534131443011). Otherwise, [an error message](#section683614616498) will be displayed when you submit the app for review.
  ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251106094648.79873434377308637018207999895864:50001231000000:2800:B3EC29A3F8132DAA30980E2624B42F88EDDDAF66C4867B32A713786542B83EF2.png)
6. Set the release type.
  - If you want to update the app for all your users, select Full release.
    ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251106094648.33663384247330650018544019733559:50001231000000:2800:394B534A08BFB9019B946AA646A690725CE506C9C48F06C6806BFBE5F9415694.png)
    The range of devices supported by the new version can be smaller than that supported by the current released version. The system will prompt you to confirm it.
    ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251106094648.60474575819901919703010829776740:50001231000000:2800:9D8211DA00B8E69E5D02A467E0C7D419B7790B99127A05394AC3BBA374958D0F.png)
  - For phased release, select Phased release for Release type and set related parameters.
    ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251106094648.89907498040636707346025021865901:50001231000000:2800:C2A073E1CD997B36455020DBBCCC389E5E2EB1C8588FB171EDF112B89478CCF2.png)
    Among those parameters, the device types of the new version must be the same as those of the released version, and the device range of the new version must be greater than or equal to that of the released version.
    The version code of the new version must meet the [version update rules](#section11534131443011).
    ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251106094648.80766799565771750012837568164838:50001231000000:2800:EE1116ECB77087271672672E63EAF341D450954043D85F62B102038531E3B3CB.png)
7. Refer to Releasing a Multi-APK App That Supports One Device Type to fill in other release information and click Submit. After your request is submitted, the app status changes to Reviewing. After your request is approved, your app is updated successfully, and all APKs of the previous version are removed from sale.

#### Rolling Back a Multi-APK App That Supports One Device Type

The procedure for rolling back a multi-APK version is the same as that for [rolling back a common APK version](https://developer.huawei.com/consumer/en/doc/doccenter-distribution/agc-help-rollback-0000001146534647).

#### Removing a Multi-APK App That Supports One Device Type from Sale

The procedure for removing a multi-APK version is the same as that for [removing a common APK version](https://developer.huawei.com/consumer/en/doc/doccenter-distribution/agc-help-removeapp-0000001100316676). After the version is removed, all APKs are removed.

#### Deleting a Multi-APK App That Supports One Device Type from Sale

The procedure for deleting a multi-APK version is the same as that for [deleting an app](https://developer.huawei.com/consumer/en/doc/doccenter-distribution/agc-help-deleteapp-0000001146716617).

#### Error Messages

During the release or update of a multi-APK app, the system may display the following error messages when you upload an app package or submit the app for review. Rectify the fault based on the error description and solution.

| Error Code | Error Message | Error Cause and Solution |
| --- | --- | --- |
| 1001 | "App package check failed. Cause: *{apkFileName1}* and *{apkFileName2}* support the same platform version *{element}*. Please rectify the fault and try again." Screenshot: ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251106094648.06265541543295395326939474683659:50001231000000:2800:1D623A7E03EF2995E22A968625FEE786D81FCA9AFD8A29BBE14BCC186568DA5C.png) | Cause: *{apkFileName1}* and *{apkFileName2}* have the same version code and their filter dimensions overlap. The filter dimensions of two packages with the same version code cannot completely overlap. Solution: In the dialog box, click **Change now** and [modify distribution devices](#EN-US_TOPIC_0000001099854864__li155941748291).Alternatively, if the filter dimensions of different APKs overlap, you can set different version codes for the APKs so that devices within the overlapping range will receive the APK with the highest version code. For details about the filter criteria and version code requirements of the multi-APK app, please refer to [Multi-APK Distribution Rules](#section104397203148). |
| 1002 | "App package check failed. Cause: *{apkFileName1}* supports a higher API level than *{apkFileName2}*, but the version code does not meet the requirements. Please rectify the fault and try again." Screenshot: ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251106094648.77812906071733874695798289052105:50001231000000:2800:B58C4D1426520F33EDBEB0890B273AB1179C8F9E80804A5EC4C16F9A66147EB6.png) | Cause: The version code of the APK that supports a higher API level was earlier than that of the APK supporting a lower API level. For details, please refer to [distribution rules about the API level](#EN-US_TOPIC_0000001099854864__li14302195615286). Solution: Set a higher version code for the APK that supports a higher API level (that is, a larger value for **android:minSdkVersion**). |
| 1003 | "Issues found in the app package. *{element}* of *{apkFileName1}* and that of *{apkFileName2}* overlap. Continue?" Screenshot: ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251106094648.07097153125259346887372322857993:50001231000000:2800:B100BD9A3A093E28B8DD4BB543673AD19BFB54E438DDF821F03951D01530A0B9.png) | Cause: The version codes of *{apkFileName1}* and *{apkFileName2}* are different, but the filter dimensions overlap. The system will prompt you to confirm it. Solution: To further distinguish distribution devices, click **Change now** in the dialog box and [modify distribution devices](#EN-US_TOPIC_0000001099854864__li155941748291).If you want to ignore this message, click **Continue Anyway**. After your release request is approved, devices in the overlapping range will receive an APK with the highest version code. |
| 1004 | "App package check failed. Cause: The supported devices of the current version are different from those of the previous version. Continue?" Screenshot: ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251106094649.96734050606776829431394336217435:50001231000000:2800:583459F7C2783667A06515B4F78DA85CB87836B7C2F8C4EC61AD466962CE18E3.png) | Cause: The APK filter dimensions of the submitted new version are different from those of the released version. Solution: If the information is correct, click **Continue anyway**.If you need to modify the newly submitted APK, click **Cancel**. After the modification is complete, submit the APK for review again. |
| 1005 | "App package check failed. Cause: The minimum version code of the current version must be greater than or equal to the maximum version code of the previous version. Continue?" Screenshot: ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251106094649.25426969666936009150535833770402:50001231000000:2800:D3219E509B7E2997FDFB034821000A1E3D5B1D71640DFEDF594E25E8E5E33023.png) | Cause: The filter dimensions of the new version submitted for an update do not overlap those of the released version. The minimum version code of the new version must be greater than the maximum version code of the previous version. For details, please refer to [Version Update Rules](#section11534131443011). Solution: Change the version code of the new version as required. |
| 1008 | "App package check failed. Cause: The version code of the new version must be later than or equal to that of the previous version. Please rectify the fault and try again." Screenshot: ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251106094649.42788414896157457028168129589629:50001231000000:2800:D0FE6F0255BEA61BC8E0007B4009CD6F181C39B513AE7A6B1CCB1219FF85580B.png) | Cause: If the APK of the new version has the same filter dimensions as that of the released version, the new APK's version code must be greater than or equal to that of the released version. Solution: If the new version does not have an updated package, choose the package of the current version that is available.If the package of the new version is changed, ensure that the version code of the new package is greater than that of the current version. |
| 2001 | "App package check failed. Cause: Two same app packages exist in the submitted version. Please rectify the fault and try again." Screenshot: ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251106094649.52903856603423167941150226357421:50001231000000:2800:D71A364A33B91A813F951247D3E46438E5C0DC720A553ACE1A1944794CB2E2AA.png) | Cause: The SHA-256 values of two APKs in the submitted version are the same. Solution: Ensure that the SHA-256 value of each APK in the same version is unique. |
