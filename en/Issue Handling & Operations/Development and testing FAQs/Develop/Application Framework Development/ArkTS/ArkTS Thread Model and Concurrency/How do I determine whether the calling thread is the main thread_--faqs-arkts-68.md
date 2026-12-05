---
title: "How do I determine whether the calling thread is the main thread?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-arkts-68
fileName: faqs-arkts-68
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > Application Framework Development > ArkTS > ArkTS Thread Model and Concurrency"
updated: "2026-05-15 01:46:56"
---
# How do I determine whether the calling thread is the main thread?

You can use the **process** API to obtain the PID and TID. If they are the same, the calling thread is the main thread.

Refer to the code snippet below.

```
import { process } from '@kit.ArkTS'

function isMainThread(): boolean {
  return process.pid == process.tid;
}
```

On the native side, call **getpid()** to obtain the PID and **syscall** to obtain the TID.

Refer to the code snippet below.

```
#include <unistd.h> 
#include <thread> 
#include <sys/syscall.h> 
 
bool isMainThread() { 
  pid_t pid = getpid(); 
  pid_t tid = syscall(SYS_gettid); 
  if (pid == tid) { 
    return true; 
  } else { 
    return false; 
  } 
}
```
