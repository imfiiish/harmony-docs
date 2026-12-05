---
title: "Setting the Data Processing Location"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/liveview-data-process
fileName: liveview-data-process
lang: en
section: "Guides and API references > Guides > Application Services > Live View Kit > Preparations"
updated: "2026-12-02 11:48:50"
---
# Setting the Data Processing Location

To [update a live view through Push Kit](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/liveview-update-by-push), you need to set the default data processing location to China. Otherwise, messages may fail to be delivered, affecting the function of updating a live view through Push Kit.

To set the data processing location under **Project settings** > **Data processing location**, perform the following steps:

1. Sign in to [AppGallery Connect](https://developer.huawei.com/consumer/en/service/josp/agc/index.html) and click **Development and services**.
2. Click the project for which you want to set the data processing location.
3. Go to **Project settings** > **Data processing location**, and click **Edit**.
4. Select **China** in the **Enable** column, and set **China** as the default data processing location in the **Set as default** column.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/14/v3/--HRRpzKSx2Wjkr9Lr2XTQ/en-us_image_0000002828550343.png?HW-CC-KV=V1&HW-CC-Date=20261205T130501Z&HW-CC-Expire=31536000000&HW-CC-Sign=1D67B22FA3DD1378DF26BA6F2D1DD750F8D4CB955236814729C9AC7B98F54AC0)
5. Click **Save**.

If the data processing location is different from your server location, or is different from the location of a user that the app serves, messages will fail to be sent.
