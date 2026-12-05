---
title: "NapiScope API Not Enabled Or Paired"
source: https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-napiscope-api-not-enabled-or-paired
fileName: ide-napiscope-api-not-enabled-or-paired
lang: en
section: "Tools > Development tool > DevEco Studio (Windows/macOS Edition) > Coding and Debugging > Writing Code > Code Check > Code Scanner Check Rules > CPP Code Check Rules"
updated: "2026-12-03 06:51:58"
---
# NapiScope API Not Enabled Or Paired

In asynchronous execution functions, the **napi_value** objects must be managed using **napi_handle_scope**. That is, add **napi_open_handle_scope** before using **napi_value** and add **napi_close_handle_scope** after using **napi_value**. Otherwise, the **napi_value** objects cannot be reclaimed, causing memory leaks.

#### Rule Configuration

```
// rules.json

{
  "rules": {
     "cpp": {
       "ResourceLeak": [
         {
           "ruleId": "NapiScope API Not Enabled Or Paired",
           "severity": "error",
           "skip": false
         }
       ]
     }
   }
}
```

#### Example of Correct Code

```
// Positive example

#include "napi/native_api.h"
#include <uv.h>

struct CallbackContext {
    napi_env env = nullptr;
    napi_ref callbackRef = nullptr;
    int retData = 0;
};

// This function is passed to the uv_queue_work API and will be executed asynchronously.
void AfterWorkCallback(uv_work_t *workReq, int status) {
    CallbackContext *context = (CallbackContext *)workReq->data;
    napi_handle_scope scope;
    napi_value retArg;

    // Properly manage napi_value.
    napi_open_handle_scope(context->env, &scope);
    napi_create_int32(context->env, 10, &retArg);
    napi_close_handle_scope(context->env, scope);
}
// ...
```

#### Example of Incorrect Code

```
// Negative example

#include "napi/native_api.h"
#include <uv.h>
struct CallbackContext {
    napi_env env = nullptr;
    napi_ref callbackRef = nullptr;
    int retData = 0;
};
void WorkCallback(uv_work_t *workReq) {
    CallbackContext *context = (CallbackContext *)workReq->data;
    if (context != nullptr) {
        context->retData++;
    }
}
// This function is passed to the uv_queue_work API and will be executed asynchronously.
void AfterWorkCallback(uv_work_t *workReq, int status) {
    CallbackContext *context = (CallbackContext *)workReq->data;
    napi_handle_scope scope;
    napi_value retArg;
    // Create an napi_value object named retArg.
    napi_create_int32(context->env, 10, &retArg);
    // retArg is not managed by napi_handle_scope, resulting in a memory leak.
}
void CallbackUvWork(CallbackContext *context) {
    if (context == nullptr) {
        return;
    }
    uv_loop_s *loop = nullptr;
    napi_get_uv_event_loop(context->env, &loop);
    uv_work_t *workReq = new uv_work_t;
    if (workReq == nullptr) {
        if (context != nullptr) {
            napi_delete_reference(context->env, context->callbackRef);
            delete context;
            context = nullptr;
        }
        return;
    }
    workReq->data = (void *)context;
    // uv_queue_work is an asynchronous execution API. The passed AfterWorkCallback function will be executed asynchronously.
    uv_queue_work(loop, workReq, WorkCallback, AfterWorkCallback);
}
```

For details about how to configure Code Scanner check rules, see [Using codescanner](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-command-line-codescanner).
