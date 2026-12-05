---
title: "How do I proactively disable CPU access to window buffers to reduce power consumption?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-arkgraphics-2d-14
fileName: faqs-arkgraphics-2d-14
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > Graphics Development > ArkGraphics 2D"
updated: "2026-05-15 01:46:27"
---
# How do I proactively disable CPU access to window buffers to reduce power consumption?

By default, window buffers use CPU access for compatibility reasons. However, GPU access to window buffers is more energy-efficient, and relying on CPU access can lead to higher power consumption. If your application does not need CPU access, you can manually disable it to enhance the application's energy efficiency.

**Symptom**

A self-drawing application uses CPU access by default when producing buffer content. This approach results in lower efficiency and higher performance overhead due to the inefficiency of CPU access.

**Solution**

If you ensure that the application does not need to use the CPU to access window buffer data, you can disable CPU access when the application first obtains the window handle (OnSurfaceCreatedCB). This allows the hardware platform to select the most efficient image format, thereby improving energy efficiency and reducing power consumption.

When the application obtains the window handle (OnSurfaceCreatedCB) for the first time, call the **OH_NativeWindow_NativeWindowHandleOpt(…, SET_USAGE, …)** method to set the value of **USAGE** in the buffer. This disables CPU access, and the system will use a more efficient method (such as GPU access) to access the buffer. Refer to the code snippet below.

```
void OnSurfaceCreatedCB(OH_NativeXComponent *component, void *window) {    
    uint64_t usage = 0;
    int32_t ret = OH_NativeWindow_NativeWindowHandleOpt((OHNativeWindow*)window, GET_USAGE, &usage);
    usage &= ~NATIVEBUFFER_USAGE_CPU_READ;
    int32_t ret2 = OH_NativeWindow_NativeWindowHandleOpt((OHNativeWindow*)window, SET_USAGE, usage);
}
```

For high-load scenarios, such as large games, disabling CPU access can improve energy efficiency by about 30%.
