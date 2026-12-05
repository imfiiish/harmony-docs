---
title: "How do I use the char pointer to construct an ArrayBuffer on the native side?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-ndk-59
fileName: faqs-ndk-59
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > Application Framework Development > NDK > NDK Development"
updated: "2026-05-15 01:47:02"
---
# How do I use the char pointer to construct an ArrayBuffer on the native side?

Use **napi_create_arraybuffer**.

```
#include "CharToArrBuffer.h" 
napi_value CharToArrBuffer::TestCharBuf(napi_env env, napi_callback_info info) { 
    napi_value result = nullptr; 
    char *buf = nullptr; 
    // Create an Array buffer 
    napi_create_arraybuffer(env, 100, reinterpret_cast<void **>(&buf), &result); 
    // Assign an ArrayBuffer 
    for (int i = 0; i < 100; i++) { 
        buf[i] = i + 2; 
    } 
    return result; 
}
```
