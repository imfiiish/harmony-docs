---
title: "How do I trigger ArkTS callbacks in a C++ subthread since there is a restriction for the native thread to obtain env?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-ndk-25
fileName: faqs-ndk-25
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > Application Framework Development > NDK > Function Flow Runtime"
updated: "2026-05-15 01:46:48"
---
# How do I trigger ArkTS callbacks in a C++ subthread since there is a restriction for the native thread to obtain env?

Use thread-safe functions to trigger ArkTS callbacks in C++ child threads. Native threads other than the main thread cannot directly use the NAPI functions that require **napi_env** and **napi_value**. Thread-safe functions can be called in these threads and executed in the main thread. Refer to the code snippet below.

Define a thread-safe function at the native entry to calculate the sum of two numbers.

```
napi_threadsafe_function tsfn;
using namespace std;
struct CallbackData {
    napi_threadsafe_function tsfn;
    napi_async_work work;
    double result = 0;
    double data[2] = {0};
};

static void CallJsFunction(napi_env env, napi_value callBack, [[maybe_unused]] void *context, void *data) {
    CallbackData *callbackData = reinterpret_cast<CallbackData *>(data);

    napi_value callBackArgs = nullptr;
    napi_create_double(env, callbackData->result, &callBackArgs);
    napi_value callBackResult = nullptr;
    napi_call_function(env, nullptr, callBack, 1, &callBackArgs,
                       &callBackResult); // Call the callback to send the result to the ArkTS side.
}

static void Thread_Finalize_CBFunction(napi_env env, void *finalize_data, void *finalize_hint) {
    CallbackData *callbackData = reinterpret_cast<CallbackData *>(finalize_data);
    delete finalize_data;
}

static void AddFunc(void *data) {
    CallbackData *callbackData = static_cast<CallbackData *>(data); // Parse the context, and process the service (add the two numbers).
    callbackData->result = callbackData->data[0] + callbackData->data[1]; // Place the result.
    napi_call_threadsafe_function(callbackData->tsfn, data, napi_tsfn_blocking); // Call the thread-safe function.
    napi_release_threadsafe_function(callbackData->tsfn, napi_tsfn_release);
}

static napi_value AddTSFCallback(napi_env env, napi_callback_info info) {
    size_t argc = 3;
    napi_value args[3] = {nullptr};

    napi_get_cb_info(env, info, &argc, args, nullptr, nullptr);
    CallbackData *callbackData = new CallbackData();
    napi_get_value_double(env, args[0], &callbackData->data[0]);
    napi_get_value_double(env, args[1], &callbackData->data[1]);

    napi_value resourceName = nullptr;
    napi_create_string_utf8(env, "Thread_safe Function", NAPI_AUTO_LENGTH, &resourceName);

    // Create a thread-safe function object, and register and bind callback and call_js_cb.
    napi_create_threadsafe_function(env, args[2], nullptr, resourceName, 0, 1, callbackData, Thread_Finalize_CBFunction, callbackData,
                                    CallJsFunction, &callbackData->tsfn);
    thread t(AddFunc, reinterpret_cast<void *>(callbackData)); // Create a C++ subthread to process service logic.
    t.detach();
    return nullptr;
}
```

Call the API of ArkTS.

```
import testNapi from 'libentry.so';

@Entry
@Component
struct Index {
  result: number = 0;
  // ...
    .onClick(() => {
      testNapi.addTSFCallback(2, 3, (nativeResult: number) => {
        this.result = nativeResult;
      });
    })
```

**Reference**

[Thread Safety Development Using Node-API](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/use-napi-thread-safety)
