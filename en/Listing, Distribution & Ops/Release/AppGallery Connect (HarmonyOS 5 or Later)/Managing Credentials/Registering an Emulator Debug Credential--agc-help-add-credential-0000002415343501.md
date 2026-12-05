---
title: "Registering an Emulator Debug Credential"
source: https://developer.huawei.com/consumer/en/doc/doccenter-submission/agc-help-add-credential-0000002415343501
fileName: agc-help-add-credential-0000002415343501
lang: en
section: "Listing, Distribution & Ops > Release > AppGallery Connect (HarmonyOS 5 or Later) > Managing Credentials"
updated: "2026-01-19 07:44:23"
---
# Registering an Emulator Debug Credential

When your app or atomic service is started in the Emulator, a debug credential is generated and output to the log. Register the generated debug credential in AppGallery Connect, and then you can debug your app or service in the Emulator.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260119154422.80895478311515311346128654796806:50001231000000:2800:3465DF8EB607D02A628317717334E0D1602884B9848952BE946C9E6BD2C3C8C8.png)

- A maximum of 100 debug credentials can be registered under a team account.
- One app or atomic service can register multiple debug credentials, but a debug credential can be bound to only one app or atomic service.

#### Before You Start

- Create an app ID for your app or atomic service in AppGallery Connect. For details, please refer to Creating an App ID for a HarmonyOS App or Creating an App ID for an Atomic Service.
- Obtain the debug credential printed in the log when your app or atomic service is started in the Emulator. For example, you can obtain the debug credential of Cloud Foundation Kit by referring to Debugging on the Emulator.

#### Procedure

1. Sign in to AppGallery Connect and choose Certificates, app IDs, and profiles.
2. In the navigation bar on the left, choose Emulator debug credentials. On the page displayed, click Register credential in the upper right corner.
  ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260119154422.16673137034694105323629601750892:50001231000000:2800:AD6ACC1FF4AF981510CCFBDD33A5DF6C315D54BAF110EA311BD4B348A54FB374.png)
3. On the Register credential page, enter the credential information and click Register.
  ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260119154422.57287760265180971933718390090895:50001231000000:2800:036889BBE024402BB85BA32D447D72071C07AF9B8AC31B283A882355622F35D7.png)
  | Parameter | Description |
  | --- | --- |
  | App name | Select the name of the app or atomic service for which you want to register debug credentials. CAUTION: Ensure that the app or atomic service you select here is the one that generates the debug credential in the Emulator. If the selected app or atomic service is incorrect, the registered debug credentials will be unavailable. In this case, delete the debug credential and bind the correct app or atomic service. |
  | Package | The value is automatically displayed after an app name is selected. |
  | Debug credential | Enter the obtained debug credential. |
  | Remarks | Enter remarks, for example, the custom credential name. The value contains no more than 100 characters. |
4. After the debug credential is registered, its information will be displayed on the Emulator debug credentials page.
  - Click Edit to modify the remarks.
  - Click Delete to delete the credential.
    ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260119154423.17951329948635708944326734183392:50001231000000:2800:469A1C6F465B2C5DBDD99D57FCE138DA7E765449D0EB67CFC5BEAEED18DBF94F.png)
    After a credential is deleted, it cannot be used to debug your app or atomic service in the Emulator. Exercise caution when performing this operation.
  ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260119154423.28133943681960648869183386335707:50001231000000:2800:2ECAC8DF9BD74F61BFA7C8863B44F57E0487219AEF9A3B03BB42205F230771A1.png)
