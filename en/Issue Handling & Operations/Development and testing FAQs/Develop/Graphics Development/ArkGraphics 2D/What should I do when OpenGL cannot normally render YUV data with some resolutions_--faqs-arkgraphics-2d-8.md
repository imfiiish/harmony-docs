---
title: "What should I do when OpenGL cannot normally render YUV data with some resolutions?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-arkgraphics-2d-8
fileName: faqs-arkgraphics-2d-8
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > Graphics Development > ArkGraphics 2D"
updated: "2026-05-15 01:46:22"
---
# What should I do when OpenGL cannot normally render YUV data with some resolutions?

**Symptom**

YUV data with specific resolutions (for example, 668 x 352) is distorted when rendered by OpenGL.

**Solution**

OpenGL rendering requires that the width be 16-pixel aligned and the height be 2-pixel aligned. If this requirement is not met, add the following code during rendering:

```
cpp glPixelStorei(GL_UNPACK_ALIGNMENT, 1); // Disable the texture byte alignment restriction.
```
