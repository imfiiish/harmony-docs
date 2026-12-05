---
title: "Integration Check"
source: https://developer.huawei.com/consumer/en/doc/doccenter-distribution/agc-help-self-check-0000001100158786
fileName: agc-help-self-check-0000001100158786
lang: en
section: "Listing, Distribution & Ops > Distribution > AppGallery Connect Help Center > Testing an App"
updated: "2024-10-28 01:59:18"
---
# Integration Check

Before app release, your app needs to be submitted for review. If your app is rejected, you need to modify it based on the review comments and then submit it for review again. Your app can be released only after it is approved. To avoid affecting your app release schedule, you can use Integration Check to perform a check on your app package by yourself before officially submitting the app for review.

To use Integration Check, fill in the app information and upload the app package. Then, Integration Check will scan your package and provide you with a report. You can locate and resolve problems based on the report, making it easier for your app to be approved.

![](https://communityfile-drcn.op.dbankcloud.cn/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20241025105204.56729021261701565289630845206342:50001231000000:2800:9DF365C9FD407359DE972D54DCA4C282367B083B232E14825820AF65B9F765F0.png?needInitFileName=true?needInitFileName=true)

In addition to Integration Check, Huawei also provides you with the Cloud Testing service. Using the service, you can test the compatibility, stability, performance, and power consumption of your app on mainstream Huawei devices. After a test, you can obtain professional and detailed test reports in a timely manner to help you locate and resolve problems in your app, if any. This not only increases the approval rate for your app, but also provides an excellent experience for your users. For details, please refer to [Cloud Testing](https://developer.huawei.com/consumer/en/doc/AppGallery-connect-Guides/agc-cloudtest-introduction-0000001083002880).

#### Before You Start

[Create a project](https://developer.huawei.com/consumer/en/doc/doccenter-distribution/agc-help-createproject-0000001100334664) and [create an app](https://developer.huawei.com/consumer/en/doc/doccenter-distribution/agc-help-createapp-0000001146718717).

#### Creating a Check

1. Sign in to AppGallery Connect and click My projects.

1. Click your project card and select the app for check from the app drop-down list on the top. The Project settings page is displayed.
  ![](https://communityfile-drcn.op.dbankcloud.cn/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20241025105204.67107459154800204629616692625312:50001231000000:2800:211F4B981CE6AA503E325AF0FDC915ACDC6E8509EFE348BA7B0883795FFDC071.png?needInitFileName=true?needInitFileName=true)
2. Go to Quality > Integration Check, and click New check.
  ![](https://communityfile-drcn.op.dbankcloud.cn/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20241025105204.06600349304937571668118326975020:50001231000000:2800:3996B50D1E82BD3359976FA7423FA09F7F7C9F8F4069BA97D0240F22D7FB9F18.png?needInitFileName=true?needInitFileName=true)

1. Confirm the information you entered, and click Submit.
  - If Category, Payment type, and Country/Region are not automatically applied, complete them.
  - Click Browse to upload the app package to be checked.
  ![](https://communityfile-drcn.op.dbankcloud.cn/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20241025105204.74558005679175483698431254017065:50001231000000:2800:EFBF4323236C2D4A01ADF983CEF872410F37237C417723F6E5D27F18367D0699.png?needInitFileName=true?needInitFileName=true)
2. View the check result on the Check history page after the check task is complete.
  ![](https://communityfile-drcn.op.dbankcloud.cn/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20241025105205.09934783203134651240203233445677:50001231000000:2800:DD90F936ED8E46B095C48FE2531A88A355050C48F5DD304264A54CE29CE6708E.png?needInitFileName=true?needInitFileName=true)

#### Viewing a Report

1. On the Check history page, click View report in the Operation column.
  ![](https://communityfile-drcn.op.dbankcloud.cn/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20241025105205.46694149507024258310005248327918:50001231000000:2800:D26528719C042F5836D13FF1352B8D56DE810D1D7258E46D97F545B5A756D1F4.png?needInitFileName=true?needInitFileName=true)
2. On the Report page, view the details of the check report.
  ![](https://communityfile-drcn.op.dbankcloud.cn/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20241025105205.57459162457137819848592835131897:50001231000000:2800:6E1D3FE71DA54320000D28526ACADF8733F32480DE96F383C185DE7FDD7EAF39.png?needInitFileName=true?needInitFileName=true)
  For a HarmonyOS app or atomic service, the integration check not only scans the software package for issues that affect the review, but also detects whether your app or atomic service is integrated with key SDKs such as the Crash SDK and Analytics SDK. Not integrating these key SDKs does not affect app release, but you may not be able to view quality data. Therefore, you are advised to integrate the SDKs.
  ![](https://communityfile-drcn.op.dbankcloud.cn/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20241025105205.99170604455962948465747319923315:50001231000000:2800:67E1608E43A232A4A7704C56B6294E284EEC10E0D41DFD62B15F08EFB8E7CA08.png?needInitFileName=true?needInitFileName=true)
  To view more details, click **More** in the upper right corner.
  ![](https://communityfile-drcn.op.dbankcloud.cn/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20241025105205.09943162546131632926742653101101:50001231000000:2800:87EBE4533941F7D0471E0A27030F06282EC54F5C5DB7E828F08C9A4F628B929E.png?needInitFileName=true?needInitFileName=true)

#### Deleting a Check Record

On the **Check history** page, click **Delete** in the **Operation** column of a record. In the displayed dialog box, click **OK**.

![](https://communityfile-drcn.op.dbankcloud.cn/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20241025105205.05177408019131517771164265934202:50001231000000:2800:9AF1556B648D866DEF4E6C73538077F5636DFA21ADB840FF732D14A0452FA651.png?needInitFileName=true?needInitFileName=true)
