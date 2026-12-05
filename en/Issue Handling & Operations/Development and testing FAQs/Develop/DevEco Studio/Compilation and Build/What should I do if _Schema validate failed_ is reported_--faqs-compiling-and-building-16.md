---
title: "What should I do if 'Schema validate failed' is reported?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-compiling-and-building-16
fileName: faqs-compiling-and-building-16
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > DevEco Studio > Compilation and Build"
updated: "2026-05-15 01:46:28"
---
# What should I do if "Schema validate failed" is reported?

**Symptom**

During project synchronization or compilation and build, the error "Schema validate failed" is reported.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7a/v3/MZublMiiRzCj8va9uhb5-A/en-us_image_0000002229604277.png?HW-CC-KV=V1&HW-CC-Date=20261205T130721Z&HW-CC-Expire=31536000000&HW-CC-Sign=9DD4F6248EF29CE9B74A8E1CBB73F7316319CC7E15DD4DD514D0277024E88021)

**Solution**

During development, after a project is created, the startup window is automatically set by default. If a field is deleted by mistake, an error will be reported. To improve the cold start performance of an application or service during development, you can set the icon and background color of the startup window as follows:

1. Right-click **resources** > **base** > **element** and choose **New** > **Element Resource File** from the shortcut menu to create a resource file.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/53/v3/blDTJqv2SDui7RSMHAu_xQ/en-us_image_0000002194318512.png?HW-CC-KV=V1&HW-CC-Date=20261205T130721Z&HW-CC-Expire=31536000000&HW-CC-Sign=9DFB4AFDD743D8F30BA7B0000D79DF759A05A30BAA6B57687CD7C68C1B1CEEE9)
2. In the dialog box that is displayed, you can set **File name**, for example, **color**, and set **Root element** to **color**.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9a/v3/kaM8X0lsTLSZ8lBXZkVQBg/en-us_image_0000002194158900.png?HW-CC-KV=V1&HW-CC-Date=20261205T130721Z&HW-CC-Expire=31536000000&HW-CC-Sign=F83B261B02DABB3EC966C95B8502A1E929ABA819B674633C286001B93D0E2982)
  After creating, the **color.json** file is shown as below.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8c/v3/7sRzchrqRveK0G0cgdx-SQ/en-us_image_0000002194318508.png?HW-CC-KV=V1&HW-CC-Date=20261205T130721Z&HW-CC-Expire=31536000000&HW-CC-Sign=1BABEA0E7A712E6944481E32C1EB77509B195B0C72148794805BDE8C7AEDC5D9)
3. Copy the **color.json** file created in [2](#en-us_topic_0000001233028585_li124901748185712) to the **ohosTest**>**resources**>**base**>**element** directory of the module.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/81/v3/aj5C6q3KRWWwqQcAR7LbHA/en-us_image_0000002229604281.png?HW-CC-KV=V1&HW-CC-Date=20261205T130721Z&HW-CC-Expire=31536000000&HW-CC-Sign=5C030FCDF8AF4EF153DEC4EE89197AD8AAAAB87EA3B3675B26DB925CC60504C3)
4. Add the **startWindowIcon** and **startWindowBackground** fields to the **abilities** array in the **src** > **main** > **module.json5** file of the module. If any field is missing, the error "ERROR: Schema validate failed" is reported. The **startWindowIcon** field is used to index the icon resource in **resources** > **base** > **media** of the module, and the **startWindowBackground** field is used to index the color in **resources** > **base** > **element** > **color.json**.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ad/v3/mJ760eUrQmieAq3iMqH5AQ/en-us_image_0000002194318504.png?HW-CC-KV=V1&HW-CC-Date=20261205T130721Z&HW-CC-Expire=31536000000&HW-CC-Sign=034562B782E4FFCFA6B2A0C4B92C330E2B4778D7C375E2E60248B19618265012)
5. Add the **startWindowIcon** and **startWindowBackground** fields to the **abilities** array in the **src** > **ohosTest** > **module.json5** file. The **startWindowIcon** field is used to index the icon resource in **resources**>**base**>**media** of module **ohosTest**, and the **startWindowBackground** field is used to index the color in **resources**>**base**>**element** > **color.json** file.
