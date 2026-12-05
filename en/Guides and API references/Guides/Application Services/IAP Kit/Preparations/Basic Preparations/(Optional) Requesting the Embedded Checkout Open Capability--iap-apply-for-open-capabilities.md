---
title: "(Optional) Requesting the Embedded Checkout Open Capability"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/iap-apply-for-open-capabilities
fileName: iap-apply-for-open-capabilities
lang: en
section: "Guides and API references > Guides > Application Services > IAP Kit > Preparations > Basic Preparations"
updated: "2026-12-02 11:49:37"
---
# (Optional) Requesting the Embedded Checkout Open Capability

If you need to integrate the [CashierComponent (embedded IAP cashier component)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/iap-cashier-component), you need to apply for the corresponding permission.

#### Preparations for Requesting Open Capability

Complete the basic preparations by referring to [Application Development Preparations](https://developer.huawei.com/consumer/en/doc/harmonyos-guides/application-dev-overview), and then proceed with the following open capability preparations.

#### Embedded Checkout

To improve user experience, permission protection is provided for the embedded checkout service. Before calling related APIs, you need to submit a request for enabling the embedded checkout capability. This capability can be used only after the request is approved.

1. Sign in to [AppGallery Connect](https://developer.huawei.com/consumer/en/service/josp/agc/index.html) and click **Development and services**.
2. Select a project from the project list. Then, select the app for which you want to request the embedded checkout function from the app list.
3. Choose **Project settings** > **Manage open capabilities**, select the capability of **In-App Purchases (HarmonyOS NEXT)**, and click **Request** corresponding to the selected capability.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/80/v3/UWWRNx0fSGexJ-DUsHeenA/en-us_image_0000002800270330.png?HW-CC-KV=V1&HW-CC-Date=20261205T130500Z&HW-CC-Expire=31536000000&HW-CC-Sign=67FF2DC3AC631E96934EAE66DFD1D214323B3CB0DC50ACE9A4497881A9F650E1)
4. Provide necessary information for the request, including the app introduction and use cases, by referring to the template in **Request reason**, and click **Submit**.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9c/v3/q7xwS2fyRr2LYO-wSAxUqQ/en-us_image_0000002800110398.png?HW-CC-KV=V1&HW-CC-Date=20261205T130500Z&HW-CC-Expire=31536000000&HW-CC-Sign=070169E3F864E35FA1B9FF90D233B97DEFFAE30A4D3EA17990707D3FFCBC9FF2)
  Return to the **Manage open capabilities** page. The original **Request** button changes to **Requesting**. You will receive the request result within five working days. Please check the service enabling request information in the interaction center for updates.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/bf/v3/IGSig3FnQj278elECCxs_w/en-us_image_0000002828550293.png?HW-CC-KV=V1&HW-CC-Date=20261205T130500Z&HW-CC-Expire=31536000000&HW-CC-Sign=463E08379F656F13614FBAF80E10B4CEF45A853190526709AA51728C337EE35D)
  Once your request is approved, the interaction center will notify you, and the **Requesting** button will change to **Request** (grayed out). The embedded checkout open capability has been successfully enabled for your app.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/45/v3/ZgfgIEVZRz--EB1onpRubQ/en-us_image_0000002828670223.png?HW-CC-KV=V1&HW-CC-Date=20261205T130500Z&HW-CC-Expire=31536000000&HW-CC-Sign=0F9E41C81CE626EDE0FA283F5E5A7471E8C8B8C5404AD492D23D54418F458547)
