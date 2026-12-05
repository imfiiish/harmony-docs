---
title: "Custom Conversion Events"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/store-attribution-trigger-custom
fileName: store-attribution-trigger-custom
lang: en
section: "Guides and API references > Guides > Application Services > AppGallery Kit > App Attribution Service > Preparations > Managing Conversion Events"
updated: "2026-12-02 11:49:39"
---
# Custom Conversion Events

**Partners with the developer role can perform the following operations on the conversion event management page:**

Add, modify, delete, and view custom conversion events.

When you add, modify, or delete custom conversion events, such operations will be reviewed by the operations team. Only an approved operation can take effect.

#### Adding a Custom Conversion Event

1. Choose **Conversion Event Management** on the left. The **Custom Conversion Events** tab page is displayed.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ac/v3/zfPbELnuRpiihqwToTX7og/en-us_image_0000002800270230.png?HW-CC-KV=V1&HW-CC-Date=20261205T130455Z&HW-CC-Expire=31536000000&HW-CC-Sign=B8B30B453DBD577994817584F8D2E546EEF2B123B7BB10B5159190F56A92AAD8)
2. Click **New** in the upper right corner to enter the **New Custom Conversion Event** page.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b5/v3/DI-JKA2CQQe4FV4_HTpz5A/en-us_image_0000002800110298.png?HW-CC-KV=V1&HW-CC-Date=20261205T130455Z&HW-CC-Expire=31536000000&HW-CC-Sign=F3342E623BD68437D5939B008BB42C45266E6981216B848FBA50247A6A6B13B4)
3. Enter an event name, event ID, and description, and click **OK**. A custom conversion event with the status of **Reviewing (new)** is generated.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/19/v3/uiRafzigSAioLKMDbk0jJA/en-us_image_0000002828550193.png?HW-CC-KV=V1&HW-CC-Date=20261205T130455Z&HW-CC-Expire=31536000000&HW-CC-Sign=6B83B30CBC3D2F2D5280AF5EABC67F0A08DD20CEDC4B80E10291E4DB37605307)

- Enter an event ID that ranges from 501 to 600.
- Both the event name and ID should be unique.

#### Modifying a Custom Conversion Event

1. Click **Edit** on the right of a custom conversion event in effective or rejected state.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1e/v3/4f1pQALkTpuPBsLco2ANbQ/en-us_image_0000002828670123.png?HW-CC-KV=V1&HW-CC-Date=20261205T130455Z&HW-CC-Expire=31536000000&HW-CC-Sign=F200498DA7F54526440C6243AC8BA44FE7F0025730176D7E5F5DC909F4C96797)
2. On the displayed editing page, modify the event name, event ID, and description, and then click **OK**.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b6/v3/BDckHt3tRJOCxGEGBkagtg/en-us_image_0000002800270232.png?HW-CC-KV=V1&HW-CC-Date=20261205T130455Z&HW-CC-Expire=31536000000&HW-CC-Sign=F82641AFE9143FB8AADBA0F73B34FC2F7C35F20B7CD974D91386DAAE39342A41)
3. View the modified data, which is in **Reviewing (new)** or **Reviewing (updated)** state.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/da/v3/S1dfwg0YTQyYmBw44b3XrQ/en-us_image_0000002800110300.png?HW-CC-KV=V1&HW-CC-Date=20261205T130455Z&HW-CC-Expire=31536000000&HW-CC-Sign=86BDA02A5B259CCDF122D29E3CF4ADBDE63B1D09CE12839F91BA1718F04700F9)

The modified record can take effect only after being approved. If it is rejected, the original event name and ID still apply.

- The new event name and ID should not be the same as those of any effective event or any event under review.
- After you modify a rejected event, its status will be displayed as **Reviewing (new)**.

#### Deleting a Custom Conversion Event

Click **Delete** on the right of a custom conversion event. Then click **OK** in the pop-up.

That way you can directly delete a rejected record.

If you are deleting an effective event, click **OK**. The status of the record changes from **Effective** to **Reviewing (deleted)**.

An effective record can only be deleted after being approved by the review team.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ab/v3/S6d-Wp0CTgmg3JJziRoLXQ/en-us_image_0000002828550195.png?HW-CC-KV=V1&HW-CC-Date=20261205T130455Z&HW-CC-Expire=31536000000&HW-CC-Sign=DB3D723BA2FB9CCBBEBBBBF8B36B97119D21F2874DFB425D3F917F4BF81DE607)

#### Viewing a Custom Conversion Event

Choose **Conversion Event Management** on the left and view the custom conversion event information.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/25/v3/yTY5x-zjT2miBhEx21nTPA/en-us_image_0000002828670125.png?HW-CC-KV=V1&HW-CC-Date=20261205T130455Z&HW-CC-Expire=31536000000&HW-CC-Sign=95AFFE05E1E6B5C83A8F523AE73283F51F82C91962E6675749070DE21A97552F)
