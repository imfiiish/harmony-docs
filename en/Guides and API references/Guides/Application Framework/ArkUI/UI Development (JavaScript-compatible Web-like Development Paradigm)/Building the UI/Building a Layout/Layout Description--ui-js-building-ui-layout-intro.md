---
title: "Layout Description"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/ui-js-building-ui-layout-intro
fileName: ui-js-building-ui-layout-intro
lang: en
section: "Guides and API references > Guides > Application Framework > ArkUI > UI Development (JavaScript-compatible Web-like Development Paradigm) > Building the UI > Building a Layout"
updated: "2026-12-02 11:51:26"
---
# Layout Description

The baseline width for page design is 720 logical pixels. The display width of a page element depends on the ratio of the screen width to the baseline width.

For example, when the width of a component is 100 px, its display width is converted as follows:

On a screen with the width of 720 physical pixels, the display width is 100 physical pixels. On a screen with the width of 1440 physical pixels, the display width is 200 physical pixels.

Basic UI elements include the title, text, and image areas, each containing multiple child elements. You can add components, such as buttons, switches, and progress bars, as required. When building the layout, consider the following for each basic element:

- Size and arrangement
- Overlapping with other elements
- Alignment, padding, and margin
- Sub-elements and their positions
- Container components and their types

Decomposing elements on a page and implementing each basic element in sequence can reduce visual and logical confusion caused by multi-layer nesting, improve code readability, and facilitate subsequent page adjustment. For example, as shown below, you disassemble the page elements and elements in the comment area.

**Figure 1** Page layout decomposition

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1f/v3/MVWbfSpfSMayq5xMERSWeQ/en-us_image_0000002800269400.png?HW-CC-KV=V1&HW-CC-Date=20261205T130423Z&HW-CC-Expire=31536000000&HW-CC-Sign=71277049B9F60F9E8F4211A013D6F4FB26F065F988694A8B263628A4F751D3C6)

**Figure 2** Layout of the comment area

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b7/v3/mVLsDfLLT52ocQPm1QYPbg/en-us_image_0000002800109466.png?HW-CC-KV=V1&HW-CC-Date=20261205T130423Z&HW-CC-Expire=31536000000&HW-CC-Sign=F84101B8F48C8A625058EDFBEB89A51F2A2F0C1D97FC2D36A1312B0600210EFF)
