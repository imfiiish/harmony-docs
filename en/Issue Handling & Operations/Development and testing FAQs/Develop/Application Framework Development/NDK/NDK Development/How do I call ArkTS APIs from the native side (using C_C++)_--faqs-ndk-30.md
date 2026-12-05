---
title: "How do I call ArkTS APIs from the native side (using C/C++)?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-ndk-30
fileName: faqs-ndk-30
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > Application Framework Development > NDK > NDK Development"
updated: "2026-05-15 01:46:56"
---
# How do I call ArkTS APIs from the native side (using C/C++)?

1. In the **index.d.ts** file, declare the ArkTS APIs to be exposed to C/C++.

```
export const nativeCallArkTS: (a: object) => number;
```

2. Implement the **NativeCallArkTS** API in C/C++.

```
static napi_value NativeCallArkTS(napi_env env, napi_callback_info info) 
{     
    size_t argc = 1; 
    // Declaring parameter array ARG
    napi_value args[1] = { nullptr }; 
 
    // Retrieve the passed parameters and place them in the parameter array 'args'
    napi_get_cb_info(env, info, &argc, args , nullptr, nullptr); 
 
    // Create int as an input parameter for ArkTS
    napi_value argv = nullptr;     
    napi_create_int32(env, 2, &argv ); 
 
    // Call the incoming callback and return the result
    napi_value result = nullptr; 
    napi_call_function(env, nullptr, args[0], 1, &argv, &result); 
    return result; 
}
```

3. Use **nativeModule.nativeCallArkTS()** to pass in the call function from ArkTS.

entry/src/main/ets/pages/Index.ets

```
// Introduce native capabilities through import.
import nativeModule from 'libentry.so'

@Entry
@Component
struct InvokeArkTSMethod {
  @State message: string = 'Test Node-API nativeCallArkTS result: ';

  build() {
    Row() {
      Column() {
        // Call the nativeCallArkTS method, corresponding to the Native NativeCallArkTS, and call the ArkTS function in Native.
        Text(this.message)
          .fontSize(50)
          .fontWeight(FontWeight.Bold)
          .onClick(() => {
            this.message += nativeModule.nativeCallArkTS((a: number) => {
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

[Node-API Use Cases](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/napi-scenarios)
