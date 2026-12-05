---
title: "How do I resolve the network connection error during HarmonyOS SDK downloads?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-development-environment-4
fileName: faqs-development-environment-4
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > DevEco Studio > Environment Setup"
updated: "2026-05-15 01:46:20"
---
# How do I resolve the network connection error during HarmonyOS SDK downloads?

**Symptom**

During a HarmonyOS SDK download, an error is displayed while the network connection is normal.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/16/v3/FSwkDUfUS8C3DogtMfPK3g/en-us_image_0000002229758633.png?HW-CC-KV=V1&HW-CC-Date=20261205T130720Z&HW-CC-Expire=31536000000&HW-CC-Sign=BDECA756C888B579708DADA2D955E15C2D87F3FFAF97A7FFF12D160C278A1277)

**Solution**

A possible cause is that the PC system language is English and the region code is US. Close DevEco Studio and perform the steps below to change the region code to CN:

In **C:\Users\_username_\AppData\Roaming\Huawei\DevEcoStudio4.1\options** (**/Users/_username_/Library/Application Support/Huawei/DevEcoStudio4.1/options** on macOS), open the **country.region.xml** file and change the value of **countryregion name** to **CN**.

```
<application>
    <component name="CountryRegionSetting">
        <countryregion name="CN"/>
    </component>
</application>
```
