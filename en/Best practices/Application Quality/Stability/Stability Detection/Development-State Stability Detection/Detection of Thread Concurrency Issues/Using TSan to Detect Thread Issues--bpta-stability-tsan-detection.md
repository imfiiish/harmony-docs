---
title: "Using TSan to Detect Thread Issues"
source: https://developer.huawei.com/consumer/en/doc/doccenter-app-quality/bpta-stability-tsan-detection
fileName: bpta-stability-tsan-detection
lang: en
section: "Best practices > Application Quality > Stability  > Stability Detection > Development-State Stability Detection > Detection of Thread Concurrency Issues"
updated: "2026-11-23 13:53:41"
---
# Using TSan to Detect Thread Issues

#### Technical Overview

ThreadSanitizer (TSan) is a powerful tool for detecting data races. It consists of a compiler instrumentation module and a runtime library. Enabling TSan introduces significant overhead, slowing down performance by 5 to 15 times and increasing memory usage by 5 to 10 times.

Enabling TSan involves two phases: instrumentation (where code instrumentation is completed) and runtime (where race detection and report generation occur).

#### Key Features

#### Use Cases

TSan provides the following detections:

- Data race detection: Data races occur when two or more threads access the same memory location simultaneously without proper synchronization, with at least one of the threads writing. Data races are one of the main causes of unpredictable behavior in multi-threaded programs.

- Lock error detection: In addition to data races, TSan can detect lock-related errors:
  - Deadlock: Two or more threads are waiting for each other to release a lock, preventing the program from continuing execution.
  - Double unlock: A thread attempts to unlock a lock that has already been unlocked.
  - Unlock without holding a lock: A thread attempts to unlock a lock that it does not hold.

- Condition variable error detection: Condition variables are used for communication and synchronization between threads. Common errors include:
  - Waiting without holding lock: A thread calls wait without holding the associated lock.
  - Signaling without holding lock: A thread calls signal or broadcast without holding the associated lock.

Common TSan exception types include data race, heap-use-after-free and signal handler spoils errno. For details, see [TSan Exception Detection Types](#section1180812915516).

#### Error Reports

When TSan detects an error, it generates a detailed report, including:

- Error type: for example, data race and deadlock.
- Memory address: involved memory address.
- Thread information: thread ID and stack trace of the thread creation involved.
- Source code location: source code location and stack trace for each memory access.
- Context information: access type (read/write) and access size.

#### Constraints

- TSan is only available for API version 12 and later versions.
- ASan, TSan, UBSan, HWASan, and GWP-ASan cannot be enabled simultaneously; only one of these sanitizers can be active at a time.
- Enabling TSan could lead to significant virtual memory allocation, which potentially impacts other memory-intensive features, such as GPU-based graphics rendering.
- TSan does not support static linking with the libc or libc++ libraries.

#### Enabling TSan

You can enable TSan in either of the following ways: Each method covers both DevEco Studio and pipeline scenarios.

#### Method 1

**DevEco Studio Scenario**

1. Choose Run > Edit Configurations > Diagnostics and select Thread Sanitizer.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e7/v3/0fjtWlztSDa5YgKKXNpASQ/en-us_image_0000002795565528.png?HW-CC-KV=V1&HW-CC-Date=20261205T130730Z&HW-CC-Expire=31536000000&HW-CC-Sign=5A48D5401AEA66634742E682A6C6E7F98B32E9A71D3C4DA9874AD6BACF2C0421)
2. If a local library is referenced, set arguments to -DOHOS_ENABLE_TSAN=ON in the build-profile.json5 file of the library module. This allows the .so file to be compiled in TSan mode.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/bb/v3/DIARrL2PQdmd3zRO6aNcXw/en-us_image_0000002824005553.png?HW-CC-KV=V1&HW-CC-Date=20261205T130730Z&HW-CC-Expire=31536000000&HW-CC-Sign=6454C8B649CB21125887F21D5D2A89D4CF2CE1AA209710895A7728136179E614)

**Pipeline Scenario**

Add **ohos-debug-tsan=true** to the end of the hvigorw command and run the command. For details about other options, see [Using hvigorw](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-hvigor-commandline).

```
hvigorw [taskNames...] ohos-debug-tsan=true  <options>
```

If a local library is referenced, set **arguments** to **-DOHOS_ENABLE_TSAN=ON** in the **build-profile.json5** file of the library module. This allows the .so file to be compiled in TSan mode.

#### Method 2

**DevEco Studio Scenario**

1. In the AppScope/app.json5 file of the project, add the TSan configuration.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7c/v3/xQUDwSnqQYGsX7jwqOriqQ/en-us_image_0000002823965573.png?HW-CC-KV=V1&HW-CC-Date=20261205T130730Z&HW-CC-Expire=31536000000&HW-CC-Sign=8F3C305E80B9398EB163966F6A85E2E1F57A08AFF475995D1BFCB91A6F06F748)
2. Add build parameters to enable TSan instrumentation for the module.
  In the module where TSan needs to be enabled, add build parameters to enable TSan instrumentation. Specifically, in the **build-profile.json5** file of the module, add the following:
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/79/v3/YTYESSa2QBWFJ2trpPpj0Q/en-us_image_0000002795405586.png?HW-CC-KV=V1&HW-CC-Date=20261205T130730Z&HW-CC-Expire=31536000000&HW-CC-Sign=01E6BBA0D59E0CBF1BB6AD4796A950CA7130BBEF5B47C98113438EC93FAEF4C6)

**Pipeline Scenario**

Add **ohos-debug-tsan=true** to the end of the hvigorw command and run the command. For details about other options, see [Using hvigorw](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-hvigor-commandline).

```
hvigorw [taskNames...] ohos-debug-tsan=true  <options>
```

If a local library is referenced, set **arguments** to **-DOHOS_ENABLE_TSAN=ON** in the **build-profile.json5** file of the library module. This allows the .so file to be compiled in TSan mode.

#### TSan Exception Detection Types

#### Data race

**Background**

When multiple threads access the same data without proper locking and at least one thread performs a write operation, a race condition occurs between data reading and modification. This can lead to various unpredictable issues.

**Example of Incorrect Code**

```
int Global = 12;

void Set1() {
    *(char *)&Global = 4;
}

void Set2() {
    Global=43;
}

void *Thread1(void *x){
    Set1();
    return x;
}

static napi_value Add(napi_env env, napi_callback_info info){
    ...
    pthread_t t;
    pthread_create(&t, NULL, Thread1, NULL);
    Set2();
    pthread_join(t, NULL);
    ...
}
```

**Impact**

A race condition occurs between data reading and modification, leading to various unpredictable issues.

After TSan detection is enabled, the function in the demo is triggered. The app crashes and reports TSan, including the **ThreadSanitizer: data race** field.

**Troubleshooting**

If the project code is available, enable TSan and run in debug mode to reproduce the error. This triggers TSan, and you can click the hyperlink in the stack trace to locate the code line and identify the erroneous code position.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/58/v3/kJ-EGsoiR3-fHfDGEgGpbw/en-us_image_0000002795405584.png?HW-CC-KV=V1&HW-CC-Date=20261205T130730Z&HW-CC-Expire=31536000000&HW-CC-Sign=05600C85BC03CB1AE447D129F96AADB0688549D5E6A063B69F639F0B21F0FC75)

**Solution**

Add a lock or use other thread synchronization methods.

**Suggestion**

When multiple threads access the same memory, pay attention to the thread synchronization mechanism and add locks if necessary.

#### data race on vptr

**Background**

One thread deletes an object (obj), and another thread calls a virtual function (obj->vcall).

**Example of Incorrect Code**

```
#include <semaphore.h>
#include <pthread.h>

struct A {
  A() {
    sem_init(&sem_, 0, 0);
  }
  virtual void F() {
  }
  void Done() {
    sem_post(&sem_);
  }
  virtual ~A() {
    sem_wait(&sem_);
    sem_destroy(&sem_);
  }
  sem_t sem_;
};

struct B : A {
  virtual void F() {
  }
  virtual ~B() { }
};

static A *obj = new B;

void *Thread1(void *x) {
  obj->F();
  obj->Done();
  return NULL;
}

void *Thread2(void *x) {
  delete obj;
  return NULL;
}

static napi_value Add(napi_env env, napi_callback_info info){
    ...
    pthread_t t[2];
    pthread_create(&t[0], NULL, Thread1, NULL);
    pthread_create(&t[1], NULL, Thread2, NULL);
    pthread_join(t[0], NULL);
    pthread_join(t[1], NULL);
    ...
}
```

**Impact**

Thread behavior conflicts occur, and the program crashes.

When TSan is enabled, after the function in the demo is called, the app crashes and a TSan message that contains the following error code is displayed: **ThreadSanitizer: data race on vptr (ctor/dtor vs virtual call)**

**Troubleshooting**

If the project code is available, enable TSan and run in debug mode to reproduce the error. This triggers TSan, and you can click the hyperlink in the stack trace to locate the code line and identify the erroneous code position.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b0/v3/k45JUydtQa2lrI6O00iWAw/en-us_image_0000002824005557.png?HW-CC-KV=V1&HW-CC-Date=20261205T130730Z&HW-CC-Expire=31536000000&HW-CC-Sign=323379DB86751E76674F6EE54FDC397D14CA2B2E7112D94C80413743FFC2BF49)

**Solution**

Set a proper thread synchronization mechanism, such as a lock.

**Suggestion**

Ensure that a proper thread synchronization mechanism is set to guarantee the accuracy of the thread execution sequence.

#### Use After Free

**heap-use-after-free**

**Background**

The released memory (multi-thread level) is used.

**Example of Incorrect Code**

```
#include <pthread.h>

int *mem;
pthread_mutex_t mtx;

void *Thread1(void *x) {
  pthread_mutex_lock(&mtx);
  free(mem);
  pthread_mutex_unlock(&mtx);
  return NULL;
}

__attribute__((noinline)) void *Thread2(void *x) {
  pthread_mutex_lock(&mtx);
  mem[0] = 42;
  pthread_mutex_unlock(&mtx);
  return NULL;
}

static napi_value Add(napi_env env, napi_callback_info info){
    ...
    mem = (int*)malloc(100);
    pthread_mutex_init(&mtx, 0);
    pthread_t t;
    pthread_create(&t, NULL, Thread1, NULL);
    Thread2(0);
    pthread_join(t, NULL);
    pthread_mutex_destroy(&mtx);
    ...
}
```

**Impact**

This can lead to security vulnerabilities in the app and risks of crashes.

When TSan is enabled, after the function in the demo is called, the app crashes and a TSan message that contains the following error code is displayed: **ThreadSanitizer: heap-use-after-free**

**Troubleshooting**

If the project code is available, enable TSan and run in debug mode to reproduce the error. This triggers TSan, and you can click the hyperlink in the stack trace to locate the code line and identify the erroneous code position.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a4/v3/F4hw3D9VTHO-XjSNwEB_hw/en-us_image_0000002823965577.png?HW-CC-KV=V1&HW-CC-Date=20261205T130730Z&HW-CC-Expire=31536000000&HW-CC-Sign=2ACB8A518A184440DB7966F406EC1A645C7292C99379BC53CD00D229AEE1B98F)

**Solution**

Do not use the released memory. The released memory needs to be marked to facilitate judgment by other threads.

**Suggestion**

Use a proper thread synchronization mechanism.

#### Signal Check

**signal handler spoils errno**

**Background**

The **errno** variable is modified in the signal processing function.

**Example of Incorrect Code**

```
#include "napi/native_api.h"
#include <signal.h>
#include <sys/types.h>
#include <errno.h>
#include <malloc.h>
#include <pthread.h>

static void MyHandler(int, siginfo_t *s, void *c) {
  errno = 1;
  done = 1;
}

static void* sendsignal(void *p) {
  pthread_kill(mainth, SIGPROF);
  return 0;
}

static __attribute__((noinline)) void loop() {
  while (done == 0) {
    volatile char *p = (char*)malloc(1);
    p[0] = 0;
    free((void*)p);
  }
}

static napi_value Add(napi_env env, napi_callback_info info){
    ...
    mainth = pthread_self();
    struct sigaction act = {};
    act.sa_sigaction = &MyHandler;
    sigaction(SIGPROF, &act, 0);
    pthread_t th;
    pthread_create(&th, 0, sendsignal, 0);
    loop();
    pthread_join(th, 0);
    ...
}
```

**Impact**

This can lead to security vulnerabilities in the app and risks of crashes.

After TSan is enabled and the function in the demo is triggered, the app crashes and reports a TSan error, including the field **ThreadSanitizer: signal handler spoils errno**.

**Troubleshooting**

If the project code is available, enable TSan and run in debug mode to reproduce the error. This triggers TSan, and you can click the hyperlink in the stack trace to locate the code line and identify the erroneous code position.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ec/v3/UPwcS4cfSoeh5CQQOQ65dw/en-us_image_0000002795405580.png?HW-CC-KV=V1&HW-CC-Date=20261205T130730Z&HW-CC-Expire=31536000000&HW-CC-Sign=64C10EFB24F41501A3B10C727AEF8F67EE3238001D9A1A0548B33DF4F4161400)

**Solution**

Do not modify the **errno** variable in the signal processing function.

**Suggestion**

Delete the **errno** assignment statement from **MyHandler**.

#### signal unsafe call inside of a signal

**Background**

A non-signal-safe function (such as **malloc**) is called in the signal processing function.

**Example of Incorrect Code**

```
#include "napi/native_api.h"
#include <signal.h>
#include <sys/types.h>
#include <malloc.h>
#include <pthread.h>
#include <sys/types.h>
#include <unistd.h>
#include <stdio.h> 

pthread_t mainth;
volatile int done;

static void handler(int, siginfo_t*, void*) {
  volatile char *p = (char*)malloc(1);
  p[0] = 0;
  free((void*)p);
}

static napi_value Add(napi_env env, napi_callback_info info)
{
    ...
    struct sigaction act = {};
    act.sa_sigaction = &handler;
    sigaction(SIGPROF, &act, 0);
    kill(getpid(), SIGPROF);
    sleep(1); 
    fprintf(stderr, "DONE\n");
    ...
}
```

**Impact**

This can lead to security vulnerabilities in the app and risks of crashes.

When TSan is enabled, after the function in the demo is called, the app crashes and a TSan message that contains the following error code is displayed: **ThreadSanitizer: signal-unsafe call inside of a signal**

**Troubleshooting**

If the project code is available, enable TSan and run in debug mode to reproduce the error. This triggers TSan, and you can click the hyperlink in the stack trace to locate the code line and identify the erroneous code position.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/82/v3/IXMmAIp8TbynpMAzDjmPVw/en-us_image_0000002795565522.png?HW-CC-KV=V1&HW-CC-Date=20261205T130730Z&HW-CC-Expire=31536000000&HW-CC-Sign=491FB0DF12C497F70E17BFD120C9C99618A9F0948EA8092045F0A8FCA289DDD8)

**Solution**

Remove **malloc** from the signal handler and pre-allocate memory outside the signal handler.

**Suggestion**

It is recommended that memory be pre-allocated outside the signal handler, or that memory allocation and complex operations be avoided in the signal handler whenever possible. If you need to replace **malloc** in the program, you can use the **__malloc_hook** or macro definition method.

#### Mutex Check

**unlock of an unlocked mutex (or by a wrong thread)**

**Background**

Unlocking a lock that has been unlocked or does not belong to the current thread.

**Example of Incorrect Code**

```
#include "napi/native_api.h"
#include <pthread.h>
#include <iostream>

pthread_mutex_t mutex = PTHREAD_MUTEX_INITIALIZER;

void* unlocker(void* arg) {
    pthread_mutex_unlock(&mutex);
    return nullptr;
}

static napi_value Add(napi_env env, napi_callback_info info){
    ...
    pthread_t tid;
    pthread_create(&tid, nullptr, unlocker, nullptr);
    pthread_join(tid, nullptr);
    ...
}
```

**Impact**

This can lead to security vulnerabilities in the app and risks of crashes.

When TSan is enabled, after the function in the demo is called, the app crashes and a TSan message that contains the following error code is displayed: **ThreadSanitizer: unlock of an unlocked mutex (or by a wrong thread)**

**Troubleshooting**

If the project code is available, enable TSan and run in debug mode to reproduce the error. This triggers TSan, and you can click the hyperlink in the stack trace to locate the code line and identify the erroneous code position.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f5/v3/DA2MBx7UQ5uSg3rUkypjgw/en-us_image_0000002795565524.png?HW-CC-KV=V1&HW-CC-Date=20261205T130730Z&HW-CC-Expire=31536000000&HW-CC-Sign=45FD3578DC1F7564D9CDBF3D15BBDEF48E876B7CFDE4A5FFB50DBD36B08791E0)

**Solution**

Use the **try_lock()** API to obtain the lock, and then use the **unlock()** API to unlock it.

**Suggestion**

Do not release locks that are not held by the thread.
