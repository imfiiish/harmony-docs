---
title: "What should I do when the same OpenGL context is used in multiple threads?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-arkgraphics-2d-11
fileName: faqs-arkgraphics-2d-11
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > Graphics Development > ArkGraphics 2D"
updated: "2026-05-15 01:46:25"
---
# What should I do when the same OpenGL context is used in multiple threads?

**Symptom**

The EGL environment is initialized and the context is created in the main thread, and the rendering process is processed in an independent child thread. In this case, a black screen is displayed.

**Solution**

The OpenGL context is bound to a specific thread. Therefore, you cannot perform operations concurrently on multiple threads in the same OpenGL context.

Method 1: Place the EGL environment initialization and rendering process in the same thread.

Method 2: After the main thread initializes the EGL environment and creates the context, call **eglMakeCurrent** to unbind the context from the main thread, and then bind the context to a child thread.
