---
title: "Applying for Priority Notification Entitlement"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/priority-notification-permission-guidelines
fileName: priority-notification-permission-guidelines
lang: en
section: "Guides and API references > Guides > Application Services > Notification Kit"
updated: "2026-12-02 11:48:25"
---
# Applying for Priority Notification Entitlement

When a user's device receives a notification that contains the [priorityNotificationType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-notification-notificationrequest) field, the system identifies the notification as a priority notification and displays it with priority.

The following restrictions apply when you apply for the priority notification entitlement:

1. Priority notifications are available only to business and social communication apps.
2. The app must provide notification features for important contacts, @mentions, or urgent messages. After the entitlement is granted, it can be used only in the preceding scenarios. Screenshots or illustrations of the corresponding features must be provided during the application.
3. For the important contact scenario, the app must also support redirection to the important contacts list in the app. For details, see [Application Link Description](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/app-uri-config). Set the [linkFeature](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/app-uri-config#description-of-linkfeature) field to **PrimaryContactMgmt**.

The priority notification entitlement can be used only in scenarios that have passed the review. Using the entitlement for features or scenarios beyond the approved scope is considered a violation, and the platform will revoke the priority notification entitlement for the app.

#### Procedure

1. Sign in to [AppGallery Connect](https://developer.huawei.com/consumer/en/service/josp/agc/index.html) and click **Development and services**.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/48/v3/V3mw4jQmTYiUN15hS0vyYA/en-us_image_0000002800110540.png?HW-CC-KV=V1&HW-CC-Date=20261205T130502Z&HW-CC-Expire=31536000000&HW-CC-Sign=5769C0603851300500283451C7D5FA43FCE7770362F8FE0005C79C6F6AEBFEEA)
2. Find your project in the project list, and select the app for which you want to apply for the priority notification entitlement from the app list under the project.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c6/v3/PWcMOjL1Qr-tzxx0oSkhqg/en-us_image_0000002828550435.png?HW-CC-KV=V1&HW-CC-Date=20261205T130502Z&HW-CC-Expire=31536000000&HW-CC-Sign=93F70AF341DCD8C915B26DCA4474A534B5643B2824D9A27B640000E486E6F431)
3. Go to **Project settings** > **Manage open capabilities**, and click **Request** for **Priority notifications**.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d8/v3/N1_5hGGKQR2VQiswPJTO1w/en-us_image_0000002828670367.png?HW-CC-KV=V1&HW-CC-Date=20261205T130502Z&HW-CC-Expire=31536000000&HW-CC-Sign=E29C637BC690BB24E97F2B54277EAC8EE0D2A3EE987B70E6BDF99840732F8C61)
4. Refer to the template and provide the required information, including the app introduction, usage scenarios, purpose of application, attachments, and commitment information. Then click **Submit**.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/0d/v3/e35rrllTRQu3Z375lsGy4g/en-us_image_0000002800270478.png?HW-CC-KV=V1&HW-CC-Date=20261205T130502Z&HW-CC-Expire=31536000000&HW-CC-Sign=3B7FDC592DAACD0C343ECA7176CC59FE6FBCFF426A0D58ED4984832589EFCE4F)
5. Check the service enabling request message in the interaction center for the result of your priority notification entitlement application.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1e/v3/M-ahgJNPQlWhAjfzt5NeVg/en-us_image_0000002800110542.png?HW-CC-KV=V1&HW-CC-Date=20261205T130502Z&HW-CC-Expire=31536000000&HW-CC-Sign=B993A7AE52C7178A4E05CE8927A984D2FA0E1A38FD5B1E32B948E45B6E9384F6)
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7c/v3/LPSd6GF2Q3CK5U2i36CXfw/en-us_image_0000002828550437.png?HW-CC-KV=V1&HW-CC-Date=20261205T130502Z&HW-CC-Expire=31536000000&HW-CC-Sign=92111C29AF21F7C8E911A53A4C278E40A6F836F3A9989217D84E1D3850BA731F)
6. After your application for the priority notification entitlement is approved, go to the **Profile** tab in the left navigation tree on the **Certificates, app IDs, and profiles** page, click **Add** to regenerate a profile, and download the profile file to your local device. When [publishing the app](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-publish-app), make sure the profile is packaged into the app package.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/33/v3/tCz5OOUJQ5CaIJICq-FRXg/en-us_image_0000002828670369.png?HW-CC-KV=V1&HW-CC-Date=20261205T130502Z&HW-CC-Expire=31536000000&HW-CC-Sign=F8F475646A6EB708A03FE105F5C0E784808CD31EF82E845AA56928338C56C0FC)
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ad/v3/C7T-mUMCRQ2dAbmiXLcCww/en-us_image_0000002800270480.png?HW-CC-KV=V1&HW-CC-Date=20261205T130502Z&HW-CC-Expire=31536000000&HW-CC-Sign=8E64E3589561ABA29FE303DC31F4E502CCCD432186E4B0643412A7EC77945A90)
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/eb/v3/nMyOOxXERFehej6Oyn1a1w/en-us_image_0000002800110544.png?HW-CC-KV=V1&HW-CC-Date=20261205T130502Z&HW-CC-Expire=31536000000&HW-CC-Sign=98031E8E6CF0FA6BC9A33266CB20C8507A027DD52F007190474C84089D0A6830)
