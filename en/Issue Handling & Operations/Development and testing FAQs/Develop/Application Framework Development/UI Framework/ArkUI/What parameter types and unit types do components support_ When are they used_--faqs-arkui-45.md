---
title: "What parameter types and unit types do components support? When are they used?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-arkui-45
fileName: faqs-arkui-45
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > Application Framework Development > UI Framework > ArkUI"
updated: "2026-05-15 01:46:58"
---
# What parameter types and unit types do components support? When are they used?

[Physical pixel (px)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#px10): represents physical pixels on the screen. 1 px corresponds to one physical pixel on the screen.

[Logical pixel (lpx)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#lpx10): represents logic pixels. This unit is the ratio of the actual screen width to the logical width (configured by [designWidth](https://developer.huawei.com/consumer/en/doc/doccenter-getting-started/module-configuration-file#pages) whose default value is **720**). For example, if **designWidth** is set to **720**, then 1 lpx is equal to 2 px for a screen with a 1440 px width.

[Virtual pixel (vp)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#vp10): represents screen density–dependent pixels. The vp-to-px conversion ratio depends on the screen's pixel density. This unit is used for values whose unit is not specified.

vp is a virtual pixel unit, meaning it adapts according to the screen density, ensuring consistent visual effects across devices with varying screen densities.

[Font pixel (fp)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#fp10): represents font pixels that scale based on the system font size settings. By default, the font pixel size is the same as that of the virtual pixel size. That is, 1 fp = 1 vp. If users select a larger font size in the settings, the actual font size is the virtual pixel size multiplied by the scale coefficient. That is, 1 fp = 1 vp * scale.

[Percentage](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#percentage10): specifies a length in percentage, for example, **'10%'**.

[Resource](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#resource): references a resource in the component attributes.

A **Resource** object can be created using **$r** or **$rawfile**. Once an object is created, modifying attribute values of the object is prohibited.
