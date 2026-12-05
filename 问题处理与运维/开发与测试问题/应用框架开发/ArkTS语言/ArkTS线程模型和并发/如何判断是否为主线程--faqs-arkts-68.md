---
title: "如何判断是否为主线程"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-arkts-68
fileName: faqs-arkts-68
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 应用框架开发 > ArkTS语言 > ArkTS线程模型和并发"
updated: "2026-10-27 03:20:30"
---
# 如何判断是否为主线程

通过Process获取当前的进程号和线程号。如果二者相同，表示当前执行环境为主线程。

**参考代码：**

```
import { process } from '@kit.ArkTS'

function isMainThread(): boolean {
  return process.pid == process.tid;
}
```

对于Native侧，通过getpid()方法获取进程ID，通过syscall方式获取线程ID。

**参考代码：**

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
