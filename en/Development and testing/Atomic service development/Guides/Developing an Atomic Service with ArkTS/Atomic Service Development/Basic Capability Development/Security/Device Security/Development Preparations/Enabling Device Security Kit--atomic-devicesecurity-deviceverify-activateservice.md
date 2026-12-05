---
title: "Enabling Device Security Kit"
source: https://developer.huawei.com/consumer/en/doc/doccenter-atomic-service/atomic-devicesecurity-deviceverify-activateservice
fileName: atomic-devicesecurity-deviceverify-activateservice
lang: en
section: "Development and testing > Atomic service development > Guides > Developing an Atomic Service with ArkTS > Atomic Service Development > Basic Capability Development > Security > Device Security > Development Preparations"
updated: "2026-11-19 02:50:32"
---
# Enabling Device Security Kit

Before enabling Device Security, [make necessary preparations](https://developer.huawei.com/consumer/en/doc/harmonyos-guides/application-dev-overview).

1. Sign in to [AppGallery Connect](https://developer.huawei.com/consumer/en/service/josp/agc/index.html) and click **Development and services**.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/94/v3/Jy34Sc39TW-k8zz5z2QE-Q/en-us_image_0000002787027446.png?HW-CC-KV=V1&HW-CC-Date=20261205T130653Z&HW-CC-Expire=31536000000&HW-CC-Sign=E1F40FDFA1C75D5ADCED8FBF7DCE7D3B953AA98BE0CF1DE0D5B6A9E5997FEA53)
2. Click the project for which you want to enable Device Security Kit.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/67/v3/VdbbfdroQ_mEkbxEZSGHMg/en-us_image_0000002816266841.png?HW-CC-KV=V1&HW-CC-Date=20261205T130653Z&HW-CC-Expire=31536000000&HW-CC-Sign=D765B9CDA0C67EF97714F40ACF194047DAE4A1F000B30D10D18ED6B09D902B52)
3. Click the **Manage open capabilities** tab and enable the required functions.
  - **DeviceVerify**: To enable this function, select **Device status detection** and click **Save**.
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4d/v3/Wf0UEQeJSvigIB47jvxGAQ/en-us_image_0000002816146919.png?HW-CC-KV=V1&HW-CC-Date=20261205T130653Z&HW-CC-Expire=31536000000&HW-CC-Sign=3B80F03BD3D513E0B05CC47EC752C989CDB5B98613B9C9B3370CE328B9CDAEA1)
  - **SafetyDetect**: To enable this function, select **Safety Detect** and click **Save**.
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3/v3/jd4jPRR-QpCnwr7yPuwu5A/en-us_image_0000002787187394.png?HW-CC-KV=V1&HW-CC-Date=20261205T130653Z&HW-CC-Expire=31536000000&HW-CC-Sign=16E15557BFF13AF5FA3377BFA23B635E42E82D066E0E8BE178E717F35A8574BF)
  - **TrustedAppService**: To enable this function, select **Trusted Application Service** and click **Save**.
    To enable TrustedAppService, you need to be on the trustlist first. Send your developer ID, company name, app name, requested service, and the application scenario to agconnect@huawei.com. AppGallery Connect operations personnel will review related materials. After your request is approved, the operations personnel will add you to the trustlist that can use the restricted service. The review takes 1–3 working days.
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/0e/v3/EaVhDvXhT1-fzlp3e4mn4w/en-us_image_0000002787027448.png?HW-CC-KV=V1&HW-CC-Date=20261205T130653Z&HW-CC-Expire=31536000000&HW-CC-Sign=AA900951E99452632C9E21BFD74B43F079248808B9DB3E008B91F532B1A293A6)
  - **Digital Shield**: Before applying for this service, complete [identity verification as an enterprise developer](https://developer.huawei.com/consumer/en/doc/start/edrna-0000001062678489) on [HUAWEI Developers](https://developer.huawei.com/consumer/en/). After the verification is successful, you can find the corresponding service entry on the **Manage open capabilities** page.
    1. Click the Request button on the right of the Digital Shield Service area to access the service.
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/0b/v3/zeVpBSHfRpu376SHTp22vA/en-us_image_0000002816266843.png?HW-CC-KV=V1&HW-CC-Date=20261205T130653Z&HW-CC-Expire=31536000000&HW-CC-Sign=24388BABA935FE82CF1675DB990916985760499A4A1F0C78DCCED66A03465544)
    Enter the reason for requesting the digital shield service and its application scenario in the request dialog box. AppGallery Connect operations personnel will review related materials, which takes 1–3 working days. After the request is approved, you can save your service configuration.
    1. After the request is approved, select the corresponding service and click Save to save the service configuration.
4. Request a profile (.p7b) file. For details, please refer to [Requesting a Debug Profile](https://developer.huawei.com/consumer/en/doc/doccenter-distribution/agc-help-add-debugprofile-0000001914423102).
  After the service is enabled, you need to request a new profile (.p7b) file.
