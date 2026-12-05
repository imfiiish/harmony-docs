---
title: "CppCrash Fault Detection Mechanism and Specifications"
source: https://developer.huawei.com/consumer/en/doc/doccenter-app-quality/bpta-stability-cppcrash-fault-detection-mechanism
fileName: bpta-stability-cppcrash-fault-detection-mechanism
lang: en
section: "Best practices > Application Quality > Stability  > Stability Issue Analysis > Stability Fault Types > CppCrash Fault Types"
updated: "2026-11-23 13:53:41"
---
# CppCrash Fault Detection Mechanism and Specifications

#### Overview

After a process crashes, the system detects the crash, collects crash information, generates crash logs, and reports crash events, providing detailed maintenance and debugging logs for you to locate faults.

#### Fault Detection Mechanism

Based on the POSIX signal mechanism, the process crash detection capability of the system is implemented as follows: When a process crashes, it receives a crash signal, enters the system signal registration handling process, collects crash information, generates an event, and reports the event to the crash event subscriber of the app process.

The system detects a process crash as follows:

1. After a process crashes, it receives a crash signal from the kernel, which is processed by the signal processing module registered by the process during startup.
2. After receiving the crash signal, the process saves the current process context and forks a child process to capture crash information.
3. After the crash information is captured, it is reported to the system maintenance and debugging process. The system maintenance and debugging process stores the event information in the app sandbox directory.
4. The crash event observer registered through @ohos.hiviewdfx.hiAppEvent (Application Event Logging) detects the file changes in the app sandbox directory and calls back the event to the app process.

Based on the [crash signals processed by the system](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/cppcrash-guidelines#crash-signals), crashes on the native side are classified into eight types of level-2 root causes and 31 types of level-3 root causes, as described in the following table.

|  |  |  |  |  |
| --- | --- | --- | --- | --- |
| Level-1 Root Cause | Level-2 Root Cause | Level-2 Root Cause Description | Level-3 Root Cause | Level-3 Root Cause Description |
| CppCrash | SIGILL (illegal instruction) | An invalid, incorrectly formatted, unknown, or privileged instruction is executed. | ILL_ILLOPC: illegal operation code | The CPU reads a machine code that cannot be parsed, such as ud2. |
| ILL_ILLOPN: illegal operand | An incorrect operand or improper operand type is used. |  |  |  |
| ILL_ILLADR: illegal address | A program accesses an invalid memory address or an unaligned memory address. Unlike SIGSEGV, this error occurs during decoding, while SIGSEGV occurs during execution. |  |  |  |
| ILL_ILLTRP: illegal trap | A program performs an illegal trap instruction or an undefined operation. |  |  |  |
| ILL_PRVOPC: illegal privileged operation code | A common user executes a privileged instruction. |  |  |  |
| ILL_PRVREG: illegal privileged register | A common user accesses a privileged register. |  |  |  |
| ILL_COPROC: illegal coprocessor | A program performs an undefined coprocessor instruction. |  |  |  |
| ILL_BADSTK: illegal stack | A program performs an operation at an invalid stack address, or when the stack overflows. |  |  |  |
| ILL_ILLPACCFI: illegal pointer authentication | A program fails to verify a pointer. |  |  |  |
| SIGTRAP (breakpoint or trap) | An exception occurs or a trap instruction is executed. | TRAP_BRKPT: software breakpoint | During stack protection verification, to protect the site, **brk** is inserted into the code to forcibly stop the program. A program reaches the software breakpoint. When debugging a program, a software breakpoint at the key position can be used to pause the program execution and check information such as variable values. |  |
| TRAP_TRACE: single instruction | A program executes a single instruction. Single instruction can be used to check the execution result of each instruction. |  |  |  |
| TRAP_BRANCH: branch tracing | A program executes a branch instruction. Branch instruction can be used to control the execution process of a program, such as if statements and loop statements. |  |  |  |
| TRAP_HWBKPT: hardware breakpoint | A program reaches the hardware breakpoint. When debugging a program, a hardware breakpoint at the key position can be used to pause the program execution and check information such as variable values. Different from a software breakpoint, a hardware breakpoint is implemented in CPU hardware. Therefore, whether a hardware breakpoint is triggered can be detected in real time during program execution. |  |  |  |
| SIGABRT (proactive process termination) | A process is aborted proactively. Generally, this problem occurs if the process calls the **abort()** function of the standard function library. | SIGABRT: proactive app abort | A process is aborted proactively. Generally, this problem occurs if the process calls the **abort()** function of the standard function library. |  |
| SIGBUS: illegal memory access | A process accesses an unaligned address or a nonexistent physical address. | BUS_ADRALN: unaligned memory address | Some atomic instructions have requirements on address alignment. An alignment error occurs. Unaligned memory is accessed on a non-x86 architecture or on an x86 architecture with the AC flag enabled. |  |
| BUS_ADRERR: invalid memory address | A non-physical address is accessed. The mmap area is accessed, but the file is truncated or the physical memory does not exist. |  |  |  |
| BUS_OBJERR: invalid object access | The size of the mmap file is inconsistent with the access address. |  |  |  |
| BUS_MCEERR_AR: invalid hardware memory check | The hardware memory is damaged (action required). An uncorrectable error is detected during ECC check and must be handled. |  |  |  |
| BUS_MCEERR_AO: invalid hardware memory check | The hardware memory is damaged (action optional). A process is notified that a memory area is damaged but is not accessed currently. |  |  |  |
| SIGFPE (floating-point exception) | An incorrect arithmetic operation is executed. | FPE_INTDIV: invalid integer division | The divisor in an integer division is zero. A program performs an integer division operation while the divisor is zero. |  |
| FPE_INTOVF: integer overflow | An integer overflow error occurs. A program performs an integer operation and the result exceeds the integer range. |  |  |  |
| FPE_FLTDIV: invalid floating-point division | The divisor in a floating-point division is zero. A program performs a floating-point division operation while the divisor is zero. |  |  |  |
| FPE_FLTOVF: floating-point overflow | A floating-point overflow error occurs. A program performs a floating-point operation and the result exceeds the upper limit of the floating-point number. |  |  |  |
| FPE_FLTUND: floating-point underflow | A floating-point underflow error occurs. A program performs a floating-point operation and the result is less than the lower limit of the floating-point number. |  |  |  |
| FPE_FLTRES: invalid floating-point result | The floating-point result is not defined. A program performs a floating-point operation and the result is not defined. |  |  |  |
| FPE_FLTINV: invalid floating-point operation | An invalid floating-point operation error occurs. A program performs an invalid floating-point operation. |  |  |  |
| FPE_FLTSUB: floating-point trap | The floating-point operation result is out of range. A program attempts to perform a floating-point operation and the floating-point result is out of range. |  |  |  |
| SIGSEGV (invalid memory access) | A process accesses an invalid memory reference. | SEGV_MAPERR: non-existent memory address | A process accesses a memory address that does not exist or that is not mapped to the process address space. This is usually caused by a pointer error or memory leak in the program, such as dereferencing a null pointer. |  |
| SEGV_ACCERR: inaccessible memory address | A permission error occurs. The mapping exists, but the read and write permissions are incorrect (writing to a read-only segment or executing a data segment), for example, modifying a string constant. A process accesses an inaccessible memory address marked by the operating system, for example, writing data to read-only memory or executing memory without execution permission. This exception is usually caused by buffer overflow or modifying read-only memory. |  |  |  |
| SIGSTKFLT (stack error) | A processor performs an incorrect stack operation, such as a pop when the stack is empty or a push when the stack is full. | Too deep recursive calling | Coprocessor stack error: This error is rare in modern Linux/x86 and is basically discarded. Stack overflow usually triggers SIGSEGV. |  |
| SIGSYS (invalid system invoking) | Invalid system invoking occurs. | Seccomp interception | The sandbox uses Seccomp to filter system calls. |  |

#### Log Specifications

After an app crashes in HarmonyOS, the collected crash site information is used to generate a crash log. The crash log contains structured fields such as basic process information, fault signal description, register snapshot, call stack backtracking, and memory maps. For details, see the [log specifications](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/cppcrash-guidelines#log-specifications) for CppCrash.

Mastering log specifications is the prerequisite for locating faults. You need to be familiar with the semantics of each field so that you can quickly locate faults from key log segments.

#### How to Obtain Logs

HarmonyOS provides multiple methods for obtaining crash logs, including those in the development and O&M states. You can select a method based on the current development phase. For details, see [Obtaining Logs](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/cppcrash-guidelines#obtaining-logs) for CppCrash faults.

#### Subscribing to Crash Events

For details, see [Crash Event Overview](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/hiappevent-watcher-crash-events).

The [crash events](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/crash-events) defined by HiAppEvent include CppCrash and JS Crash faults. This document describes CppCrash faults.

#### Clustering Rules

To avoid repeated analysis of multiple pieces of fault information and improve the efficiency of analyzing app faults, you need to cluster CppCrash fault information, which helps you collect statistics on faults caused by different reasons.

The fault thread information in the CppCrash fault log indicates the code call information when a service thread is faulty. The same fault thread call stack information indicates the same cause of malfunction. Therefore, using the fault thread information as the clustering scope is the most accurate. You can add other fault log information based on the service clustering requirements.

You can directly access the Application Performance Management System (APMS) provided by AppGallery Connect to view the clustered crash events and logs. You can also upload the events and logs to your own big data website on the cloud for analysis. You can perform operations based on the [CppCrash clustering](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/cppcrash-guidelines#cppcrash-clustering) method recommended by HarmonyOS.
