---
title: "How do I invoke a function transferred from ArkTS in a C++ subthread?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-ndk-26
fileName: faqs-ndk-26
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > Application Framework Development > NDK > Function Flow Runtime"
updated: "2026-05-15 01:46:48"
---
# How do I invoke a function transferred from ArkTS in a C++ subthread?

1. In the index.d.ts file, declare the ArkTS API.
  ```
  export const nativeCallArkTS: (a: object) => number;
  ```
2. Implement the NativeCallArkTS interface on the native side.
  ```
  static napi_value NativeCallArkTS(napi_env env, napi_callback_info info) 
  {     
      size_t argc = 1; 
      // Declare parameter array 
      napi_value args[1] = {nullptr}; 
   
      // Retrieve the incoming parameters and sequentially place them into the parameter array 
      napi_get_cb_info(env, info, &argc, args , nullptr, nullptr); 
   
      // Create an int as a parameter for ArkTS
      napi_value argv = nullptr;     
      napi_create_int32(env, 2, &argv ); 
   
      // Call the incoming callback and return its result
      napi_value result = nullptr; 
      napi_call_function(env, nullptr, args[0], 1, &argv, &result); 
      return result; 
  }
  ```
3. On the ArkTS side, use nativeModule.nativeCallArkTS() to pass the callback function.
  ```
  // entry/src/main/ets/pages/Index.ets
  // Introduce native capabilities through import.
  import nativeModule from 'libentry.so'
  
  @Entry
  @Component
  struct Index {
    @State message: string = 'Test Node-API nativeCallArkTS result: ';
    build() {
      Row() {
        Column() {
          // Call the nativeCallArkTS method, corresponding to the Native NativeCallArkTS, and call the ArkTS function in Native.
          Text(this.message)
            .fontSize(50)
            .fontWeight(FontWeight.Bold)
            .onClick(() => {
              this.message += nativeModule.nativeCallArkTS((a: number)=> {
                return a * 2;
              });
            })
        }
        .width('100%')
      }
      .height('100%')
    }
  }
  ```

**Reference**

[Implementing Native APIs](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/use-napi-process#implementing-native-apis)
