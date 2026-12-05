---
title: "Sandbox Testing"
source: https://developer.huawei.com/consumer/en/doc/doccenter-distribution/agc-help-testaccount-0000001146438651
fileName: agc-help-testaccount-0000001146438651
lang: en
section: "Listing, Distribution & Ops > Distribution > AppGallery Connect Help Center > Testing an App"
updated: "2025-07-03 12:06:01"
---
# Sandbox Testing

In the app test phase, you can configure sandbox test accounts in AppGallery Connect, use relevant services, such as downloading paid apps, making in-app purchases, and using Game Service with the test accounts, and test your app functions free of charge in the simulated environment.

#### Before You Start

To use sandbox tests for order, subscription, and game function services, integrate the HMS Core SDK 3.0 or a later version to your app. Other sandbox tests are as follows:

- Sandbox tests for IAP
- Sandbox tests for paid apps
- Sandbox tests for Game Service

#### Adding a Test Account

1. Sign in to AppGallery Connect and click Users and permissions.
2. Go to Sandbox > Test accounts and click Add.
  ![](https://communityfile-drcn.op.dbankcloud.cn/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20250703100002.03149547816743948056358405264643:50001231000000:2800:AB85C4A60C4C6D9F34BE7076F4EB22B0BCB076B444B2EC65061B22661FF834C4.png)
3. Enter your test account information and click OK.
  ![](https://communityfile-drcn.op.dbankcloud.cn/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20250703100002.43173599189505842588138432332542:50001231000000:2800:5BC3479B59EB9E59020FB55F9C1F58CB30987DE6622E134FD039673F54C0169D.png)
  A test account must be a registered HUAWEI ID.
  ![](https://communityfile-drcn.op.dbankcloud.cn/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20250703100002.33985869108974590866298774498524:50001231000000:2800:05663C892663399601E81B279203C451A6F5AA651B3162538C278BDC61E5CE81.png)

#### Clearing the Purchase History

To use a test account to repeatedly test the function of purchasing subscriptions and non-consumables, you can clear the purchase history.

1. Sign in to AppGallery Connect and click Users and permissions.
2. Go to Sandbox > Test accounts, select one or multiple accounts, and click Clear purchase history. After the operation is successful, purchase subscriptions and non-consumables again.
  ![](https://communityfile-drcn.op.dbankcloud.cn/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20250703100002.67948470348778867227943427114307:50001231000000:2800:6562253D46A00232F1D5C31DC42BF0F4A4EC2D148DD6A43EE89C2DD6065F2B5A.png)

#### Interrupting Purchases for a Test Account

To verify whether the handling logic works correctly when a purchase is interrupted due to network issues, you can simulate a failure by interrupting the purchase process for a test account.

1. Sign in to AppGallery Connect and click Users and permissions.
2. Go to Sandbox > Test accounts. Click an account to go to its details page and select Interrupt purchases for this test account.
  After you click **OK**, all purchase attempts by this test account in the sandbox environment will be interrupted.
  ![](https://communityfile-drcn.op.dbankcloud.cn/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20250703100002.19102291538933513416807483095450:50001231000000:2800:25E13359B5F737D50CDD5F0BBC3E88CE511D3CA43BB77C655C6199F0AF828F56.png)
3. To restore the purchase or subscription renewal of the test account, deselect Interrupt purchases for this test account and click OK.
