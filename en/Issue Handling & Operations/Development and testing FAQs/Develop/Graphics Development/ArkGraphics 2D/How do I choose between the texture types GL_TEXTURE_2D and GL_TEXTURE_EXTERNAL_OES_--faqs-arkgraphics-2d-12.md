---
title: "How do I choose between the texture types GL_TEXTURE_2D and GL_TEXTURE_EXTERNAL_OES?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-arkgraphics-2d-12
fileName: faqs-arkgraphics-2d-12
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > Graphics Development > ArkGraphics 2D"
updated: "2026-05-15 01:46:26"
---
# How do I choose between the texture types GL_TEXTURE_2D and GL_TEXTURE_EXTERNAL_OES?

**Symptom**

During the process of reading videos in Albums, demultiplexing, decoding, and OpenGL processing, the decoded data is received by the corresponding producer NativeWindow in NativeImage, which is bound to the OpenGL texture. However, the test result shows that the decoded content is not updated to the OpenGL texture, which means that the OpenGL texture data is not obtained.

**Possible Causes**

The differences between the use scenarios of the GL_TEXTURE_2D and GL_TEXTURE_EXTERNAL_OES texture types are as follows:

- GL_TEXTURE_2D textures are applicable to most scenarios and used to display static maps, render 2D graphics, and perform image processing.
- GL_TEXTURE_EXTERNAL_OES textures are used to process external images or real-time video streams. Data received from BufferQueue can be used to render texture polygons, improving video processing efficiency and rendering performance. For example, if you need to read frames from a camera or an external video source, select this texture type.

**Solution**

The OpenGL ES texture associated with NativeImage is bound to **GL_TEXTURE_EXTERNAL_OES**. Therefore, When creating an OH_NativeImage object and associating it with OpenGL, select the texture type **GL_TEXTURE_EXTERNAL_OES** instead of **GL_TEXTURE_2D**.
