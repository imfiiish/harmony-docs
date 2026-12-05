---
title: "Releasing an App Update"
source: https://developer.huawei.com/consumer/en/doc/doccenter-distribution/agc-help-update-version-0000001146436549
fileName: agc-help-update-version-0000001146436549
lang: en
section: "Listing, Distribution & Ops > Distribution > AppGallery Connect Help Center > Updating an App"
updated: "2025-11-06 01:46:23"
---
# Releasing an App Update

If you need to change its release countries and regions, change the app package, or release an open testing version for a released app, you need to submit the new version to Huawei for review in AppGallery Connect. After the app version is approved, the latest app version will be displayed on AppGallery.

#### Flowchart

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251106094622.93204248346902223490797496036842:50001231000000:2800:E363E0D90DBE06E18E05F5382CD2A9FC74575A250CB7B4017C2A70C6E7BB01E3.png)

#### Before You Start

Prepare the update materials or information, for example, the new app package or visual assets.

#### Creating a New Version

You need to create a new app version before submitting it for review in AppGallery Connect.

1. Sign in to AppGallery Connect and click Apps and atomic services.
2. Find your app from the list and click the version to be updated.
3. Click Update in the upper right corner. The New version - Draft menu appears in the navigation tree on the left.
  ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251106094622.39261093891796047532684539671892:50001231000000:2800:67A6367F5D31503DF5AD23877E2E045480A2C6885F26019F44FEAB32AA5BA6D9.png)
  If the last version has not been released, the **Update** button may not exist, and the **Version/Update** menu on the left is unavailable.
  ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251106094622.85875558889948703817604027589562:50001231000000:2800:C7EFE2CCF19B17E8FEE95615951F9DDD62128370F0EBD4DEB38E55D2D40885CA.png)

#### Updating App Information

If you need to [modify your app information](https://developer.huawei.com/consumer/en/doc/doccenter-distribution/agc-help-harmonyos-releaseapp-non-next-0000002179322402#section242410559206), choose **App information** in the navigation tree on the left. Click **Next**. The **New version - Draft** page is displayed.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251106094622.73031844525329708128118355762237:50001231000000:2800:E2440E3C1C7572F000759D6DE046317C6BA4A2D34285EAD126B8FEF1B1EA11CC.png)

#### Uploading the New App Package

On the **New version - Draft** page, click **Select version** under **App version** (for Android apps, click **Manage packages**). In the displayed dialog box, click **Upload** to upload a local app package.

| Package Type | Update Requirements |
| --- | --- |
| APK | Ensure that the version code of the uploaded app package is not earlier than that of the released version.For mobile APK apps, the signature of the new app package must be the same as that of the released app package.If the signature of the updated APK package is inconsistent with that of the released version, please refer to [the solution](#section15339193186) below. |
| RPK/APP | Ensure that the version code of the uploaded app package is not earlier than that of the released version. |
| AAB | You cannot update your app package with a version code the same as that of the existing package.If you do not need to change the app package, select the app package of the current released version.If you need to change the app package, ensure that the version code of the uploaded app package is later than that of the released version. Otherwise, the package upload will fail. |

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251106094623.02324178709595837218965374151960:50001231000000:2800:4C4A12360F74A57051144C476B2DC47D8ED9BD15872282CA801EA8FE93F2AAA0.png)

#### Selecting a Release Type

If the current version is released globally, choose to release the new version globally or by phase.

- For global release, select Full release for Release type.
- To roll out updates through phased release, select Phased release for Release type and set related parameters.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251106094623.54388685327186605190511709902248:50001231000000:2800:7BA1F9221ED9BCE53B0C253587AB5351517234F3AF4D68B9F66D2C57CCA6DABF.png)

#### Choosing Whether to Forcibly Update Your App

For APKs released for mobile phones, you can also enable the forcible update function. If this function is enabled, users can access the app only after they update to the latest version.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251106094623.73559786072868884368033183721686:50001231000000:2800:3CCEE67DA7AF4AE1790179DF083BF24437EC24648F07A3E0B1EF10D8F6658C79.png)

- To use this function, integrate the update SDK into your app first. Update SDK documents: for apps | for games
- A version released by phase cannot be forcibly updated.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251106094623.25406171396060025148644270157603:50001231000000:2800:4E5CB6EFCC14AF23F48A8628C20FAE544497F13841839654B2569B90EA1415CF.png)

#### Updating Other Version Information

You can also [update other version information](https://developer.huawei.com/consumer/en/doc/doccenter-distribution/agc-help-release-overview-0000001272395372) of your app.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251106094623.97313527743314270437676680668739:50001231000000:2800:798FF107392CA171AD4DE8D61797B8E317D6B1CA1A64F8B96F790F0436A1E923.png)

You cannot change the payment type of a released app directly. To change the payment type of a released app, remove and delete the app, and then release the app with the desired payment type.

#### Submitting for Review

Confirm that all your release information is correct and click **Submit**.

- If the following message is displayed, confirm the version number, and click OK.
  ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251106094623.41975327474451163175779915507202:50001231000000:2800:F792AD0BF745913AE171891622502262A1E77790AF828BC2483C2F3B31771781.png)
- If the following message is displayed, the version code of the uploaded app package is the same as that of the released version.
  ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251106094623.91064005251908137249470061196998:50001231000000:2800:154574B265303286728868AD61CFACA8AFC527469DF43DF13B46179235527C8C.png)
  - If you do not want to change the version code, click OK. Note that if you do so, users who have already installed this version will not be able to update to the new one. In addition, the version update time displayed on AppGallery is still the release date of the currently available version.
  - If you want to change the version code, click Cancel, and upload the correct app package.

After your request is submitted, the app status changes to **Reviewing**. The app will be successfully updated if the request is approved.

#### Solution to Package Signature Inconsistency

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251106094623.32300050262281822863719451137846:50001231000000:2800:B0E019F351951728287CA34643C1FA2EE440D1F8DE30C7BA0A5D9CF4C31101E9.png)

Before globally releasing an app that is already released by phase, the system verifies the signature of the released app version.

#### Android Apps

For mobile APK apps, when you select a package and click **Select** in the **Manage packages** dialog box, the system immediately verifies the signature consistency. If the signature of the updated package is inconsistent with that of the released version, you can take corresponding measures based on the following situations:

- For game apps: Click OK in the displayed dialog box to return to the Manage packages dialog box. Then you need to upload an app version with the same signature as that of the released version.
  If you cannot obtain the signature of the released version, select a channel for feedback based on the app distribution location.
  - If the game app is distributed in the Chinese mainland, go to the interaction center to provide feedback.
    ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251106094623.00008224072481794691285246134004:50001231000000:2800:EEEFEE168090A1E4C61A85B8E0A4DD84A24CB3BD111C3D5C019A48E490C34BA8.png)
  - If the game app is distributed to locations outside the Chinese mainland, send an email to gamesupport@huawei.com.
    ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251106094623.11463386246536960787887383970430:50001231000000:2800:BD3DAF4F05BAEE58628FF34541EC3D0425A1439112DB473EF5B03EA7DD0109FA.png)
- For other apps: You need to select an option as required.
  - If you have used an incorrect signature during packaging, or uploaded an incorrect app version, select the first option and click OK to delete the package and display the Manage packages dialog box. Then you need to upload an app version with the same signature as that of the released version.
    ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251106094623.83002966420842346634551086285112:50001231000000:2800:424A23D4A5A563970A5D54F24E1BB1B9428B7E092EA67C03F06E00C23DCAA755.png)
  - If you need to change the app signature, select the second option. In this case, enter the cause of signature inconsistency, read the disclaimer, and select the check box under Disclaimer. All items in the dialog box are mandatory. Then click Submit.
    ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251106094623.67643806150426940137644085865121:50001231000000:2800:092D79BB6AFC2211C8DBBD9D0EED58CEF62BBF5B04F4534C6D6AB48D24BE0A3A.png)
