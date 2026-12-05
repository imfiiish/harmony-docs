---
title: "Detecting Thread Leaks"
source: https://developer.huawei.com/consumer/en/doc/doccenter-app-quality/bpta-stability-thread-leak-detection
fileName: bpta-stability-thread-leak-detection
lang: en
section: "Best practices > Application Quality > Stability  > Stability Detection > Development-State Stability Detection > Resource Leak Detection"
updated: "2026-11-23 13:53:55"
---
# Detecting Thread Leaks

#### Overview

A thread leak occurs when a program dynamically creates threads during execution but fails to properly release or terminate them. As a result, the number of threads keeps increasing. Each thread occupies a thread stack. Thread leaks not only cause memory leaks but also exhaust CPU resources if the threads continuously occupy the CPU.

After a thread is created using **pthread_create**, even if the child thread can terminate itself, you still need to use **pthread_join** or **pthread_detach** to reclaim the resources of the child thread.

#### How to Implement

In the **/proc/[pid]/status** node of each process, there is a **"Thread:"** field. The number following this field indicates the total number of threads in the process corresponding to the PID. The method is to traverse the **/proc/[pid]/status** file of each process in the system to obtain the number of threads in each process. If the number exceeds a certain threshold, a thread leak is considered to have occurred in the process.

#### Constraints

Currently, the maintenance and debugging information displays the instantaneous running stacks of all threads in the process at the maintenance and debugging time, instead of the stack where the thread is created using **pthread_create**.

#### Detection Procedure

If you do not know the specific reproduction steps, try the following operations:

1. Enable System resource leak log in Developer options.
2. Call HiDebug.setAppResourceLimit in the app to set the upper limit of thread leakage. The default value is 700. To quickly reproduce the problem, you are advised to set a smaller value.
3. Start DevEco Testing to perform a stability test. You can select the app exploration test. If an exception is detected, you can obtain the exception log from the tool.
  Import the **ohos.hidebug** module. This API is supported since API version 12.
