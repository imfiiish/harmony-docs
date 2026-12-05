---
title: "How do I reference the object created by napi_create_buffer in ArkTS?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-ndk-58
fileName: faqs-ndk-58
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > Application Framework Development > NDK > NDK Development"
updated: "2026-05-15 01:47:01"
---
# How do I reference the object created by **napi_create_buffer** in ArkTS?

**Question**

How do I use **napi_create_buffer** and pass the object created between ArkTS and native?

**Answer**

1. Create a buffer instance and write data on the native side.
  ```
  #include "CreateBuffer.h"
  napi_value CreateBuffer::TestBuffer(napi_env env, napi_callback_info) {
      size_t length = 100;
      char *data = nullptr;
      napi_value result = nullptr;
      napi_create_buffer(env, length, reinterpret_cast<void **>(&data), &result);
  
  
      char buf[50] = {0};
      for (int i = 0; i < 50; i++) {
          buf[i] = i + 2;
      }
      napi_create_buffer_copy(env, 50, buf, reinterpret_cast<void **>(&data), &result);
      return result;
  }
  ```
2. Declare the APIs in the index.d.ts file.
  ```
  export const testBuffer: () => ArrayBuffer;
  ```
3. Obtains the buffer information on the ArkTS side.
  ```
  import testNapi from 'libentry.so';
  
  
  @Entry
  @Component
  struct Index {
    @State message: string = 'Hello World';
  
  
    build() {
      Row() {
        Column() {
          Text(this.message)
            .fontSize(50)
            .fontWeight(FontWeight.Bold)
            .onClick(() => {
              let arr = testNapi.testBuffer();
              let result = new Uint8Array(arr);
              for (let index = 0; index < result.byteLength; index++) {
                console.info(`res[${index}] = ${result[index]}`)
              }
            })
        }
        .width('100%')
      }
      .height('100%')
    }
  }
  ```
