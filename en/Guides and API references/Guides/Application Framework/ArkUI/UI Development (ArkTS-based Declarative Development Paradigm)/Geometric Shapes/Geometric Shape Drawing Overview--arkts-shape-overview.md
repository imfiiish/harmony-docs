---
title: "Geometric Shape Drawing Overview"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-shape-overview
fileName: arkts-shape-overview
lang: en
section: "Guides and API references > Guides > Application Framework > ArkUI > UI Development (ArkTS-based Declarative Development Paradigm) > Geometric Shapes"
updated: "2026-12-02 11:50:11"
---
# Geometric Shape Drawing Overview

There are two methods for drawing geometric shapes: (1) by directly drawing them using the [Shape](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-drawing-components-shape) component; (2) by clipping a component into a geometric shape using the shape clipping attribute [clipShape](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-sharp-clipping#clipshape12).

#### When to Use

| Method | Use Case |
| --- | --- |
| [Drawing geometric shapes (Shape)](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-geometric-shape-drawing) | Create components of a specified shape and draw geometric graphics directly on the page. |
| [Shape clipping (clipShape)](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-clip-shape) | Clip a component into a specified geometric shape. |

#### Constraints

- For the **Shape** component: You can use the [Shape](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-drawing-components-shape) component as a parent container to achieve SVG-like effects, or use its various child components independently for drawing.
- For the **clipShape** attribute: Clipping does not prevent the clipped area from responding to bound gesture events.
