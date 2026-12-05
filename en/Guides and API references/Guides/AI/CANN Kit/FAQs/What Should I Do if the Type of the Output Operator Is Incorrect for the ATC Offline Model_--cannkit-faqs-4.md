---
title: "What Should I Do if the Type of the Output Operator Is Incorrect for the ATC Offline Model?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/cannkit-faqs-4
fileName: cannkit-faqs-4
lang: en
section: "Guides and API references > Guides > AI > CANN Kit > FAQs"
updated: "2026-12-02 11:46:42"
---
# What Should I Do if the Type of the Output Operator Is Incorrect for the ATC Offline Model?

In the Caffe network, some layers of the same type have different computing functions. For example, at the **DetectionOutput** layer, you need to specify the detection operator types such as **FSRDetectionOutput** and **SSDDetectionOutput** through operator mapping. Otherwise, the ATC fails to generate the offline model. To avoid errors, use either of the following solutions:

- Solution 1: Add the **--op_name_map** parameter to the ATC command. For details, please refer to the settings of the **op_name_map** parameter in [ATC Parameters](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/cannkit-overall-parameter).
- Solution 2: In the proto model file of the original network, specify the output operator type as **SSDDetectionOutput**, as shown in the following figure.
  **Figure 1** Output operator type before modification (left) and after modification (right)
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d4/v3/QjbeL-JNTVuwQyO3ajHbaA/en-us_image_0000002800110728.png?HW-CC-KV=V1&HW-CC-Date=20261205T130508Z&HW-CC-Expire=31536000000&HW-CC-Sign=33190800BD667A4DF5ED1824FAE7596798B0713C91B327755CA61D6808817173)
