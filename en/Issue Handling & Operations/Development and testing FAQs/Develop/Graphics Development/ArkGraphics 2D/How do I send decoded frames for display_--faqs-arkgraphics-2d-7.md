---
title: "How do I send decoded frames for display?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-arkgraphics-2d-7
fileName: faqs-arkgraphics-2d-7
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > Graphics Development > ArkGraphics 2D"
updated: "2026-05-15 01:46:21"
---
# How do I send decoded frames for display?

Method 1: Use the [NativeImage](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/native-image-guidelines) and [XComponent surface](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/video-decoding#surface-mode) modes. The steps are as follows:

1. Bind the NativeWindow corresponding to NativeImage to the decoder (surface mode).
2. Obtain the texture output by the decoder.
3. Write the texture to the surface of the XComponent through OpenGL for display.

Method 2: Use the buffer mode plus **XComponent** surface mode. The buffer output by the decoder is written to the surface of the **XComponent** through OpenGL for display.
