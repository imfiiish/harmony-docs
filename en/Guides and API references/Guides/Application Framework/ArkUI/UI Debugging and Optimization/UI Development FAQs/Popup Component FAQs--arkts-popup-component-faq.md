---
title: "Popup Component FAQs"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-popup-component-faq
fileName: arkts-popup-component-faq
lang: en
section: "Guides and API references > Guides > Application Framework > ArkUI > UI Debugging and Optimization > UI Development FAQs"
updated: "2026-12-02 11:50:53"
---
# Popup Component FAQs

This document introduces common issues with the popup component and provides references.

#### Attribute placement Not Taking Effect for BindPopup

**Symptom**

After setting the [placement](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-popup#popupoptions) attribute via [popup control](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-popup), the popup does not appear at the expected position.

**Possible Causes**

The default display area of a popup bubble is the window area outside the bound component. The framework automatically adjusts the bubble position based on the available space, rather than strictly displaying it at the **placement** position.

The popup bubble preferentially displays at the placement position. When space is insufficient, it automatically avoids obstacles according to the following strategy.

1. The default display area of a popup bubble is the window area outside the bound component, as shown in the following diagram:
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b7/v3/1xEZoVdoSxO_kRB61Qpqog/en-us_image_0000002828669367.png?HW-CC-KV=V1&HW-CC-Date=20261205T130424Z&HW-CC-Expire=31536000000&HW-CC-Sign=09D092F38F0FF563284C64C131E0A7F51EA8DD40D734E0D72B1F0B3FE88B29B1)
2. If the available space at the set position is insufficient to fully display the popup, the ArkUI framework determines whether the mirrored position of that position can display it. For example, the mirrored position of **Placement.Bottom** is **Placement.Top**, and the mirrored position of **Placement.Left** is **Placement.Right**.
3. If the space at the mirrored position is still insufficient, it switches to a position in the other axis direction, which is cross-axis fallback. For example, when neither the vertical direction (top/bottom) has enough space, it tries the horizontal direction (left/right), and vice versa.
4. If none of the surrounding spaces are sufficient to fully display the popup, the popup will, by default, obscure the bound component to display. If you do not want to obscure the bound component, this can be resolved by setting the [avoidTarget](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-popup#popupoptions) attribute to **AvoidanceMode.AVOID_AROUND_TARGET**. In this case, the popup will be compressed to avoid obscuring the bound component when the remaining space is insufficient.

**Reference Links**

- Popup Control
