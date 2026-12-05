---
title: "Removing an App or Atomic Service"
source: https://developer.huawei.com/consumer/en/doc/doccenter-submission/agc-help-maintain-remove-0000002274058145
fileName: agc-help-maintain-remove-0000002274058145
lang: en
section: "Listing, Distribution & Ops > Release > AppGallery Connect (HarmonyOS 5 or Later) > Maintaining an App"
updated: "2026-01-07 01:48:52"
---
# Removing an App or Atomic Service

If you no longer want to make an app available to users, or if issues occur in your released app version, you can apply to remove the app from AppGallery. After an app is removed from sale, users will not be able to find the app on AppGallery and the app version in AppGallery Connect changes to the **Draft** state. If you want to release the app again, edit the app version in **Draft** state and release the edited version.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260107094851.89223485278845824973807730398388:50001231000000:2800:5384CEA3CC2B8A75D542B9CA8B2D29AC01FA3203461A851698243A62891D6746.png)

Removing an app or atomic service will not free up the package name used by it. A package name can be freed up only after [you delete the app or atomic service](https://developer.huawei.com/consumer/en/doc/doccenter-submission/agc-help-maintain-delete-0000002271413701).

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260107094851.73475315389674899752073830032875:50001231000000:2800:E4ACD22336A2F1ACCFC0E66B767D794529F919DA1884E6211C3A8A10B7A97CC2.png)

#### Before You Start

Release an app version to AppGallery. Only released apps can be removed from sale.

#### Submitting an App Removal Request

1. Sign in to AppGallery Connect and click Apps and atomic services.
2. Find your app from the list and click the version to be removed from sale.
3. Click Remove from sale in the upper right corner.
  ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260107094851.00781446419047069999429271874268:50001231000000:2800:9907EC71851DD696767331127545239AB9AFD5F7B7D1422B12BCD24B09533103.png)
4. In the displayed dialog box, enter the removal reason and optional remarks, and click OK.
  ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260107094852.51362266291102100724946540624416:50001231000000:2800:DABC433627F522D8D191934BDBFC855F816BB5406367944B3A68D05782490A8C.png)
5. For a game app, after you click Remove, enter the removal reason and set whether to terminate services in the displayed dialog box.
  - If you select No for Stop services, you need to enter contact information of your customer service and provide a reason for not stopping game services. Click OK to submit the request.
    ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260107094852.57758601915234954792784341437130:50001231000000:2800:A24F9350BF18C72C821E89C2FBA72564E101ABD9ED80227DBBD68366C565FBE1.png)
  - If you select Yes, complete the information below, including the time for both termination and notification. Click OK to submit the request.
    ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260107094852.72147856711101190990662635872707:50001231000000:2800:1EFFD79049F7514EF642F84ADCC3FD7D377641B244FB4E1D0C9D1AA8793F6799.png)
    To ensure player experience when the game services stop, you need to:
    1. Publish a service termination notice and request to remove an app at least 60 days before game service termination.
    2. Disable the top-up function at least 30 days before game service termination to reserve enough time for players to spend their balance.
    3. Set the registration termination time earlier than the server termination time.
    4. Configure the player compensation policy. The following compensations are supported:
    - Item transfer: If you have another game released on AppGallery, you can transfer your players' items to that game. Provide the game name and transfer policy here.
    - In-game compensation: Provide the names and quantity of gifts or items.
    - Refund: Provide a specific refund method and policy.
    ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260107094852.36845177113827004341454840645141:50001231000000:2800:16495936ADEFCBF4196F72313FDFACDFE3ED895C38B986769A1AED905F8C394F.png)
6. After a removal request is successfully submitted, the app or atomic service status will change to Removing. Huawei will handle your request in 1 to 2 working days after receiving your request.
  ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260107094852.35565699053774439022533389281353:50001231000000:2800:17F470F2124E621B9333EB93C6B3CFE7B8A11699A604222A003716DAC9F095C5.png)
  After the request is approved, the app status changes to **Removed by developer**.
  ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260107094852.41976386552435980811487574885293:50001231000000:2800:FDEBCB60C1E47DF8B2C71BF1CF62C16A278F754A5832D51BDDE1B07371A98F68.png)

When your request is under review, you can cancel the request or send a review reminder to us.

#### Sending a Review Reminder

1. On the Version information page, click Send review reminder in the upper right corner.
  ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260107094852.28714594512036593380586705386169:50001231000000:2800:E05E201410B336E226CC50D15C3EE5A2F1C957718EA9E7E9C3FE19FC99D52BBF.png)

1. In the displayed dialog box, click OK.

#### Canceling App Removal

1. On the Version information page, click Cancel removal in the upper right corner.
  ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260107094852.20724263544164092251910433090002:50001231000000:2800:11FEBF32C40F9FFBC1E5B621FC871D037F9C216721874D042EADDBEA5788D818.png)
2. In the displayed dialog box, click OK.

#### Releasing a Removed App Again

If you want to release a removed app again, modify its app and version information, and click **Submit** on the **Version information** page. After the request is approved, the app will be released again.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260107094852.14669678588671111338221636646470:50001231000000:2800:44F46CC3DB56728FE40DBE37EC41C88B06607EFD34257890FE21FFFC18262634.png)

#### Canceling App Release

If your app has been approved for release, but the scheduled release time has not arrived yet, the app is in **Releasing** state. You can also cancel an app release, which does not require manual review.

1. On the Version information page, click Cancel release in the upper right corner.
  ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260107094852.58216697249248054654866295365817:50001231000000:2800:7E8506658FC1CA92404F7FCBCD8637A5C8AF64530ECEDDC31A50E5DA2F520422.png)
2. In the displayed dialog box, click OK.
  ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260107094852.47003197704845465513841200544133:50001231000000:2800:A640E1667041BFDDD99847B31ED65E22C2D4445925437A7C462B5C4D49D7B7B3.png)
  Releasing an app again requires another app release request for review.
  ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260107094852.93477497477160866677277474560685:50001231000000:2800:161B1F5B70FF03F652CA5A71C63A9ED8696606362996C44AE380431593605D3A.png)
3. After you canceled the release, the app status changes to Release canceled.
  ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260107094852.04993817927677537723307067443752:50001231000000:2800:ABAA99F6CC4309922345D3F6E5DAA667C405439174DFEF25E16FCDF43823B9CE.png)

#### Releasing an App Again

For an app version whose status is **Release canceled**, you can modify its information and click **Submit** to release it again. After the request is approved, the app will be released again.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260107094852.25110845721893136898597938409044:50001231000000:2800:256F44458DE6BB6553A671A2E6B326E444442C5CFE1A4164A8E40CD2E2B349B2.png)
