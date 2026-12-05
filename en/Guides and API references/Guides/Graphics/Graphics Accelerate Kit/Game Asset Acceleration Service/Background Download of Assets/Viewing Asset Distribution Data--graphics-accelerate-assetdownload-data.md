---
title: "Viewing Asset Distribution Data"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/graphics-accelerate-assetdownload-data
fileName: graphics-accelerate-assetdownload-data
lang: en
section: "Guides and API references > Guides > Graphics > Graphics Accelerate Kit > Game Asset Acceleration Service > Background Download of Assets"
updated: "2026-12-02 11:47:22"
---
# Viewing Asset Distribution Data

After releasing an asset download task, you can view the asset distribution data in AppGallery Connect.

1. Sign in to [AppGallery Connect](https://developer.huawei.com/consumer/en/service/josp/agc/index.html), click **Analyze**, and select your game from the app list.
2. Go to **Distribution analysis** > **Asset background download analytics**. You can click **Asset version** or **Date** on the displayed page to view asset download data by package version or date.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f0/v3/5WhwYY2uTWK08aErZy7nOw/en-us_image_0000002800110234.png?HW-CC-KV=V1&HW-CC-Date=20261205T130453Z&HW-CC-Expire=31536000000&HW-CC-Sign=6DCA1DDBC19BFC8F2A35A9B82C1FF15E9FB0A1F2391AB6F295D85D17F89D7D03)
  | Parameter | Unit | Description |
  | --- | --- | --- |
  | Total download devices | - | Total number of devices on which download is triggered. |
  | Total devices with successful downloads | - | Total number of devices on which download is successful. |
  | Total foreground download traffic | MB | Accumulated size of assets downloaded in the foreground. |
  | Total background download traffic | MB | Accumulated size of assets downloaded in the background. **Note**: For a downloaded asset, the size downloaded in the foreground plus the size downloaded in the background equals the size of the asset. For example, if 500 MB is downloaded in the foreground and 500 MB is downloaded in the background for an asset, the size of this asset is 1000 MB. |
