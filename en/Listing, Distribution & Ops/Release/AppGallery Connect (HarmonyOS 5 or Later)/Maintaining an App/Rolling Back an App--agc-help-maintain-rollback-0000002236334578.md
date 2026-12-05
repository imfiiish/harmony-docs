---
title: "Rolling Back an App"
source: https://developer.huawei.com/consumer/en/doc/doccenter-submission/agc-help-maintain-rollback-0000002236334578
fileName: agc-help-maintain-rollback-0000002236334578
lang: en
section: "Listing, Distribution & Ops > Release > AppGallery Connect (HarmonyOS 5 or Later) > Maintaining an App"
updated: "2025-11-10 03:22:10"
---
# Rolling Back an App

You can roll back a released app version to the previous released version based on the version release sequence. The initial app version cannot be rolled back.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251110112209.55702713358351927693090651543795:50001231000000:2800:2E0FAD1FF656714099AF8F43A8C76D5DD057B777AAB43022AD8836E01FBB6E35.png)

Currently, versions released by phase cannot be rolled back.

#### Before You Start

A rollback requires at least one previously released version. For instance, if an app progresses from version 1 to 2, it can be rolled back to version 1. However, version 1 cannot be rolled back, as there is no earlier version available.

#### Submitting a Request

1. Sign in to AppGallery Connect and click Apps and atomic services.
2. Find your app from the list and click the version to be rolled back.
3. Click Roll back in the upper right corner. In the displayed dialog box, enter the rollback reason and click OK.
  ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251110112209.33618901958990735469083343490009:50001231000000:2800:63B411CF721C4808113F9348EB713EAC134B80299BE1C38F24C6C3D3B16C932E.png)
  After the preceding operations, **Released (applying for rollback)** will be displayed on the **Version information** page. Huawei will review your rollback request to ensure that the rollback complies with the AppGallery release guidelines. Please wait for the review result.
  ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251110112209.43830612001083790293495256845653:50001231000000:2800:251204ADD9FCD4278EE7CCB3DB58206033E5B95AEE28334CE87768B936AB7C60.png)
  After your app is rolled back, for example, from version 2 to version 1, if you want to update version 1 again, ensure that the submitted app signature is the same as that of version 2. Otherwise, an error will be reported when you select the app package. For details, please refer to [What can I do if the app package signatures are inconsistent?](https://developer.huawei.com/consumer/en/doc/doccenter-submission/agc-help-maintain-upgrade-0000002236494386#section17520173352618).
  ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251110112209.41998700376729323119292446261011:50001231000000:2800:940883346DB8571971A4CCD71C6A58A56C54DAC094A949F174AE8F25D01F002A.png)
