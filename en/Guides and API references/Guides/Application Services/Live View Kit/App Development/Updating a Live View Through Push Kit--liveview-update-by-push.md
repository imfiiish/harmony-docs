---
title: "Updating a Live View Through Push Kit"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/liveview-update-by-push
fileName: liveview-update-by-push
lang: en
section: "Guides and API references > Guides > Application Services > Live View Kit > App Development"
updated: "2026-12-02 11:48:50"
---
# Updating a Live View Through Push Kit

#### Use Cases

Updating a live view locally depends on the app's running. To ensure that the live view can be updated and ended properly within the lifecycle, you are advised to use Push Kit to update the live view in real time.

The following figure shows the process of updating a live view through Push Kit.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/cd/v3/cgAneK48QPy0xyWjmZXwuQ/en-us_image_0000002800110464.png?HW-CC-KV=V1&HW-CC-Date=20261205T130501Z&HW-CC-Expire=31536000000&HW-CC-Sign=5E22AB27CAD7FB73715DB7E29450BF4BF039297919BF797880DCB0CF585C8E3F)

1. Request a push token from Push Kit.
2. Create a live view using Live View Kit. Then you need to save the live view ID, push token, live view scenarios (**event**), and business service status attributes to your app server.
3. When the user's order status in the service changes, Push Kit pushes update messages to update or end the live view.

For details about the development process, please refer to [Pushing a Live View Message](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/push-update-liveview).

For details about the field mapping between Live View Kit ArkTS APIs and Push Kit REST APIs, please refer to [API Parameter Mapping Between Live View Kit and Push Kit](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/liveview-api-map).

#### Support for Downloading Online Images

Starting from version 26.0.0, Live View Kit supports downloading online images through Push Kit. The restrictions are as follows:

1. The size of the online image to be downloaded cannot exceed 512 KB.
2. The supported online image formats include JPG, JPEG, PNG, BMP, and WebP.
3. Only HTTPS-based image URLs are supported, meaning only URLs starting with **https://** are allowed.
4. Only positions 1 to 7 support online image download. For details, please refer to [Request Body Parameters](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/push-scenariozed-api-request-param).

| Template Type | Illustration |
| --- | --- |
| Basic template | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/60/v3/lXgaoZv1RZCCdWpKzYAR9g/en-us_image_0000002828550359.png?HW-CC-KV=V1&HW-CC-Date=20261205T130501Z&HW-CC-Expire=31536000000&HW-CC-Sign=E674102A38AADA8575A19BC14FC957A2A84B8A927C18F6285DC4B296C3FF0A77) |
| Progress visualization template | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/25/v3/dHKKzBGvQNq-tLwyPMu8JA/en-us_image_0000002828670289.png?HW-CC-KV=V1&HW-CC-Date=20261205T130501Z&HW-CC-Expire=31536000000&HW-CC-Sign=A5824E61A623BFCD0337CDF25178CBF3E75121280E2843C55E1E349233F34B6C) |
| Emphasized text template | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f3/v3/49hpZairQX6ZlVdVZ_9dxw/en-us_image_0000002800270400.png?HW-CC-KV=V1&HW-CC-Date=20261205T130501Z&HW-CC-Expire=31536000000&HW-CC-Sign=DB7A8100BB0470C0874E5493D73B770A66FE8678DC340AEBF9298FC1D65D6A5D) |
| Left-right text template | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e4/v3/mvCKy0unQWaQ4TDIMILjSA/en-us_image_0000002800110466.png?HW-CC-KV=V1&HW-CC-Date=20261205T130501Z&HW-CC-Expire=31536000000&HW-CC-Sign=7D2932B3885F9F6F90DE2D1C3E9CBBCDA608BCDD79EEBB027E7CE168EAB91D80) |
| Live scores template | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/54/v3/DT02u_IkQ4aYFEhF1jh_sA/en-us_image_0000002828550361.png?HW-CC-KV=V1&HW-CC-Date=20261205T130501Z&HW-CC-Expire=31536000000&HW-CC-Sign=ADCE4AAD4F98004698F80FDC9EA64FC0891EE48257348E9A5D933DE8CDCC4123) |
| Capsule template | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2e/v3/C9OM1V0uTVa0eKNyKvKUNg/en-us_image_0000002828670291.png?HW-CC-KV=V1&HW-CC-Date=20261205T130501Z&HW-CC-Expire=31536000000&HW-CC-Sign=A130EAF2AAECFD2B109295F1D00CC81C20BE9AF1EE555703DB1B26C56BF2E54E) |
