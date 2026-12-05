---
title: "Introduction to Text Development"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/text-overview
fileName: text-overview
lang: en
section: "Guides and API references > Guides > Graphics > ArkGraphics 2D > Text"
updated: "2026-12-02 11:47:07"
---
# Introduction to Text Development

During application development and layout, you need to typeset, measure, draw, and display text elements and content. The font engine framework provides a series of APIs for text layout and font management.

#### Capabilities

**Figure 1** Font engine capabilities

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d9/v3/-J79omjnTHKL7dX8nP04gw/en-us_image_0000002800110162.png?HW-CC-KV=V1&HW-CC-Date=20261205T130452Z&HW-CC-Expire=31536000000&HW-CC-Sign=15E6AD8E5762B31B4FEC1BE71F71A4EF1A395AB577D3D56BBC2882BB8360B681)

The font engine framework supports shaping, typography, measurement, drawing, and display of text elements such as text, emoji, and placeholder in applications.

You can implement font engine capabilities either in ArkTS or C/C++.

The text-related capabilities are described as follows:

- **Font management**: registers and uses various font resources to draw and display texts, including theme fonts, custom fonts, and system fonts.
- **Font style**: sets the text styles prior to typography for a better display effect. It allows you to set the paragraph style, such as line breaks, text alignment, and line height, and to set the text style, like color, size, thickness, and decoration.
- **Typography**: shapes, arranges, and layouts the text based on the text styles and content.
- **Text measurement**: accurately measures the text for a proper layout. It supports the measurement of various complex text styles. You can obtain the metrics of the text, such as the length, height, and number of lines of a text paragraph, whether the text is truncated, and the height, width, and number of characters in each line of text.
- **Text drawing**: draws text based on the specified start coordinates or path, and supports underlines, overlines, and strikethroughs.

#### Workflow

The following figure shows the workflow of text drawing and measurement. Use the corresponding capability APIs on the ArkTS and Native sides.

**Figure 2** Workflow of text measurement and drawing

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b8/v3/MXZaMpINQRyjj8s4dAQZ0g/en-us_image_0000002828550061.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T130452Z&HW-CC-Expire=31536000000&HW-CC-Sign=ABACF3C38B06FBA80BFCB88085B640610B27589631715BEF40018396B73E5C4D)
