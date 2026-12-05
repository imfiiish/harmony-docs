---
title: "How do I encapsulate native functions into a class and export the class to ArkTS for use?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-ndk-15
fileName: faqs-ndk-15
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > Application Framework Development > NDK > NDK Development"
updated: "2026-05-15 01:46:52"
---
# How do I encapsulate native functions into a class and export the class to ArkTS for use?

**Question**

There is a C++ library that provides class methods, which are functions defined within a class and bound to the class itself rather than to instances of the class. Can native functions be encapsulated in a class for ArkTS to call?

**Answer**

To enable the native functions to be called via the class, do as follows:

Sample code:

1. Encapsulate the native functions in a class.
  ```
  #include "napi/native_api.h" 
  #include <string> 
   
  static napi_value Sub(napi_env env, napi_callback_info info) { 
      size_t requireArgc = 2; 
      size_t argc = 2; 
      napi_value args[2] = {nullptr}; 
      napi_get_cb_info(env, info, &argc, args, nullptr, nullptr); 
      napi_valuetype valuetype0; 
      napi_typeof(env, args[0], &valuetype0); 
      napi_valuetype valuetype1; 
      napi_typeof(env, args[1], &valuetype1); 
      double value0; 
      napi_get_value_double(env, args[0], &value0); 
      double value1; 
      napi_get_value_double(env, args[1], &value1); 
      napi_value sub; 
      napi_create_double(env, value0 - value1, &sub); 
      return sub; 
  } 
  static napi_value Sum(napi_env env, napi_callback_info info) { 
      size_t requireArgc = 2; 
      size_t argc = 2; 
      napi_value args[2] = {nullptr}; 
      napi_get_cb_info(env, info, &argc, args, nullptr, nullptr); 
      napi_valuetype valuetype0; 
      napi_typeof(env, args[0], &valuetype0); 
      napi_valuetype valuetype1; 
      napi_typeof(env, args[1], &valuetype1); 
      double value0; 
      napi_get_value_double(env, args[0], &value0); 
      double value1; 
      napi_get_value_double(env, args[1], &value1); 
      napi_value sum; 
      napi_create_double(env, value0 + value1, &sum); 
      return sum; 
  } 
  napi_value Constructor(napi_env env, napi_callback_info info) { return nullptr; } 
  EXTERN_C_START 
  static napi_value Init(napi_env env, napi_value exports) { 
      std::string class_name = "TestEntryA"; 
      napi_property_descriptor desc[] = {{"sub", nullptr, Sub, nullptr, nullptr, nullptr, napi_static, nullptr}, 
                                         {"sum", nullptr, Sum, nullptr, nullptr, nullptr, napi_static, nullptr}}; 
      napi_value defined_class = nullptr; 
      napi_define_class(env, class_name.c_str(), class_name.length(), Constructor, nullptr, 2, desc, &defined_class); 
      const napi_property_descriptor exports_desc[] = { 
          {class_name.c_str(), nullptr, nullptr, nullptr, nullptr, defined_class, napi_default, nullptr}, 
      }; 
      napi_define_properties(env, exports, 2, exports_desc); 
      return exports; 
  } 
  EXTERN_C_END
  ```
2. Export the class and its functions in the Index.d.ts file.
  ```
  export declare class TestEntryA {
    static sub (a: number, b: number) : number;
    static sum (a: number, b: number) : number;
  }
  ```
3. Call the functions via the class from ArkTS.
  ```
  import { TestEntryA } from 'libfuncencapsulation.so';
  
  @Entry
  @Component
  struct Index {
    @State message: string = 'Function Encapsulation';
  
    build() {
      Row() {
        Column() {
          Text(this.message)
            .fontSize(50)
            .fontWeight(FontWeight.Bold)
            .onClick(() => {
              console.info(`Test NAPI 2 + 3 = ${TestEntryA.sum(2, 3)}`);
              console.info(`Test NAPI 2 - 3 = ${TestEntryA.sub(2, 3)}`);
            })
        }
        .width('100%')
      }
      .height('100%')
    }
  }
  ```
