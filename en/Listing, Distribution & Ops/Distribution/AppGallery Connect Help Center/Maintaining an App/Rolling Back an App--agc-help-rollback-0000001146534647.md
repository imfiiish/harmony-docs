---
title: "Rolling Back an App"
source: https://developer.huawei.com/consumer/en/doc/doccenter-distribution/agc-help-rollback-0000001146534647
fileName: agc-help-rollback-0000001146534647
lang: en
section: "Listing, Distribution & Ops > Distribution > AppGallery Connect Help Center > Maintaining an App"
updated: "2025-11-10 03:30:08"
---
# Rolling Back an App

You can roll back a released app version to the previous released version based on the version release sequence. The initial app version cannot be rolled back.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251110113007.76495647016615414998943822637627:50001231000000:2800:A40501A947AA558FB95D91D45E167EA02BA2D50DC048183AD970BFACF21D64FD.png)

Currently, gray versions and versions released by phase cannot be rolled back.

#### Before You Start

Update an app version.

#### Submitting a Request

1. Sign in to AppGallery Connect and click Apps and atomic services.
2. Find your app from the list and click the version to be rolled back.
3. Click Roll back in the upper right corner. In the displayed dialog box, enter the rollback reason and click OK.
  ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251110113007.96978930667922469187159885242670:50001231000000:2800:176B0DB1BD01A61F6CF5F6C44F15032CD455099DCBC617437E75ECB8A973C21A.png)
  After the preceding operations, **Released (applying for rollback)** will be displayed on the **Version information** page. Huawei will review your rollback request to ensure that the rollback complies with the AppGallery release guidelines. Please wait for the review result.
  ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251110113008.65379762053624847592364371573198:50001231000000:2800:C78E9D95EF927708EBF3ECB7C07325029E0F2397E9CA9AEA767166E56F79EAEB.png)
  After your app is rolled back, for example, from version 2 to version 1, if you want to update version 1 again, ensure that the submitted app signature is the same as that of version 2. Otherwise, an error will be reported when you select the app package. For details, please refer to [Solution of App Package Signature Inconsistency](https://developer.huawei.com/consumer/en/doc/doccenter-distribution/agc-help-update-version-0000001146436549#section15339193186).
  ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251110113008.37009393959803828976241981375855:50001231000000:2800:B4AA7F4AE6D917254A7F07F61C0F51DAB544F30F961092D66BFA8F77D135FB9D.png)
