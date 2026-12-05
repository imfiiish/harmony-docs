---
title: "Applying for Health Service Kit"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/health-apply
fileName: health-apply
lang: en
section: "Guides and API references > Guides > Application Services > Health Service Kit > Getting Started"
updated: "2026-12-02 11:48:41"
---
# Applying for Health Service Kit

Before applying for Health Service Kit, set up the development environment and complete basic preparations, such as [creating a HarmonyOS app](https://developer.huawei.com/consumer/en/doc/doccenter-submission/agc-help-create-app-0000002247955506) and [adding a public key fingerprint](https://developer.huawei.com/consumer/en/doc/harmonyos-guides/application-dev-overview#optional-adding-a-public-key-fingerprint), by referring to [Before You Start](https://developer.huawei.com/consumer/en/doc/harmonyos-guides/application-dev-overview). Then proceed with the following development steps.

1. Sign in to [HUAWEI Developers](https://developer.huawei.com/consumer/en/) and click **Console**.
2. On the **App services** page, click **Health Service Kit**. If the **Health Service Kit** card cannot be found, click **Customize console** in the upper right corner to add it.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/87/v3/1jULBtJjS7uoW7MriFT8PQ/en-us_image_0000002800110384.png?HW-CC-KV=V1&HW-CC-Date=20261205T130458Z&HW-CC-Expire=31536000000&HW-CC-Sign=DC5D0329C6DB646194983C31D0BD0A8B1FD61A314BC8ABBB2589BB0E24222BF7)
3. Click **Apply for Health Service Kit** and accept the agreement. Then the page for requesting data permissions is displayed.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/43/v3/WmQX3R5_Sy6rklg0Vlx7eA/en-us_image_0000002828550279.png?HW-CC-KV=V1&HW-CC-Date=20261205T130458Z&HW-CC-Expire=31536000000&HW-CC-Sign=33F095AC7E72CD59BB595FFC1BD59D7559EDBC09CA3F4EDEE0472E09B8400069)
4. Set **Product Type** to **HarmonyOS App**, fill in the request information, and select the data permissions your app requires.
  - When applying for Health Service Kit, comply with the least privilege principle. Data access permissions must align with the business needs. Do not request any permission that exceeds the business scope or is not currently required.
  - After your app or service is released, Huawei will conduct random checks on the use of permissions. The checks include but are not limited to spot checks on the released app or service, monitoring of API calls, and inspection by assigned specialists. You can refer to the agreement signed before applying for Health Service Kit to understand the check criteria and how the results will be handled.
  - For details about the OAuth permissions corresponding to each data type, please refer to [Permission Description](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/health-permission-description).
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f1/v3/uQePxEYkQA2VWX_KDVV14Q/en-us_image_0000002828670209.png?HW-CC-KV=V1&HW-CC-Date=20261205T130458Z&HW-CC-Expire=31536000000&HW-CC-Sign=55AAF811E8AA18DB3A907A443869F8D50A2A45B021E2ED8872510A22B6E1EDB3)
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/10/v3/IErvjhGGR-Ky7uK5a0RoBw/en-us_image_0000002800270318.png?HW-CC-KV=V1&HW-CC-Date=20261205T130458Z&HW-CC-Expire=31536000000&HW-CC-Sign=3FB0B94543E9F3A79E683706D6C00446C7B86FE4D69CAD76C9111B0D8CFB7B23)
5. To ensure user privacy and data security, Health Service Kit requires you to provide related materials and information to justify the data permissions requested by your app.
  Please read [What Are the Common Issues That Lead to Health Service Kit Request Rejection?](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/health-faqs#what-are-the-common-issues-that-lead-to-health-service-kit-request-rejection) before submitting materials to avoid similar issues in your request.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/64/v3/D-ExXzoyRq2Mjh3vNBWWzg/en-us_image_0000002800110386.png?HW-CC-KV=V1&HW-CC-Date=20261205T130458Z&HW-CC-Expire=31536000000&HW-CC-Sign=4A653D0360B23F7EC2C07397DF56A2A456C90E2386D1030A6B164DE6841462C4)
6. Request the test permissions.
  Your request needs to be manually reviewed, which takes about 10 working days. The review result will be sent to you by email.
  - If the submitted materials do not meet the requirements, the request will be rejected. Modify your materials based on the rejection reason in the email and resubmit them. The review of your resubmission also takes about 10 working days. If you have any other questions, please contact the [intelligent assistant](https://developer.huawei.com/consumer/en/customerService/#/bot-dev-top/faq-top/faq-talk-top).
  - Once the request is approved, your app is granted test permissions and can call the corresponding APIs to obtain the Health Service Kit data for development and testing.
    - After your initial request for the test permissions is approved, the permissions will take effect promptly. If your business scope changes, modify the permissions and submit a new request. Please wait for 1 hour after modifying the test permissions before performing verification tests.
    - The approval at this stage is for development and testing purposes only. During the test phase, the number of users is limited, and only the first 100 users can use Health Service Kit in your app. To remove the limit on the number of users, submit a verification request after your app has completed testing and verification. For details, please refer to [Applying for Formal Permissions](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/health-verification).
    - [Apply for formal permissions](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/health-verification) within one year after the test permissions are granted. Otherwise, the granted test permissions will be revoked.
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9a/v3/FW7X1AN4SsK4fyQDN9NniA/en-us_image_0000002828550281.png?HW-CC-KV=V1&HW-CC-Date=20261205T130458Z&HW-CC-Expire=31536000000&HW-CC-Sign=C516D9E896F17B65A96CEAA20FE797D8F3B04C4360E05D191D50D711B287C02F)
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8a/v3/gpbrm20cQ62PvPDtH2NSZw/en-us_image_0000002828670211.png?HW-CC-KV=V1&HW-CC-Date=20261205T130458Z&HW-CC-Expire=31536000000&HW-CC-Sign=1393935CC97330CFC96653BD671B13BF635E5CA7474FD6E2A047165578167CE2)
7. Manage permissions.
  If your business scope changes, click **Manage** to modify the permissions accordingly and submit a new request.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d1/v3/bp6MUCHiTR2yAa0w01CZng/en-us_image_0000002800270320.png?HW-CC-KV=V1&HW-CC-Date=20261205T130458Z&HW-CC-Expire=31536000000&HW-CC-Sign=0AF10CA507DBB3C25E624E491A814B2D865AFBEA3C722F8FD1FE370ACB29E76F)
