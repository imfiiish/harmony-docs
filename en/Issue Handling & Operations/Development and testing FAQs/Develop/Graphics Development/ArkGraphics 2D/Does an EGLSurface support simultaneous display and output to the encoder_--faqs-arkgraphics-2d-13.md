---
title: "Does an EGLSurface support simultaneous display and output to the encoder?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-arkgraphics-2d-13
fileName: faqs-arkgraphics-2d-13
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > Graphics Development > ArkGraphics 2D"
updated: "2026-05-15 01:46:26"
---
# Does an EGLSurface support simultaneous display and output to the encoder?

No.

**Possible Causes**

If the same EGLSurface is used for display and output to the encoder, the buffer cannot be rotated properly. In the EGLSurface, the producer and consumer are in one-to-one mapping.

**Solution**

After OpenGL processing, simultaneous display and output to the encoder are supported. To achieve this, create two EGLSurfaces and call **eglMakeCurrent** to select the EGLSurface to be consumed each time.
