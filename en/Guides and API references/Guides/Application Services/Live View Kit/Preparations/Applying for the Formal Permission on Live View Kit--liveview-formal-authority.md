---
title: "Applying for the Formal Permission on Live View Kit"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/liveview-formal-authority
fileName: liveview-formal-authority
lang: en
section: "Guides and API references > Guides > Application Services > Live View Kit > Preparations"
updated: "2026-12-02 11:49:15"
---
# Applying for the Formal Permission on Live View Kit

Once you have completed thorough [joint debugging](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/liveview-joint-commission-test) of Live View Kit on the debugging device and confirmed that both the design solution and functional experience comply with the [Live View Design Specifications](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/liveview-design-formula), you can submit a request for official permission. After receiving your request, we will review and validate your design solution and functional experience. You will receive the review result within seven working days.

1. Sign in to [AppGallery Connect](https://developer.huawei.com/consumer/en/service/josp/agc/index.html) and click **Development and services**.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ce/v3/SzFCNTWxQBaJNP7m78La6Q/en-us_image_0000002828670273.png?HW-CC-KV=V1&HW-CC-Date=20261205T130501Z&HW-CC-Expire=31536000000&HW-CC-Sign=58BB7B05AB67F04BA631B8E550AC06D945A40084A85B88AA0BE08E2C59F59533)
2. Find the project for which you want to enable Live View Kit.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/82/v3/vadclFTMQCu_qkuSBXeopA/en-us_image_0000002800270382.png?HW-CC-KV=V1&HW-CC-Date=20261205T130501Z&HW-CC-Expire=31536000000&HW-CC-Sign=712E2E1ECC226253D4D37B98C02F21BF7FC2A145C771E0794373733E45537BC6)
3. Go to **Grow** > **Push Kit** > **Settings**, select the app for which you want to enable Live View Kit, and click **Apply** next to **Live view**.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/38/v3/4ivlSrtCTlmgoy40ynS_qw/en-us_image_0000002828550349.png?HW-CC-KV=V1&HW-CC-Date=20261205T130501Z&HW-CC-Expire=31536000000&HW-CC-Sign=1DAB380C507B083A0AA5762AC17615A37224B7FAD301DB5D85F4386F87B2D293)
4. On the **Live view** page that is displayed, click **Try now**.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/81/v3/DYkjJJI_S9q1U3alM3G6NA/en-us_image_0000002828670279.png?HW-CC-KV=V1&HW-CC-Date=20261205T130501Z&HW-CC-Expire=31536000000&HW-CC-Sign=ECE76C19625512E5567A3F113BEDF3C50D2A2D2CB3CB0FCC999E58F4165EC375)
5. The **Live view** page is displayed. Click **Apply** for each scenario in the scenario list to apply for enabling Live View Kit as required.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/49/v3/pykDKRRnTHujwYM020IKAw/en-us_image_0000002800270388.png?HW-CC-KV=V1&HW-CC-Date=20261205T130501Z&HW-CC-Expire=31536000000&HW-CC-Sign=D7C41BFF9ED971BF9139D9481AB85784ADE55CBCA0491D6DF50706CEDCDEA6F0)
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3c/v3/QKP9L8PPTe-wEbu1DlS74A/en-us_image_0000002800110456.png?HW-CC-KV=V1&HW-CC-Date=20261205T130501Z&HW-CC-Expire=31536000000&HW-CC-Sign=B42ABA424CEF60F5F567C8F7ABF02586E17D9A6D1375C3985BA17092DE785A01)
6. Enter the scenario description, scenario integration solution, and remarks as instructed, and submit the request. Then wait for approval. For details, please refer to [Live View Kit Permission Request Requirements](#live-view-kit-permission-request-requirements).
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e2/v3/At98dRDySJG3f0wVAJlj7Q/en-us_image_0000002828550351.png?HW-CC-KV=V1&HW-CC-Date=20261205T130501Z&HW-CC-Expire=31536000000&HW-CC-Sign=66F517ED6841E3CB71740B8CF2C0D7F49511AC6846F41F271672A72E0846FD15)

#### Live View Kit Permission Request Requirements

#### Description

You need to describe the integration scenario, message display timing, and main display nodes. The information you provide will be used for customer service inquiries and other purposes. Please describe it in detail.

Example:

```
Take the ride-hailing scenario as an example. You can describe the scenario as follows:
Integration scenario: After a user hails a ride, display live view notifications about the ride progress, including pickup and trip updates.
Display timing: After a user submits an immediate ride-hailing order, or 30 minutes before the start of a scheduled ride-hailing order.
Display nodes: Calling driver, Driver on the way, Driver arrives at pickup point, Heading to destination, Arrived at destination - pending payment, Arrived at destination - payment completed
```

If your app supports mini programs from other apps, you must clearly specify whether the scope of the requested usage scenarios involves any mini programs from those apps. If mini programs from other apps are involved, ensure that the same task will not trigger live view notifications from multiple apps. When submitting the request, the following materials must be included as attachments:

- Proof of alignment with the mini program client. Both parties must clearly specify how the host app client handles tasks generated by its mini program within your app, such as confirming that the client will not send live view notifications for those tasks.
- Contingency plan for policy changes. Provide a plan to ensure a consistent user experience if the mini program client's policies change.

The communication proof and contingency plan must be prepared on a one-to-one basis for each usage scenario and each mini program. If additional mini programs are introduced under the same scenario in the future, submit the proof of alignment and the corresponding contingency plan for the newly added mini programs offline.

#### Integration Solution

Combine the screenshots of the approved integration solution's live-network performance (including the card, capsule, and lock-screen effects for each status node, along with the display timing description) and the implementation effects of major special scenarios into a single image. The final image cannot exceed 3 MB.

Example:

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c0/v3/LQrlarorTBuORNCfL2LYdw/en-us_image_0000002828670281.png?HW-CC-KV=V1&HW-CC-Date=20261205T130501Z&HW-CC-Expire=31536000000&HW-CC-Sign=64B2720BAA773910D2C7931D76A8AC9536B445D57683338B94F95A58BDAF487C)

Your Live View Kit integration solution must meet the requirements specified in the "Live View Design Specifications". You can design the solution based on the templates.

**Self-Check Before Submitting Your Request**

Before applying for the Live View Kit permission, you need to perform a self-check on the effect and user experience of the live view feature, and provide the self-check result in the remarks section. If a self-check item has been completed, mark √ in [ ].

- [ ] The uploaded screenshots meet the live view design specifications.
- [ ] Each live view activity has an end event.
- [ ] Live view notifications are consistent with the event progress and information in your app.
- [ ] Each event has only one live view.
- [ ] Solutions for major special scenarios have been considered and provided.
- [ ] The live view feature for the specified scenarios has been tested and meets the rollout requirements.
- [ ] I agree to the live view management specifications. If the live view does not comply with the design specifications or violates the scenario requirements, Huawei can revoke the permission for the scenario [Scenario name].

Enabling the formal permission involves solution review, testing, and acceptance. After the solution passes the review, you must cooperate with the testing and acceptance process, such as providing the acceptance method and the acceptance build. The entire process takes about 15 working days. Please check the request result in [AppGallery Connect](https://developer.huawei.com/consumer/en/service/josp/agc/index.html) or your mailbox.
