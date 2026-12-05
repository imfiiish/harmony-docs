---
title: "Refunding"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/iap-refund
fileName: iap-refund
lang: en
section: "Guides and API references > Guides > Application Services > IAP Kit > After-sales"
updated: "2026-12-02 11:48:28"
---
# Refunding

When [a user requests a refund](#requesting-a-refund) from a non-game app, you can process this request in [AppGallery Connect](https://developer.huawei.com/consumer/en/service/josp/agc/index.html).

- Refunds can only be initiated by users. For details, please refer to [Requesting a Refund](#requesting-a-refund).
- For a game app, [the refund request](#requesting-a-refund) will be processed by Huawei game operations personnel. In this case, just skip this topic.

#### Processing a Refund Request

To use the refund management function, make sure that you have at least one of the following roles with the refund permission: account holder, administrator, app administrator, and finance personnel. For details, please refer to [Adding a Member Account](https://developer.huawei.com/consumer/en/doc/doccenter-distribution/agc-help-manageaccount-0000001099996700#section151241455193313).

After you have the refund permission, you can process a refund request as follows:

1. Sign in to [AppGallery Connect](https://developer.huawei.com/consumer/en/service/josp/agc/index.html) and click Apps. In the app list, click the app for which the refund request comes.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a5/v3/3LtewdSBRE6MiEXZqzpuNw/en-us_image_0000002828550309.png?HW-CC-KV=V1&HW-CC-Date=20261205T130500Z&HW-CC-Expire=31536000000&HW-CC-Sign=D5EC22C27A3C8FC333C4F65E823A3B95C9A75F5EC5A007E88CAD4D5D3DF42EE3)
2. On the **Operate** tab, choose **Products** > **Refund Management**. Then, you can view the refund request.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/97/v3/GCJ2J5XET9KunwMS4m0l_g/en-us_image_0000002828670239.png?HW-CC-KV=V1&HW-CC-Date=20261205T130500Z&HW-CC-Expire=31536000000&HW-CC-Sign=03DAC211EE825FA6464912D8CD4AF38B605F229D65E117DC5B6E4C46F8E09F11)
3. Process the refund request.
  **Approve**: If you want to approve the refund request, input the amount in the **Refund amount** field and click **Approve**. In the confirmation dialog box, click **OK**.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/40/v3/ObrXqR7FRpuTOyeb1wampQ/en-us_image_0000002800270348.png?HW-CC-KV=V1&HW-CC-Date=20261205T130500Z&HW-CC-Expire=31536000000&HW-CC-Sign=59A439AEC7FAD83ABF620CB5425556E06B9E42F12D22947E78CE324B0B166195)
  **Reject**: If you want to reject the refund request, click **Reject**, input the reason for rejection, and click **OK**.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/0c/v3/lx5XU-TKQ8uyMlcIXQD5Sg/en-us_image_0000002800110416.png?HW-CC-KV=V1&HW-CC-Date=20261205T130500Z&HW-CC-Expire=31536000000&HW-CC-Sign=604B969A9B148C445F20374096FFE93E2C4E86DC31F49180AE23524A28B177EE)
  **View details**: You can also click **View details** to access the **Refund details** page. On this page, you can check the request details, specify **Refund amount** and **Review result** accordingly, and finally click **Submit**. (If you determine to reject a refund request, ignore **Refund amount**.)
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2f/v3/nb4Pn-hzTbig5ND0aJ7lXw/en-us_image_0000002828550311.png?HW-CC-KV=V1&HW-CC-Date=20261205T130500Z&HW-CC-Expire=31536000000&HW-CC-Sign=BFE111F13A98847EA45A4EFEC5F88640DE4629EACD51E43FB7EDF309792623BB)
  **View completed refund requests**: Click the **Completed** tab to view completed refund requests. You can sort the requests by request time in descending or ascending order.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4d/v3/8N3AJIt8QDKA6cQ2CZE0Jw/en-us_image_0000002828670241.png?HW-CC-KV=V1&HW-CC-Date=20261205T130500Z&HW-CC-Expire=31536000000&HW-CC-Sign=AC323D520F91B41B826870D5A26C0B5E78C046C4BC47ABC61E68960665B6E81E)
  Below lists the refund request statuses.
  | **No.** | **Refund Request Status** | **Description** |
  | --- | --- | --- |
  | 1 | Rejected | The refund request is rejected by you. |
  | 2 | Approved | The refund request is approved by you. |
  | 3 | Refund successful | The refund request is approved by you, and the refund process is already completed by Huawei. |
  | 4 | Refund failed | The refund request is approved by you, but the refund process fails to be completed by Huawei. |
  | 5 | Overdue and unprocessed | The refund request is not processed by you within the specified timeframe, and Huawei's operations team will process this request. |

#### Requesting a Refund

- The refund function is available for both game and non-game apps on HarmonyOS 6.16.10 or later versions. (To check the HarmonyOS version, go to **Settings** > **HUAWEI ID** > **Payment & purchases** > **More settings** > **About**. The path may vary depending on the OS version.)
- Refund processing is not immediate. In general, it takes about seven working days from the time a refund request is submitted to its completion.

Users who wish to request a refund for a purchased digital product can select the relevant order and follow the on-screen instructions to submit their request. After you approve the refund request, the user will receive the refund amount.

Here are step-by-step instructions:

1. Go to **Settings**, access the **HUAWEI ID** screen, and tap **Payment & purchases**. On the **Purchase history** screen, tap the order for which a refund is needed. Then, on the **Details** screen, tap **Report issue**.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/98/v3/SiSM-VMOQDmC4-18iqCR4Q/en-us_image_0000002800270350.png?HW-CC-KV=V1&HW-CC-Date=20261205T130500Z&HW-CC-Expire=31536000000&HW-CC-Sign=85BD04F0B014DC0D595172E77228D04F54A94908813AFA0239CD32B526207B2F)![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/25/v3/A6IgaT8hQ_6mFbo9jimPuw/en-us_image_0000002800110418.png?HW-CC-KV=V1&HW-CC-Date=20261205T130500Z&HW-CC-Expire=31536000000&HW-CC-Sign=FCFE38BF9284D1FC9CB5B5D7BBC974FC82F1F4785439CCE2A1215C93544ECBC4)
2. On the **Report issue** screen, tap **Request refund**, select a reason, and tap **Submit**.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/0/v3/Rkz5sq7nREGsQFqcKhDS2w/en-us_image_0000002828550313.png?HW-CC-KV=V1&HW-CC-Date=20261205T130500Z&HW-CC-Expire=31536000000&HW-CC-Sign=E72B06C1D33C9B03603E9DC2F57546FF907CBE30C0E79FB1D84902315BF67A78)![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ca/v3/MabOM6nQR0Kt4c_QCOAMzw/en-us_image_0000002828670243.png?HW-CC-KV=V1&HW-CC-Date=20261205T130500Z&HW-CC-Expire=31536000000&HW-CC-Sign=01F38024067126057CAF402635378078693EF1628C20396C9AE2A15B31A92422)
  On the **Report issue** screen, tap **View refund records** to check the statuses of all refund requests.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7d/v3/qyq_vBvqR8Gla995AnJHQg/en-us_image_0000002800270352.png?HW-CC-KV=V1&HW-CC-Date=20261205T130500Z&HW-CC-Expire=31536000000&HW-CC-Sign=D8A126D4E696F094A957CB04F3446FE73E4D8C49959FE1B7F51EAEC551A5BB6B)![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a2/v3/Evjc7ghMQKWJiHTQ00VHiQ/en-us_image_0000002800110420.png?HW-CC-KV=V1&HW-CC-Date=20261205T130500Z&HW-CC-Expire=31536000000&HW-CC-Sign=CFFEF949A7C97ACF826B840C32C4BFD9B08CFC698B21913CC9A8BEE6711DFEFD)

#### Integrating the Refund API Within the App

- Only non-game apps are allowed to integrate the refund API.
- The refund API is applicable to only the refund of orders generated by the app itself.

**Showing the Refund Screen**

After a user initiates a refund request, your app sends a [createRefundRequest](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/iap-iap#iapcreaterefundrequest) request to IAP Kit to show the refund screen. The **createRefundRequest** request must contain the **purchaseOrderId** of the order to be refunded.

**Sample code**

```
import { iap } from '@kit.IAPKit';
import { BusinessError } from '@kit.BasicServicesKit';
import { common } from '@kit.AbilityKit';
import Logger from '../common/Logger';
// ...
  /**
   * Show the refund screen.
   */
  async createRefundRequest() {
    if (!this.purchaseOrderId) {
      Logger.error(TAG, `Failed to create refund request. Error params`);
      return;
    }
    const context: common.UIAbilityContext = this.getUIContext().getHostContext() as common.UIAbilityContext;
    await iap.createRefundRequest(context, this.purchaseOrderId).then(() => {
      // Refund successful.
      Logger.info(TAG, 'Succeeded in create refund request.');
      // ...
    }).catch((err: BusinessError) => {
      // Refund failed.
      Logger.error(TAG, `Failed to create refund request. Code is ${err.code}, message is ${err.message}`);
      // ...
    });
  }
```
