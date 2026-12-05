---
title: "Setting Automatic Price Updates"
source: https://developer.huawei.com/consumer/en/doc/doccenter-distribution/agc-help-refreshprice-0000001334949257
fileName: agc-help-refreshprice-0000001334949257
lang: en
section: "Listing, Distribution & Ops > Distribution > AppGallery Connect Help Center > Operating an App > Product Management"
updated: "2025-09-08 01:58:07"
---
# Setting Automatic Price Updates

In addition to manually editing the product price, you can also use the automatic price update function to automatically convert the price based on exchange rates in time.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20250908095807.29001369329135742512826128864193:50001231000000:2800:07E847128F08D1FF9F93E6D7F7B4E49470A1E9F5E07CCBDB634EDB57630B02AF.png)

- Currently, this function is available only to specific developers.
- For countries or regions for which this function has been enabled, you cannot manually edit the product prices through the relevant API. Otherwise, error code 20008 will be reported. To do that, disable the automatic price update function first on the Settings page of Product Management in AppGallery Connect.

#### Before You Start

You have successfully created in-app products.

#### Development Procedure

1. Sign in to AppGallery Connect and click My apps.
2. Click an app for which you need to set the automatic price update function.
3. Go to Operate > Products > Product Management.
4. On the Products tab page, click Settings.
  ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20250908095807.80895186093980952197591579634737:50001231000000:2800:C7AA487B76854E74B438D852944AD38BB24D9570167EAFCA3EC4D876FD59638A.png)
5. On the Settings page, select the countries or regions for which you need to enable the automatic price update function.
  ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20250908095807.61140201036815226284654956734398:50001231000000:2800:DA8A930112A5A741283B13855C7A7C7E84F884FBB9A923134B1B4E108456FEF2.png)
  The price of the in-app products released in the selected countries and regions will be automatically updated at a fixed time every day. The updated price equals the base price multiplied by the latest exchange rate. The setting is applied to all products of the current app. You can check the latest product price on the price page of the specific product.
  ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20250908095807.51026905114528178614247456361340:50001231000000:2800:52E8CAA01D2007B5428017F653E1F5C5AD61691E3D6F5F38D5BF51BB86AEA56F.png)
6. Click Save. In the displayed dialog box, click OK.
  ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20250908095807.34342111616370242154350112911314:50001231000000:2800:0661A19C47B24F2B0EC6B10196AE96AF3260190C43A440EFA36F1B82260F5E81.png)
  - The price of the in-app products released in the selected countries and regions cannot be edited manually.
  - Once the setting takes effect, the system deletes the promotion activities in these countries or regions.
  - To manually edit the price or set the promotion activities, disable the automatic price function of the corresponding country or region first.
  ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20250908095807.94824814355398988156719388735082:50001231000000:2800:8DC5AF9A8FCADFFF70788E4DD678D75836D9069816AB0B5FF302F7016C9293DB.png)
