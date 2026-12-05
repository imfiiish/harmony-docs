---
title: "What should I observe when using napi_run_script_path() to execute the abc files in a package?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-ndk-65
fileName: faqs-ndk-65
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > Application Framework Development > NDK > NDK Development"
updated: "2026-05-15 01:47:02"
---
# What should I observe when using napi_run_script_path() to execute the abc files in a package?

**Question**

1. In which JS context does the abc file executed by using napi_run_script_path run? Can the JS context interact with the main thread?
2. Is a JS context created each time napi_run_script_path is executed? Is the JS context released when the execution is complete or does it always exist?
3. How do I use napi_run_script_path?

**Answer**

1. The abc file runs in the thread corresponding to the env passed in napi_run_script_path. If the file is executed by a worker thread, the worker thread can interact with the main thread.
2. Same as other files, the lifecycle of the file is controlled by the VM and is not perceived by developers.
3. The napi_run_script_path API allows three input parameters: env, the sandbox path of the abc file to run, and a return value. Path of the abc file in the package:
  Currently, only the abc file in the **rawfile** folder is accepted. The **napi_run_script_path** API directly combines the file path and the sandbox path of the current HAP **/data/storage/el1/bundle/**. For example, if the input path is **entry/resources/rawfile/main.abc**, the sandbox path of the abc file is **/data/storage/el1/bundle/entry/resources/rawfile/main.abc**. If this API is used, the abc file can be placed only in the **rawfile** folder. If the sandbox path is used, the subsequent program problem is not an API problem.

Due to the limitations of this API, you are advised to use JSVM to run JS code. For details, see [JSVM-API Overview](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/jsvm-introduction).
