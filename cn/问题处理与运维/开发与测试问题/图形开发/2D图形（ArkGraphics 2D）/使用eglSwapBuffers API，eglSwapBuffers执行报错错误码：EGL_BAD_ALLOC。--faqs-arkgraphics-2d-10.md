---
title: "使用eglSwapBuffers API，eglSwapBuffers执行报错错误码：EGL_BAD_ALLOC。"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-arkgraphics-2d-10
fileName: faqs-arkgraphics-2d-10
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 图形开发 > 2D图形（ArkGraphics 2D）"
updated: "2026-10-27 03:02:15"
---
# 使用eglSwapBuffers API，eglSwapBuffers执行报错错误码：EGL_BAD_ALLOC。

编码器通过 OH_VideoEncoder_GetSurface(encoder_, &NativeWindow) 获取 NativeWindow，使用该 NativeWindow 创建 Encoder 的 EGLSurface 来接收 OpenGL 的纹理数据。若未调用 OH_NativeWindow_NativeWindowHandleOpt(nativeWindow, SET_BUFFER_GEOMETRY, height, width) 设置 buffer 大小，在调用 eglSwapBuffers API 时会报错。
