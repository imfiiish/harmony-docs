---
title: "What should I do when the error code 'EGL_BAD_ALLOC' is reported during the call of the eglSwapBuffers API?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-arkgraphics-2d-10
fileName: faqs-arkgraphics-2d-10
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > Graphics Development > ArkGraphics 2D"
updated: "2026-05-15 01:46:24"
---
# What should I do when the error code "EGL_BAD_ALLOC" is reported during the call of the eglSwapBuffers API?

The encoder obtains the NativeWindow through **OH_VideoEncoder_GetSurface(encoder_, &NativeWindow)** and uses the NativeWindow to create an EGL surface of the encoder to receive texture data from OpenGL. If **OH_NativeWindow_NativeWindowHandleOpt(nativeWindow, SET_BUFFER_GEOMETRY, height, width)** is not called to set the buffer size, the error code is reported during the call of the **eglSwapBuffers** API.
