---
title: "How do I draw a custom animation using EGL?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-arkgraphics-2d-1
fileName: faqs-arkgraphics-2d-1
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > Graphics Development > ArkGraphics 2D"
updated: "2026-05-15 01:46:17"
---
# How do I draw a custom animation using EGL?

You are responsible for implementing custom animations, which can be rendered using OpenGL. which can be rendered using OpenGL. The core of animation implementation lies in service logic. You should identify the events that trigger animations, determine the start and end points, compute the content of each frame according to the timeline and animation curve, and then use the OpenGL interface to render the animations.

**Reference**

[Custom Rendering (XComponent)](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/napi-xcomponent-guidelines)
