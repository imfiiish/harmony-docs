---
title: "Enabling Device Security Kit"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/devicesecurity-deviceverify-activateservice
fileName: devicesecurity-deviceverify-activateservice
lang: en
section: "Guides and API references > Guides > System > Security > Device Security Kit > Development Preparations"
updated: "2026-12-02 11:52:56"
---
# Enabling Device Security Kit

Before enabling Device Security, [make necessary preparations](https://developer.huawei.com/consumer/en/doc/harmonyos-guides/application-dev-overview).

Device Security Kit provides DeviceVerify, SafetyDetect, TrustedAppService, BusinessRiskIntelligentDetection, and digital shield functions. You can enable one or more of the functions based on your service needs.

1. Sign in to [AppGallery Connect](https://developer.huawei.com/consumer/en/service/josp/agc/index.html) and click **Development and services**.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c2/v3/-4arIQygROymqbyDGlB2ew/en-us_image_0000002800269738.png?HW-CC-KV=V1&HW-CC-Date=20261205T130433Z&HW-CC-Expire=31536000000&HW-CC-Sign=98DBD78ACFC12759F82827459CB6A5D4A1AE81B0AA32C7EFEB3746282BB7809C)
2. Click the project for which you want to enable Device Security Kit.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/86/v3/-ooV016SSEODfLB-DRkj-g/en-us_image_0000002800109802.png?HW-CC-KV=V1&HW-CC-Date=20261205T130433Z&HW-CC-Expire=31536000000&HW-CC-Sign=6B805F2F6DCA5210DED645DA6FD54658FF9DDB4C9F9741120FF4092842B9A579)
3. Click the **Manage open capabilities** tab and enable the required functions.
  - **DeviceVerify**: To enable this function, select **Device status detection** and click **Save**.
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ff/v3/B58S23gwTLuEf-J6ZcM2Pg/en-us_image_0000002828549697.png?HW-CC-KV=V1&HW-CC-Date=20261205T130433Z&HW-CC-Expire=31536000000&HW-CC-Sign=2F7AD97F696C8E558439C54E3648A3E891ABFEAA9414F2749C31FC121079ABC3)
  - **SafetyDetect**: To enable this function, select **Safety Detect** and click **Save**.
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2e/v3/avMWH-y-Qji6qZJKE_VYhQ/en-us_image_0000002828669625.png?HW-CC-KV=V1&HW-CC-Date=20261205T130433Z&HW-CC-Expire=31536000000&HW-CC-Sign=954EB54704616E4925F66B9317483D323A95D94CFCAEA12D564E899711CF570F)
  - **TrustedAppService**: To enable this function, select **Trusted Application Service** and click **Save**.
    To enable TrustedAppService, you need to be on the trustlist first. Send your developer ID, company name, app name, requested service, and the application scenario to agconnect@huawei.com. AppGallery Connect operations personnel will review related materials. After your request is approved, the operations personnel will add you to the trustlist that can use the restricted service. The review takes 1–3 working days.
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9f/v3/fOyc0PRXToC2v6-_yKkrPA/en-us_image_0000002800269740.png?HW-CC-KV=V1&HW-CC-Date=20261205T130433Z&HW-CC-Expire=31536000000&HW-CC-Sign=4A6567CD89CC187C6513BAB212FF9910D9CDC380AC06EDADBF041D8E6BEFBA10)
  - **BusinessRiskIntelligentDetection - Fraud detection**: To enable this function, click **Request** on the right of **Fraud detection** to access the service. After the request is approved, select the service and click **Save**.
    1. Register as a developer on [HUAWEI Developers](https://developer.huawei.com/consumer/en/) and complete [identity verification as an enterprise developer](https://developer.huawei.com/consumer/en/doc/start/edrna-0000001062678489).
    2. Click **Request** on the right of **Fraud detection** to access the service.
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a9/v3/6v7UGB5ETNyQrJj86_Hhhg/en-us_image_0000002800109804.png?HW-CC-KV=V1&HW-CC-Date=20261205T130433Z&HW-CC-Expire=31536000000&HW-CC-Sign=1B9570680B6275E89ADEEF6ADC533B219AE529B76722D17A59A4C1EE421590ED)
    1. Provide the required information by referring to the template in the Request reason text box, including the developer ID, company name, app name, usage scenario, and legal basis for using the service. (To use the service, you need to declare personal data and its usage in the privacy statement of your app. For details, please refer to Personal Data Processing Information. Upload the proof of the legal basis as the attachment.) Then, click Submit.
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/70/v3/OHX19Yj9Qwu_KcmV4yVVhA/en-us_image_0000002828549699.png?HW-CC-KV=V1&HW-CC-Date=20261205T130433Z&HW-CC-Expire=31536000000&HW-CC-Sign=103376B58C87894B8DF3007E411694ADB55EE84D915ED0AD306E17CECA60EF90)
    After the request is submitted, AppGallery Connect operations personnel will review related materials, which takes 1–3 working days. After the request is approved, you can save your service configuration.
  - **Digital Shield**: Before applying for this service, complete [identity verification as an enterprise developer](https://developer.huawei.com/consumer/en/doc/start/edrna-0000001062678489) on [HUAWEI Developers](https://developer.huawei.com/consumer/en/). After the verification is successful, you can find the corresponding service entry on the **Manage open capabilities** page.
    1. Click the Request button on the right of the Digital Shield Service area to access the service.
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9c/v3/1SeBm-CERGKXZVT5zWfPlA/en-us_image_0000002828669627.png?HW-CC-KV=V1&HW-CC-Date=20261205T130433Z&HW-CC-Expire=31536000000&HW-CC-Sign=36BACE51E9FF442522079FECF54FD21BE2DF1F7BD41556ACA39974C7B4886BB6)
    Enter the reason for requesting the digital shield service and its application scenario in the request dialog box. AppGallery Connect operations personnel will review related materials, which takes 1–3 working days. After the request is approved, you can save your service configuration.
    1. After the request is approved, select the corresponding service and click Save to save the service configuration.
  - **RiskControlEngine**: Before requesting the RiskControlEngine service, you need to register as a developer on the [HUAWEI Developers](https://developer.huawei.com/consumer/en/) website and complete [enterprise developer identity verification](https://developer.huawei.com/consumer/en/doc/start/edrna-0000001062678489).
    1. Click the Request button on the right of RiskControlEngine to access the RiskControlEngine service.
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/89/v3/9FBORjomS1O76Zz4zHpAqg/en-us_image_0000002800269742.png?HW-CC-KV=V1&HW-CC-Date=20261205T130433Z&HW-CC-Expire=31536000000&HW-CC-Sign=7B5530149136C7FE1E0BCD31F7C0A06DF31EAB8FFF655E627207959CFB37D158)
    1. Provide the required information, including the company name, application user scale, and usage scenarios and purposes, by referring to the template in Request reason. Then, click Submit.
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/71/v3/URM7DNKDTWm7GKBd_KZX-w/en-us_image_0000002800109806.png?HW-CC-KV=V1&HW-CC-Date=20261205T130433Z&HW-CC-Expire=31536000000&HW-CC-Sign=C7994ACA7B22E16B75B57C1109A95CD1AF1EF765F174C751714324753328003B)
    After the request is submitted, AppGallery Connect operations personnel will review related materials, which takes 1–3 working days. After the request is approved, you can save your service configuration.
4. Request a profile (.p7b) file. For details, please refer to [Requesting a Debug Profile](https://developer.huawei.com/consumer/en/doc/doccenter-submission/agc-help-debug-profile-0000002248181278).
  After the service is enabled, you need to request a new profile (.p7b) file.
