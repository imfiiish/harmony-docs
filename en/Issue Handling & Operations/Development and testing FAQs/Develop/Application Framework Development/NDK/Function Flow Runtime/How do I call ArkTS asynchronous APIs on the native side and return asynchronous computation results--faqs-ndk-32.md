---
title: "How do I call ArkTS asynchronous APIs on the native side and return asynchronous computation results to the native side?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-ndk-32
fileName: faqs-ndk-32
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > Application Framework Development > NDK > Function Flow Runtime"
updated: "2026-05-15 01:46:49"
---
# How do I call ArkTS asynchronous APIs on the native side and return asynchronous computation results to the native side?

Use the Promise object of ArkTS.

- Implementation on the ArkTS side:
  1. When calling a native API, pass a callback. In the callback, construct a Promise object.
  2. Implement asynchronous operations in the callback parameter of the Promise constructor, and call the resolve or reject method based on the operation result to transit the state of the Promise object.
- Implementation on the native side:
  1. Define a callback method for the then property of the Promise object to process the asynchronous computation result on the ArkTS side.
  2. Define a catch method of the Promise object to process exceptions in asynchronous computation on ArkTS.
  3. Use napi_call_function to execute the callback transferred from ArkTS to obtain a Promise object.
  4. Use napi_get_named_property to obtain the then and catch properties in the Promise object.
  5. Use napi_create_function to convert the defined C++ callback methods of the then and catch properties into ArkTS function objects.
  6. Use napi_call_function to execute the ArkTS function objects corresponding to the then and catch properties to process the asynchronous computation result and exception information. It is similar to calling promise.then(() => {}) and promise.catch(() => {}) on the ArkTS side.

Refer to the code snippet below.

(1) Implementation on the ArkTS side

```
// ...
import testNapi from 'libentry.so';

@Entry
@Component
struct Index {
  build() {
    Row() {
      Column() {
        Text('testPromise')
          // ...
          .onClick(() => {
            hilog.info(0x0000, 'testTag-ArkTS', 'Before calling the native interface.');
            // Call the Native interface and return the call information
            testNapi.testPromise(() => {
              // Callback is used to create ArkTS side Promise objects
              return new Promise((resolve: Function, reject: Function) => {
                // Simulate ArkTS side asynchronous method through setTimeout interface
                // Scenario: After 2 seconds, trigger the setTimeout timer callback to generate a random number randomNumber. By judging the size of the random number, it is used to trigger different states of the promise object, and then perform different callback processing
                setTimeout(()=>{
                  const randomNumber: number = 100 * Math.random();
                  if (randomNumber > 50) {
                    // If randomNumber is greater than 50, call the resolve method to transition the state of the Promise object to the fulfilled state, and pass the random number to the Native side as a callback parameter for the then method
                    resolve(randomNumber);
                  } else {
                    // If randomNumber is less than/equal to 50, call the reject method to transfer the state of the Promise object to the rejected state, and pass the exception information to the Native side as the callback parameter of the catch method
                    reject('The random number is less than 50, so the promise object is rejected.')
                  }
                }, 2000);
              })
            }
            )
            hilog.info(0x0000, 'testTag-ArkTS', 'After the native interface is called.');
          })
      }
      .width('100%')
    }
    .height('100%')
  }
}
```

(2) Implementation on the native side

```
#include "napi/native_api.h" 
#include "hilog/log.h" 
 
// Define callback methods for the then property of Promise objects 
// The callback method of the then attribute can have no return value 
// In the following text, it is necessary to create an ArkTS function object through napi_make_function, so set the return value to napi_value and return nullptr at the end of the function
napi_value ThenCallBack(napi_env env, napi_callback_info info) { 
    size_t argc = 1; 
    napi_value args[1] = {nullptr}; 
    napi_get_cb_info(env, info, &argc, args, nullptr, nullptr); 
    int32_t asyncResult = 0; // ArkTS side asynchronous method calculation results 
    napi_get_value_int32(env, args[0], &asyncResult); 
    OH_LOG_Print(LOG_APP, LOG_INFO, 0xFF00, "testTag-Native", "ArkTS Async Method Calculation Success, Result: %{public}d", 
                 asyncResult); 
    return nullptr; 
} 
// Define callback methods for catch properties of Promise objects 
// The callback method of the catch property can have no return value 
// In the following text, it is necessary to create an ArkTS function object through napi_make_function, so set the return value to napi_value and return nullptr at the end of the function 
napi_value CatchCallBack(napi_env env, napi_callback_info info) { 
    size_t argc = 1; 
    napi_value args[1] = {nullptr}; 
    napi_get_cb_info(env, info, &argc, args, nullptr, nullptr); 
    size_t strLen = 0; 
    napi_get_value_string_utf8(env, args[0], nullptr, 0, &strLen);            // Get string length to strLen 
    char *strBuffer = new char[strLen + 1];                                   // Allocate a char array of appropriate size 
    napi_get_value_string_utf8(env, args[0], strBuffer, strLen + 1, &strLen); // Get a string representing the information about the abnormal calculation of the ArkTS side asynchronous method
    OH_LOG_Print(LOG_APP, LOG_INFO, 0xFF00, "testTag-Native", 
                 "ArkTS Async Method Calculation Exception: %{public}s", strBuffer); 
    return nullptr; 
} 
static napi_value TestPromise(napi_env env, napi_callback_info info) { 
    size_t argc = 1; 
    napi_value args[1] = {nullptr}; 
    napi_get_cb_info(env, info, &argc, args, nullptr, nullptr); // Analyze the callback passed by ArkTS side 
 
    napi_value arktsPromise = nullptr; 
    // Execute callback through napi_call_function to return the promise object created by ArkTS side
    napi_call_function(env, nullptr, args[0], 0, nullptr, &arktsPromise); 
 
    // Get the then property of the promise object, whose callback method is used to handle the asynchronous calculation results on the ArkTS side
    napi_value thenProperty = nullptr; 
    napi_get_named_property(env, arktsPromise, "then", &thenProperty); 
    // Convert the then property callback method defined in the C++language into an ArkTS function object, which is a napi_value type value
    napi_value thenCallback = nullptr; 
    napi_create_function(env, "thenCallback", NAPI_AUTO_LENGTH, ThenCallBack, nullptr, &thenCallback); 
 
    // Get the catch property of the promise object, whose callback method is used to handle information about ArkTS side asynchronous computation exceptions 
    napi_value catchProperty = nullptr; 
    napi_get_named_property(env, arktsPromise, "catch", &catchProperty); 
    // Convert the catch property callback method defined in the C++language into an ArkTS function object, i.e. a napi_value type value
    napi_value catchCallback = nullptr; 
    napi_create_function(env, "catchCallback", NAPI_AUTO_LENGTH, CatchCallBack, nullptr, &catchCallback); 
     
    // Execute the callback of the then attribute through napi_call_function, similar to calling promise. then()=>{} on the ArkTS side
    napi_call_function(env, arktsPromise, thenProperty, 1, &thenCallback, nullptr); 
    // Execute a callback for the catch property through napi_call_function, similar to calling promise. catch (()=>{}) on the ArkTS side
    napi_call_function(env, arktsPromise, catchProperty, 1, &catchCallback, nullptr); 
    return nullptr; 
}
```

The run result is similar to the following:

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/75/v3/esttOtfQTLWcODBtGecC3A/en-us_image_0000002194158996.png?HW-CC-KV=V1&HW-CC-Date=20261205T130707Z&HW-CC-Expire=31536000000&HW-CC-Sign=10CF51E191D989785DCA4EF5E40379E0880BA2EACB8FE9A0303B3729A790F27A)

- Result (1): After ArkTS calls the native API, the native side is not blocked but directly returns the result.
- Result (2): After ArkTS calls the native API, there is a 2-second waiting period (asynchronous computing). If the random number generated in the asynchronous operation is less than or equal to 50, the reject method of the Promise object is used to transfer the exception information to the native side, and the callback of catch is used to display the exception information.
- Result (3): After ArkTS calls the native API, there is a 2-second waiting period (asynchronous computing). If the random number generated in the asynchronous operation is greater than 50, the resolve method of the Promise object is used to transfer the random number to the native side, and the callback of then is used to display the result.
