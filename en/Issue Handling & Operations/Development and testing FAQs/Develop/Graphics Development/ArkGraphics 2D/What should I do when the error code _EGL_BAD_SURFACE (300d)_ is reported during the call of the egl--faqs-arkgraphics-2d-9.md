---
title: "What should I do when the error code 'EGL_BAD_SURFACE (300d)' is reported during the call of the eglSwapBuffers API? The log information 'QEGLPlatformContext: eglSwapBuffers failed: 300d' is displayed."
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-arkgraphics-2d-9
fileName: faqs-arkgraphics-2d-9
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > Graphics Development > ArkGraphics 2D"
updated: "2026-05-15 01:46:23"
---
# What should I do when the error code "EGL_BAD_SURFACE (300d)" is reported during the call of the eglSwapBuffers API? The log information "QEGLPlatformContext: eglSwapBuffers failed: 300d" is displayed.

The error code EGL_BAD_SURFACE is reported when the surface is not an EGL surface. Check the settings of **eglCreateWindowSurface**, **eglCreatePixmapSurface**, and **eglCreatePbufferSurface**.
