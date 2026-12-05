---
title: "Hard Coding and Concatenation Prevention"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/l10n-hard-coding-concatenate
fileName: l10n-hard-coding-concatenate
lang: en
section: "Guides and API references > Guides > Application Framework > Localization Kit > Application Localization > Application Translation"
updated: "2026-12-02 11:50:19"
---
# Hard Coding and Concatenation Prevention

#### Use Cases

A key part of localization is the translation of resource files. To improve the translation efficiency, avoid hard coding and concatenation during development.

For example, in the following figure, "Rain tomorrow" and "Bring an umbrella" are directly concatenated, causing a capitalization issue in the sentence.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4d/v3/2m5v7lUzTJusThyS2dcWHw/en-us_image_0000002828669559.png?HW-CC-KV=V1&HW-CC-Date=20261205T130430Z&HW-CC-Expire=31536000000&HW-CC-Sign=C856C9D92291071E09A450AA2FC7C4708778B92898E556B5B661219C01B8A376)

#### Constraints

1. Avoid using hard coding. Extract the strings to be translated into resource files, separate them from the code, and use dedicated APIs for loading. For details, see [Multilingual Resource Provisioning](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/l10n-multilingual-resources).
2. Do not directly concatenate strings. If variables (for example, **Video** and **Browser** in **Open Video** and **Open Browser**) are present, use placeholders as the substitute of variables to make the syntax complete.
  Example of a resource placeholder:
  ```
  {
    "name": "string1",
    "value": "Open %s"
  }
  ```
