---
title: "Are EGL operations supported in multithreaded scenarios? How do I operate a buffer to draw a graphic in multithreaded scenarios?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-arkgraphics-2d-6
fileName: faqs-arkgraphics-2d-6
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > Graphics Development > ArkGraphics 2D"
updated: "2026-05-15 01:46:20"
---
# Are EGL operations supported in multithreaded scenarios? How do I operate a buffer to draw a graphic in multithreaded scenarios?

- EGL operations are supported in multithreaded scenarios. You can generate a texture through each thread, and then combine the textures into a buffer.
- The shared context can be used. In addition, the drawing operation can be implemented through OpenGL.
- The code for creating a shared context is as follows:
  ```
  void CreateShareEglContext() 
  {
    if (renderContext == nullptr) { // RenderContext is the main thread context 
      RS_LOGE("renderContext_ is nullptr");
      return;
    }
    eglShareContext = renderContext->CreateShareContext(); // Create share context 
    if (eglShareContext == EGL_NO_CONTEXT) {
      RS_LOGE("eglShareContext is EGL_NO_CONTEXT");
      return;
    }
    if (!eglMakeCurrent(renderContext->GetEGLDisplay(), EGL_NO_SURFACE, EGL_NO_SURFACE, eglShareContext)) {
      RS_LOGE("eglMakeCurrent failed");
      return;
    }
  }
  ```
