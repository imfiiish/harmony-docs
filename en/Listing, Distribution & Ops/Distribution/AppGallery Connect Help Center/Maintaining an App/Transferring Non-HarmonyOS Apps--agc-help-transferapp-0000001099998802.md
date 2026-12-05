---
title: "Transferring Non-HarmonyOS Apps"
source: https://developer.huawei.com/consumer/en/doc/doccenter-distribution/agc-help-transferapp-0000001099998802
fileName: agc-help-transferapp-0000001099998802
lang: en
section: "Listing, Distribution & Ops > Distribution > AppGallery Connect Help Center > Maintaining an App"
updated: "2025-11-11 01:28:06"
---
# Transferring Non-HarmonyOS Apps

#### Definition

App transfer refers to the action of transferring an app on HUAWEI Developers from one developer account to another.

| Service | Definition |
| --- | --- |
| [Common app transfer](#section1434984819425) | Transfer of apps that have not enabled the IAP service |
| [Transfer of apps using In-App Purchases (IAP)](#section5570837181420) | Transfer of apps using the IAP service (joint operations apps, including joint operations games) |
| [Transfer of paid apps](#section7677122110224) | Apps that integrate the AppGallery DRM Service SDK |

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251111092805.91560881347383979532763698344923:50001231000000:2800:812A9569C885F9FF7EB4C9B20AA8BC01A6B734348DB131227D90043AE101EB1C.png)

- Apps in this section include game apps.
- Currently, only apps in APK, AAB, or RPK format are eligible to request an app transfer.
- If your app has enabled Health Service Kit, complete the transferee qualification review first. For details, please refer to Qualifications Requirements for Developers.

#### Common App Transfer

1. Sign in to AppGallery Connect, click Apps and atomic services, click the name of your app, go to App information > Others > Transfer app, and ensure that your app meets the transfer conditions. If you fail to transfer your app, please refer to the FAQs.
  If you have multiple apps with the same name, you can filter them by device type.
  ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251111092805.46861835123882034048561842644766:50001231000000:2800:8E69C8DD9E3E32649F23445C55988509EAD9EA2287BB4D9222CAD06433DC74E9.png)
  ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251111092805.09668370047567741561654127126476:50001231000000:2800:89EFE0D0318493170D53E1D5CEE62A862DDEAE59A3039EC5266077285A6758D0.png)

1. Submit the sealed application form and related qualification materials through a ticket.
  - Overview: Describe why you want to submit the ticket - transfer a specific app.
  - Product: Select an app to be transferred.
  - Description: Enter the transfer reason. If the app to be transferred supports in-app purchases, clarify this in the ticket. If the app is to be distributed in the Chinese mainland, provide copyright certificates and publication approval numbers of the transferee. Provide qualification materials in compliance with copyright requirements based on your app type. For details, please refer to Business License and Certificate Review Requirements for Apps.
  - Upload attachments: Download App Transfer Application Form.zip and App Transfer Checklist (Outside the Chinese Mainland).zip. Provide your app transfer details, including the transferor account, transferee account, app name, and app ID. Fill in the form and stamp it with the official seal.
  ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251111092805.03487278497588520125403619391468:50001231000000:2800:89E5A2ACD65DC4E572F3B7635B16A69A5F9CE24BCDE990567DDE5523EB3782F1.png)
  ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251111092805.20432523363098797140172063979930:50001231000000:2800:828CE1ACCC617B171A4657C18B1F92F31FA55DDD60EDEE534DD153C45B76DA37.png)
  ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251111092805.57054043407518761737966910513545:50001231000000:2800:F7CC9FF3FDB4FA9289FF04676E8EC1EE0DF3E9A9C8103A1B735FAA5D6FF8A576.png)
2. After the request is submitted, Huawei will process your request and notify you of the result within 1 to 2 working days. You can sign in to HUAWEI Developers, hover the mouse pointer over the profile image in the upper right corner, click Customer Service, and select the corresponding ticket ID to view the progress.
  ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251111092805.16849228990998880946459821821449:50001231000000:2800:42D8809F6FB32865FB797E12AB82B44C85AE48CEA98B74580359D5B91445A236.png)
3. After the transfer request is approved, Huawei will send an email to notify the transferee of receiving the app. The transferee needs to sign in to HUAWEI Developers, click Console in the upper right corner, and click Accept in the App transfers dialog box that is displayed.
  ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251111092806.83604433005016850843348351710643:50001231000000:2800:C9F3C88727D4C700931B906B6BFB5D10469EC7097B289AA841677258F30A99DD.png)
  ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251111092806.96961731650762742711581471201387:50001231000000:2800:AAA9BCB84A68D2F40E6C57FDF2D8C18591BC0375413924CC1447CD521BEB3918.png)
4. After the app is transferred, it is recommended that the app be submitted for review within 72 hours. The new developer's name can be displayed only after the request is approved.
  ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251111092806.88967494363690348348437222243384:50001231000000:2800:E10079854C19B7C0E65EE166F8A98E4959B8D2190F1A24BF5F80ED2DD712A5A8.png)
5. (Optional) If you have configured the agconnect-services file when integrating the AppGallery Connect SDK, obtain the latest file and apply it to your app.
  1. Sign in to AppGallery Connect and click Development and services.
  2. Find and click your project, and go to Project settings > General information > App information. Download the agconnect-services.json or agconnect-services.plist file.

#### **Transfer of Apps Using IAP**

1. Ensure that you have enabled the payment rights for the transferee account and signed the payment agreement.
2. Sign in to AppGallery Connect, click Apps and atomic services, click the name of your app, go to App information > Others > Transfer app, and ensure that your app meets the transfer conditions. If you fail to transfer your app, please refer to the FAQs.
3. Download App Transfer Application Form.zip and App Transfer Checklist (Outside the Chinese Mainland).zip. Provide your app transfer details, including the transferor account, transferee account, app name, and app ID. Fill in the form and stamp it with the official seal.
4. Provide qualification materials in compliance with copyright requirements based on your app type. For details, please refer to Business License and Certificate Review Requirements for Apps.
5. Submit the sealed application form and related qualification materials through a ticket. If approved, your app will be transferred.
6. If you have integrated HMS Core SDK 2.0, reconfigure the callback address by referring to Enabling IAP Service. HUAWEI IAP is enabled for the app again. If you have integrated HMS Core SDK 3.0 or later, skip this step.
7. Update payment parameters:
  If the connection parameters are set on your server during app integration, update the payment parameters on your server. After the callback address is changed correctly, app revenues generated are recorded under the transferee account.
  If the connection parameters of the app are not set on your server, you need to set the payment parameters in the [paid app settings](https://developer.huawei.com/consumer/en/doc/AppGallery-connect-Guides/appgallerykit-paidapps-agcprepare-0000001074231614) again and upload the APK under the transferee account for release review. It is recommended that you set an update reminder in the old APK to inform users that they have to update the APK to continue using your services. Once the APK is updated, the newly-generated app revenue will be transferred to the transferee account. Before the update, the revenue is still sent to the transferor account. By now, app transfer is completed.

#### **Transfer of Paid Apps**

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251111092806.91791609654606047716949648131920:50001231000000:2800:9F6D63460BB2BF9C29D9DB462F66FCF3DB711F536C35CAF03B8F73F0F77B7120.png)

If your app uses both WisePlay DRM and IAP, continue to perform the following steps.

1. Register as a developer and perform identity verification. If identity verification has been performed for the transferee account, skip this step.

2. Create an app under the transferee account and enable the HUAWEI IAP and AppGallery services for the app. You do not need to upload an APK in this case. For details, please refer to [Creating an App](https://developer.huawei.com/consumer/en/doc/doccenter-distribution/agc-help-createapp-0000001146718717).

3. Check [paid app information](https://developer.huawei.com/consumer/en/doc/AppGallery-connect-Guides/appgallerykit-paidapps-agcprepare-0000001074231614#section1413624211268) in AppGallery Connect and obtain the copyright protection ID and copyright protection public key for your app.

4. Adjust your app code and modify the following variables for your app. For details, please refer to [Development Guide](https://developer.huawei.com/consumer/en/doc/AppGallery-connect-Guides/appgallerykit-paidapps-devguide-0000001073913394#section1493618415250).

```
// Copyright protection ID.
private static final String DRM_ID = "Enter the copyright protection ID of the new account."
// DRM key.
private static final String DRM_PUBLIC_KEY = "Enter the copyright protection public key of the new account."
```

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251111092806.38380230298392314259112082851469:50001231000000:2800:CF369589C6778A603128610748CAAD30502085D9366AEF9A11CAB2E94CF9BDE7.png)

Package the modified APK. You will need to upload it for review after app transfer.

5. Sign in to AppGallery Connect, click **Apps and atomic services**, click the name of your app, go to **App information** > **Others** > **Transfer app**, and ensure that your app meets the transfer conditions. If you fail to transfer your app, please refer to the FAQs.

6. Download [App Transfer Application Form.zip](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251111092806.22934702272731819531697694507188:50001231000000:2800:787B4E75BC54279B9359961930AA77B5FF6ABDB3DC67C52F064E8442E0B84FBB.zip?needInitFileName=true) and [App Transfer Checklist (Outside the Chinese Mainland).zip](https://communityfile-drcn.op.hicloud.com/FileServer/getFile/cmtyManage/011/111/111/0000000000011111111.20200305135753.39143170619465017411683835977506:50511105031441:2800:96637923EF0F3B423AD5D3E15AC5FA1FF4C48442EE05B08955F4758B8AC63519.zip?needInitFileName=true). Provide your app transfer details, including the transferor account, transferee account, app name, and app ID. Fill in the form and stamp it with the official seal.

7. Provide qualification materials in compliance with copyright requirements based on your app type. For details, please refer to [Business License and Certificate Review Requirements for Apps](https://developer.huawei.com/consumer/en/doc/app/80301).

8. Submit the sealed application form and related qualification materials through a [ticket](https://developer.huawei.com/consumer/en/support/feedback/). If approved, your app will be transferred.

9. Upload the modified APK using the transferee account for release review. If the copyright protection ID and copyright protection public key are set on your server, you only need to change them on your server and do not need to upload a new APK.

Note: After the transfer is complete, verify that the old APK can still run properly.

#### FAQs

[Question 1] Will the data change after an app is transferred?

- Foreground data: Downloads and user reviews on AppGallery will not be cleared.
- Background data: Data of this app will be cleared from HUAWEI Developers and will not be migrated to the new account. Continuing the transfer means that you are aware of the risk and accept it.

| **Service Module** | **Level-1 Menu** | **Level-2 Menu** | **Retain****Historical Data** |
| --- | --- | --- | --- |
| Analytics | Overview |  | No |
| Distribution analysis | Downloads & installs | Yes |  |
| Pre-order | Yes |  |  |
| User acquisition and retention | Yes |  |  |
| In-App Purchases | No |  |  |
| Paid app details | No |  |  |
| Operations analysis | Coupon activity | No |  |
| User recall activity | No |  |  |
| Finance report | No |  |  |
| Notification statistics | No |  |  |
| Quality analysis | Installation failure | Yes |  |
| Crash | Yes |  |  |
| ANR | Yes |  |  |
| Operations | User operations | Comments | Yes |

[Question 2] If I cannot provide an official seal or a signature due to company deregistration or employee resignation, how do I request app transfer?

If you cannot provide an official seal because the company is deregistered or you cannot provide the signature of the individual developer who has resigned, provide related proof documents for request.

[Question 3] In what situations is app transfer not allowed?

- The app includes AppAdvisor or pre-installed services. These services need to be deleted.

- The app has unfinished promotion tasks such as paid promotion, premium game download, AppAdvisor promotion, gift package cooperation, preinstallation cooperation, and technical cooperation tasks. App transfer is not available until these tasks are finished.

- The app has enabled the authentication, music, reading, browser, video, or life service.

- The app is under review, including release review, upgrade review, suspension review, and rollback review.

- An app can be transferred only when it is in one of the following states: draft, releasing, released, to modify, rejected, canceled, removed by developer, and removed.

[Question 4] Are there any tips for settlement?

- Historical data is not transferred with apps. Settlement regarding historical data needs to be completed under the transferor account.

- Revenues generated by new purchases can be settled under the transferee account only after the transfer is complete.

- After the transfer is complete, ensure the integrity and correctness of the copyright information under the transferee account. If any information is missing, submit related materials in time.

- Ensure that the developer service information under product details is the same as that of the new entity. If not, for example, the information is still that of the original entity, change the information and submit again.

[Question 5] What kind of apps can be transferred?

| Site | Mobile Phone APK | Watch APK | Vision APK | Head Unit APK | Mobile Phone RPK | Vision RPK | Head Unit RPK |
| --- | --- | --- | --- | --- | --- | --- | --- |
| China | √ | √ | √ | √ | √ | √ | √ |
| Europe | √ | √ | √ | x | x | x | x |
| Russia | √ | √ | √ | x | x | x | x |

[Question 6] What are the restrictions for app transfer?

- Only the account holder can see the Transfer app button and perform the transfer operation. Cross-site transfer is supported.
- If your project has only one app, the historical data of the app is retained by default during the app transfer.
- If your project has multiple apps, the historical data of the transferred app is not retained by default, but the historical data of other apps remains unchanged.
