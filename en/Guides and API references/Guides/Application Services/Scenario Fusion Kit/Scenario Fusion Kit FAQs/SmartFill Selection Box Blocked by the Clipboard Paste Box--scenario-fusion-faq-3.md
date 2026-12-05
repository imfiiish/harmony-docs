---
title: "SmartFill Selection Box Blocked by the Clipboard Paste Box"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/scenario-fusion-faq-3
fileName: scenario-fusion-faq-3
lang: en
section: "Guides and API references > Guides > Application Services > Scenario Fusion Kit > Scenario Fusion Kit FAQs"
updated: "2026-12-02 11:48:56"
---
# SmartFill Selection Box Blocked by the Clipboard Paste Box

**Symptom**

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2c/v3/9fZKVLivRqWtgEMPKHOqbQ/en-us_image_0000002828550529.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T130505Z&HW-CC-Expire=31536000000&HW-CC-Sign=62190625FB101E9E04665844334B33DCB7313BA620324F793B7FA3AE68122B6B)

**Solution**

Set **selectionMenuHidden** to **true** in the code to hide the clipboard paste box.

```
Row() {
  Text('Name:').textAlign(TextAlign.End).width('25%')
  TextInput().width('75%').contentType(ContentType.PERSON_FULL_NAME).selectionMenuHidden(true)
}
```
