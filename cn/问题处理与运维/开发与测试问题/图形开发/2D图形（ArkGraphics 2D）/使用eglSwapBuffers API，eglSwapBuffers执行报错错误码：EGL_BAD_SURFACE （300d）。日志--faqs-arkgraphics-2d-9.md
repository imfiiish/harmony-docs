---
title: "使用eglSwapBuffers API，eglSwapBuffers执行报错错误码：EGL_BAD_SURFACE （300d）。日志显示：QEGLPlatformContext: eglSwapBuffers failed: 300d。"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-arkgraphics-2d-9
fileName: faqs-arkgraphics-2d-9
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 图形开发 > 2D图形（ArkGraphics 2D）"
updated: "2026-10-27 03:02:15"
---
# 使用eglSwapBuffers API，eglSwapBuffers执行报错错误码：EGL_BAD_SURFACE （300d）。日志显示：QEGLPlatformContext: eglSwapBuffers failed: 300d。

如果surface不是EGL绘图表面，系统会返回EGL_BAD_SURFACE错误。建议检查eglCreateWindowSurface、eglCreatePixmapSurface和eglCreatePbufferSurface的参数设置。
