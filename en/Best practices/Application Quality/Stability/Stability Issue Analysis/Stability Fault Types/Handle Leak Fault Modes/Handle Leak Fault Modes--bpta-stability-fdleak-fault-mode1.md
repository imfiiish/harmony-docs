---
title: "Handle Leak Fault Modes"
source: https://developer.huawei.com/consumer/en/doc/doccenter-app-quality/bpta-stability-fdleak-fault-mode1
fileName: bpta-stability-fdleak-fault-mode1
lang: en
section: "Best practices > Application Quality > Stability  > Stability Issue Analysis > Stability Fault Types > Handle Leak Fault Modes"
updated: "2026-11-23 13:53:52"
---
# Handle Leak Fault Modes

#### Introduction

During app running, if file handles are not properly released, the parameter configuration of the connection pool is improper, or the I/O resource closing logic is missing, the number of process handles may increase continuously. If the total number of handles exceeds the upper limit (32,768) of handles for a single process in the system, the process may fail to create file descriptors and cannot provide services externally. This document aims to help developers understand the common root causes of handle leaks and provides cases on how to analyze problems in the O&M and development states. This document provides analysis and cases on the following five types of handle leaks:

- File Handle Leak
- Socket Handle Leak
- Pipe Handle Leak
- ASHMEM Handle Leak
- dmabuf Handle Leak

#### File Handle Leak

#### Root Cause

A file handle is an identifier used to access data on a hard disk. The root causes of file handle leaks include:

- Failure to close a file handle after creation: After a developer creates a file handle using APIs such as open() and fopen(), the close() or fclose() API is not called in subsequent processes due to coding negligence or complex service logic.
- File handle leak caused by abnormal paths: In the logic branch such as the asynchronous callback, exception handling, or early return, close() that should be executed is skipped.
- File handle leak after forking: The parent process has opened some file handles before calling fork(), and the O_CLOEXEC flag is not set. As a result, the child process is forced to inherit these handles even if it does not use them, leading to a leak.
- Resources of the file object in ArkTS are not released: After the fileIo.openSync() API of ArkTS is called, the fileIo.closeSync() API is not called to close the file handle.

#### Problem Analysis

You can analyze handle leaks by referring to [Analysis Methods in the O&M State](https://developer.huawei.com/consumer/en/doc/doccenter-app-quality/bpta-stability-fdleak-fault-mode-overreview#section71361119142017) and [Analysis Methods in the Development State](https://developer.huawei.com/consumer/en/doc/doccenter-app-quality/bpta-stability-fdleak-fault-mode-overreview#section4840142124519).

#### Case: File Handle Leak

This case simulates a leak fault caused by a large number of unreleased file handles. After detecting a handle leak in the app, the system manages and controls the app in the background. When the app is opened again, the app is cold started.

**Problem case analysis in the O&M state**

1. By subscribing to [resource leak events](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/resource-leak-events), developers can obtain the handle leak log **/data/storage/el2/log/resourcelimit/RESOURCE_OVERLIMIT_XXXX_XXXX.log** from the sandbox when a handle leak occurs in the app.
2. Analyze the following basic maintenance and debugging log by referring to [Methods of Analyzing Basic Handle Logs](https://developer.huawei.com/consumer/en/doc/doccenter-app-quality/bpta-stability-fdleak-fault-mode-overreview#section9627141273). The log shows that the handle with the most leaks is **/data/storage/el2/log/fd*ea*_f*rt**, indicating that the leaked handle is a file handle.
  ```
  *****************************
  Summary:
  Leaked fd:/data/storage/el2/log/fd*ea*_f*rt
  
  Leaked fd Top 10:
  18002	/data/storage/el2/log/fd*ea*_f*rt
  9001	/data/storage/el2/log/fd*ea*_u*
  10	eventpoll
  8	eventfd
  8	pipe
  7	socket
  5	/data/storage/el2/base/files/hiappevent/databases/ap*ev*nt.db
  5	/data/storage/el2/base/files/hiappevent/databases/ap*ev*nt.db-dwr
  5	/data/storage/el2/base/files/hiappevent/databases/ap*ev*nt.db-wal
  3	/dev/null
  ```
3. If the handle stack is obtained, you can analyze it according to the steps provided in [Handle Stack Analysis Method](https://developer.huawei.com/consumer/en/doc/doccenter-app-quality/bpta-stability-fdleak-fault-mode-overreview#section1937413433216). Click area 1 in the following figure to import the handle stack file, and then click area 2 to area 4 in sequence to filter out the leaked call stacks, as shown in areas 5 and 6 in the following figure.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c0/v3/xJLZIgh-TLuvpeD0D_mH4A/en-us_image_0000002823964661.png?HW-CC-KV=V1&HW-CC-Date=20261205T130731Z&HW-CC-Expire=31536000000&HW-CC-Sign=0A49B2A9321DC8F32C3B11E3C9F5034D6CD4927D5F329B11083FF16CF09D99FE)
4. Analyze the code snippet pointed to by the call stack. It is found that the **FileHandleLeakUvWork()** function is cyclically applying for file handles and does not release them, resulting in a handle leak. The following figure shows the code snippet pointed to by the call stack.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a8/v3/zRqaH7vTR3-nKJJs4BXPTw/en-us_image_0000002795404668.png?HW-CC-KV=V1&HW-CC-Date=20261205T130731Z&HW-CC-Expire=31536000000&HW-CC-Sign=777622CC84CCDCEB1458B4B0B8C4B851E6E8C402BD847ED672E0B0259537D185)

**Problem case analysis in the development state**

1. Complete the recording according to the steps provided in [Analysis Methods in the Development State](https://developer.huawei.com/consumer/en/doc/doccenter-app-quality/bpta-stability-fdleak-fault-mode-overreview#section4840142124519), and click areas 1 and 2 in the following figure in sequence. You can find the application call stack of the leaked handle in area 3 in the following figure.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b5/v3/KBn4RiOMShKn1vE4DESt2g/en-us_image_0000002824004657.png?HW-CC-KV=V1&HW-CC-Date=20261205T130731Z&HW-CC-Expire=31536000000&HW-CC-Sign=6A7A5725FEAB07F9F8A5AAB0159869FDBAA9931AA4A05AC115D4329B2C065EE8)
2. Analyze the code snippet pointed to by the call stack. It is found that the **FileHandleLeakUvWork()** function is cyclically applying for file handles and does not release them, resulting in a handle leak. The code snippet pointed to by the call stack is shown in the following figure.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ae/v3/AluuNlUyQYuyMSbJBChoxw/en-us_image_0000002795404678.png?HW-CC-KV=V1&HW-CC-Date=20261205T130731Z&HW-CC-Expire=31536000000&HW-CC-Sign=AE1D2E12B332A32E2EADDB3CDDF4DC106D83D97C67357462AB08A2F984F5D4CF)

**Handling suggestion**

- Follow the RAII principle and manage resources based on the object lifecycle.
- Ensure that all control flow paths execute resource cleanup code. Preferentially use language features to ensure resource release.
- During ArkTS development, use fileIo.openSync() to obtain a handle and call fileIo.closeSync() to release the handle after use.

#### Socket Handle Leak

#### Root Cause

A socket handle is generally an identifier used to access a network adapter or network connection. The root causes of socket handle leaks include:

- Failure to close a socket handle after creation: After a handle is created using an API such as socket(), the close() API is not called to close the handle due to coding negligence or complex service logic.
- Socket handle leak in select/poll/epoll: The developer adds a socket to a multiplexer (such as epoll) to listen for events, but forgets to remove the socket from epoll when the socket is closed.
- Socket handle leak after forking: The parent process has opened some socket handles before calling fork(), and the O_CLOEXEC flag is not set. As a result, the child process is forced to inherit these handles even if it does not use them, leading to a leak.

#### Problem Analysis

**Problem analysis in the O&M state**

You can analyze the top 10 handles in the logs based on the [basic handle log analysis method](https://developer.huawei.com/consumer/en/doc/doccenter-app-quality/bpta-stability-fdleak-fault-mode-overreview#section9627141273). If the number of socket handles is the largest, the current handle leak can be identified as a socket handle leak.

```
Leaked fd Top 10:
20008	socket
10	eventpoll
8	eventfd
8	pipe
5	/data/storage/el2/base/files/hiappevent/databases/ap*ev*nt.db
5	/data/storage/el2/base/files/hiappevent/databases/ap*ev*nt.db-dwr
5	/data/storage/el2/base/files/hiappevent/databases/ap*ev*nt.db-wal
3	/dev/null
3	/sys/kernel/debug/tracing/trace_marker
2	/dev/kmsg
```

In addition to the common methods described in the problem analysis method in the O&M state, as a special type of handle, the socket has detailed maintenance and debugging information of the process, as shown below:

```
ProcessName ProcessID Fd inode PeerTid
xample.dfx_test 6611 3 7883 592
xample.dfx_test 6611 25 7883 592
xample.dfx_test 6611 29 17361 2136
xample.dfx_test 6611 31 7883 592
xample.dfx_test 6611 50 17417 927
xample.dfx_test 6611 51 17425 1657
xample.dfx_test 6611 54 17411 1657
```

You can use the following methods to analyze basic socket maintenance and debugging logs to narrow down the troubleshooting scope:

1. Check the socket handles occupied by the app. The logs are filtered by PID, and each line indicates a socket handle.
2. Check the index node (inode) and the peer process. Communicating processes hold the same inode, and PeerTid generally indicates the PID of the peer process. If a large number of the same PIDs are displayed, you can search for the process corresponding to the PID using the command line or log, and then trace the corresponding code based on the service logic.
3. Check whether the app code uses APIs like socket() to create socket handles, and check for potential lifecycle leaks.

After obtaining the handle stack logs by referring to [Methods of Obtaining Handle Stack Logs](https://developer.huawei.com/consumer/en/doc/doccenter-app-quality/bpta-stability-fdleak-fault-mode-overreview#section4734165151217), you can perform further fault locating by referring to [Handle Stack Analysis Method](https://developer.huawei.com/consumer/en/doc/doccenter-app-quality/bpta-stability-fdleak-fault-mode-overreview#section1937413433216).

**Problem analysis in the development state**

If a socket handle leak occurs in the app, you can refer to [Analysis Methods in the Development State](https://developer.huawei.com/consumer/en/doc/doccenter-app-quality/bpta-stability-fdleak-fault-mode-overreview#section4840142124519), reproduce the issue based on the scenario, and use the Allocation function of the Profiler tool in DevEco Studio to locate the handle leak.

#### Case: Socket Handle Leak

This case simulates a handle leak caused by the creation of a large number of socket handles that are not released. After detecting a handle leak in the app, the system manages and controls the app in the background. When the app is opened again, the app is cold started.

**Problem case analysis in the O&M state**

1. By subscribing to [resource leak events](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/resource-leak-events), developers can obtain the handle leak log **/data/storage/el2/log/resourcelimit/RESOURCE_OVERLIMIT_XXXX_XXXX.log** from the sandbox when a handle leak occurs in the app.
2. Refer to [Methods of Analyzing Basic Handle Logs](https://developer.huawei.com/consumer/en/doc/doccenter-app-quality/bpta-stability-fdleak-fault-mode-overreview#section9627141273) and confirm that the type of the leaked handle is socket based on the following basic maintenance and debugging logs:
  ```
  Leaked fd Top 10:
  4990	socket
  10	eventpoll
  8	eventfd
  8	pipe
  5	/data/storage/el2/base/files/hiappevent/databases/ap*ev*nt.db
  5	/data/storage/el2/base/files/hiappevent/databases/ap*ev*nt.db-dwr
  5	/data/storage/el2/base/files/hiappevent/databases/ap*ev*nt.db-wal
  3	/dev/null
  3	/sys/kernel/debug/tracing/trace_marker
  2	/dev/kmsg
  ```
3. Analyze the **inode** and **PeerTid** data in the detailed logs by referring to [Problem Analysis](#section15698629724) to further narrow down the troubleshooting scope.
4. If the handle stack is obtained, you can analyze it according to the steps provided in [Analysis Methods in the O&M State](https://developer.huawei.com/consumer/en/doc/doccenter-app-quality/bpta-stability-fdleak-fault-mode-overreview#section71361119142017). Click area 1 in the following figure to import the handle stack file, and then click area 2 to area 4 in sequence to filter out the leaked call stacks, as shown in areas 5 and 6 in the following figure.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ee/v3/BuOAZVW4Tk-2yAfjXSUonA/en-us_image_0000002795564618.png?HW-CC-KV=V1&HW-CC-Date=20261205T130731Z&HW-CC-Expire=31536000000&HW-CC-Sign=0028A3DFE5BC874EBD638C61636C8D1BC27518A94ADC625EB9AFAD12F3DC1A07)
5. Analyze the code snippet pointed to by the call stack. It is found that the **SocketFDLeak()** function is cyclically calling the **CreateSocketAndLeak()** function. The latter function applies for a socket handle and does not release it, resulting in a handle leak. The following figure shows the code snippet pointed to by the call stack.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5e/v3/dg_DhJ6vRriIuO5NLGjUVQ/en-us_image_0000002823964665.png?HW-CC-KV=V1&HW-CC-Date=20261205T130731Z&HW-CC-Expire=31536000000&HW-CC-Sign=4B836388D48E11DE7DFE715498CEBF698B93522CDAEE137A04730FA12AF8557D)
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/08/v3/N6i6uHs4RR2u9pb9Bu3VyQ/en-us_image_0000002823964671.png?HW-CC-KV=V1&HW-CC-Date=20261205T130731Z&HW-CC-Expire=31536000000&HW-CC-Sign=5513ED5CD3973BDC422B5C1BAACF7CE2E413219649796DB59F5595AF562EC193)

**Problem case analysis in the development state**

1. Complete the recording according to the steps provided in [Analysis Methods in the Development State](https://developer.huawei.com/consumer/en/doc/doccenter-app-quality/bpta-stability-fdleak-fault-mode-overreview#section4840142124519), and click areas 1 and 2 in the following figure in sequence. You can find the application call stack of the leaked handle in area 3 in the following figure.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/be/v3/UgPfmhfFSNCkV1mRdQChkQ/en-us_image_0000002795564622.png?HW-CC-KV=V1&HW-CC-Date=20261205T130731Z&HW-CC-Expire=31536000000&HW-CC-Sign=7E35EAB6173B94AF16FFBE6ABA91DF3C5AD0F1EACB308DBCC36DA363E792BA05)
2. Analyze the code snippet pointed to by the call stack. It is found that the **SocketFDLeak()** function is cyclically calling the **CreateSocketAndLeak()** function. The latter function applies for a socket handle and does not release it, resulting in a handle leak. The following figure shows the code snippet pointed to by the call stack.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e8/v3/7AuasJixTZSaRRn9sO242A/en-us_image_0000002795404674.png?HW-CC-KV=V1&HW-CC-Date=20261205T130731Z&HW-CC-Expire=31536000000&HW-CC-Sign=6208115C00E7BF4561915B51F3B035B25BFC68BA94C0404C59357A8A5229CACD)
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ea/v3/B34fzZb4QzCiOOsoQx8RNw/en-us_image_0000002823964687.png?HW-CC-KV=V1&HW-CC-Date=20261205T130731Z&HW-CC-Expire=31536000000&HW-CC-Sign=BDF54F19F4C20D956018BDE19A2CDD7D2A717C0B610A534B1059C55464DFF1A5)

**Handling suggestion**

- Follow the RAII principle and manage resources based on the object lifecycle.
- After the socket handle in the epoll scenario is used, call epoll_ctl(epfd, EPOLL_CTL_DEL, fd, NULL) to remove the handle from the event listener, and then call close(fd) to close the handle.
- When parameters are incorrect or resources are insufficient, clear all allocated resources.

#### Pipe Handle Leak

#### Root Cause

A pipe handle is a unidirectional communication channel that relies on the ring buffer in the kernel and is commonly used to implement lightweight inter-process communication (IPC). The root causes of pipe handle leaks include:

- Failure to close a pipe handle after creation: After a handle is created using APIs such as pipe() or pipe2(), the close() function is not called in subsequent processes due to coding negligence or complex service logic. As a result, the handle remains open.
- Abnormal path bypassing the close logic: In branches such as the asynchronous callback, exception handling, or early return, close() that should be executed is unexpectedly skipped, resulting in a leak.
- Pipe handle leak after forking: The parent process has opened some pipe handles before calling fork(), and the O_CLOEXEC flag is not set. As a result, the child process is forced to inherit these handles even if it does not use them, leading to a leak.
- pclose not paired with popen: If the pclose() function is not called to clean up the pipe stream created by popen(), a handle leak will also occur.

#### Problem Analysis

**Problem analysis in the O&M state**

You can analyze the top 10 handles in the logs based on the [basic handle log analysis method](https://developer.huawei.com/consumer/en/doc/doccenter-app-quality/bpta-stability-fdleak-fault-mode-overreview#section9627141273). If the number of pipe handles is the largest, the current handle leak can be identified as a pipe handle leak.

```
Leaked fd Top 10:
20008	pipe
10	eventpoll
8	eventfd
7	socket
5	/data/storage/el2/base/files/hiappevent/databases/ap*ev*nt.db
5	/data/storage/el2/base/files/hiappevent/databases/ap*ev*nt.db-dwr
5	/data/storage/el2/base/files/hiappevent/databases/ap*ev*nt.db-wal
3	/dev/null
3	/sys/kernel/debug/tracing/trace_marker
2	/dev/urandom
```

In addition to the common methods described in the problem analysis method in the O&M state, as a special type of handle, the pipe has detailed maintenance and debugging information of the process, as shown below:

```
ProcessName ProcessID Fd PipeName inode MaxUsage NumAccounted RingSize
xample.dfx_test 20767 5 / 6943 16 16 16
xample.dfx_test 20767 7 / 6943 16 16 16
xample.dfx_test 20767 12 / 8564 16 16 16
```

You can use the following methods to analyze basic pipe maintenance and debugging logs to narrow down the troubleshooting scope:

1. Check the pipe handles occupied by the app. The logs are filtered by PID, and each line indicates a pipe handle.
2. For named pipe handles, you can check them. If a large number of handles have the same PipeName, you can locate the main leak point based on the name.
3. Check whether the app code uses APIs like pipe() and pipe2() to create pipe handles, and check for potential lifecycle leaks.

After obtaining the handle stack logs by referring to [Methods of Obtaining Handle Stack Logs](https://developer.huawei.com/consumer/en/doc/doccenter-app-quality/bpta-stability-fdleak-fault-mode-overreview#section4734165151217), you can perform further fault locating by referring to [Handle Stack Analysis Method](https://developer.huawei.com/consumer/en/doc/doccenter-app-quality/bpta-stability-fdleak-fault-mode-overreview#section1937413433216).

**Problem analysis in the development state**

If a pipe handle leak occurs in the app, you can refer to [Analysis Methods in the Development State](https://developer.huawei.com/consumer/en/doc/doccenter-app-quality/bpta-stability-fdleak-fault-mode-overreview#section4840142124519), reproduce the issue based on the scenario, and use the Allocation function of the Profiler tool in DevEco Studio to locate the handle leak.

#### Case: Pipe Handle Leak

This case simulates a leak fault caused by a large number of unreleased pipe handles. After detecting a handle leak in the app, the system manages and controls the app in the background. When the app is opened again, the app is cold started.

**Problem case analysis in the O&M state**

1. By subscribing to [resource leak events](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/resource-leak-events), developers can obtain the handle leak log **/data/storage/el2/log/resourcelimit/RESOURCE_OVERLIMIT_XXXX_XXXX.log** from the sandbox when a handle leak occurs in the app.
2. Analyze the following basic maintenance and debugging logs by referring to [Methods of Analyzing Basic Handle Logs](https://developer.huawei.com/consumer/en/doc/doccenter-app-quality/bpta-stability-fdleak-fault-mode-overreview#section9627141273). It can be confirmed that the type of the leaked handle is pipe.
  ```
  Leaked fd Top 10:
  20008	pipe
  10	eventpoll
  8	eventfd
  7	socket
  5	/data/storage/el2/base/files/hiappevent/databases/ap*ev*nt.db
  5	/data/storage/el2/base/files/hiappevent/databases/ap*ev*nt.db-dwr
  5	/data/storage/el2/base/files/hiappevent/databases/ap*ev*nt.db-wal
  3	/dev/null
  3	/sys/kernel/debug/tracing/trace_marker
  2	/dev/urandom
  ```
3. If the handle stack is obtained, you can analyze it according to the steps provided in [Analysis Methods in the O&M State](https://developer.huawei.com/consumer/en/doc/doccenter-app-quality/bpta-stability-fdleak-fault-mode-overreview#section71361119142017). Click area 1 in the following figure to import the handle stack file, and then click area 2 to area 4 in sequence to filter out the leaked call stacks, as shown in areas 5 and 6 in the following figure.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/cb/v3/uxOhtugASPi5XKWXZojnIg/en-us_image_0000002823964669.png?HW-CC-KV=V1&HW-CC-Date=20261205T130731Z&HW-CC-Expire=31536000000&HW-CC-Sign=361749B83FA03DE42247FB92BDCA068E03F6125F96D6B16809AA635F2CED008C)
4. Analyze the code snippet pointed to by the call stack. It is found that the **PipeFDLeak()** function is cyclically applying for pipe handles and does not release them, resulting in a handle leak. The following figure shows the code snippet pointed to by the call stack.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/92/v3/SBqi26s-QRWcCAF0NhU4Xw/en-us_image_0000002823964675.png?HW-CC-KV=V1&HW-CC-Date=20261205T130731Z&HW-CC-Expire=31536000000&HW-CC-Sign=C54D6CD9C817F71E21ADCDCC4F5B2EF23DD607F5256426E7625CA9E5D51CE266)

**Problem case analysis in the development state**

1. Complete the recording according to the steps provided in [Analysis Methods in the Development State](https://developer.huawei.com/consumer/en/doc/doccenter-app-quality/bpta-stability-fdleak-fault-mode-overreview#section4840142124519), and click areas 1 and 2 in the following figure in sequence. You can find the application call stack of the leaked handle in area 3 in the following figure.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7f/v3/ztCjfwOOQk6V5s4N-nIvjw/en-us_image_0000002795404672.png?HW-CC-KV=V1&HW-CC-Date=20261205T130731Z&HW-CC-Expire=31536000000&HW-CC-Sign=244ED1D141240AD6E353BD708D9C8197BE5725BB5605F65FAB3C85E2A360B3E5)
2. Analyze the code snippet pointed to by the call stack. It is found that the **PipeFDLeak()** function is cyclically applying for pipe handles and does not release them, resulting in a handle leak. The following figure shows the code snippet pointed to by the call stack.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/98/v3/lZREOkNwQ32IAyOTUCt1Fw/en-us_image_0000002795404694.png?HW-CC-KV=V1&HW-CC-Date=20261205T130731Z&HW-CC-Expire=31536000000&HW-CC-Sign=C41B3E2F4A20E9898605BEC88DAFE3490DEC027A46244CF26E64891C62927B75)

**Handling suggestion**

- Follow the RAII principle and manage resources based on the object lifecycle.
- Ensure that all control flow paths execute resource cleanup code. Preferentially use language features to ensure resource release.
- Before disabling event listening, check whether the event descriptor has been released.

#### ASHMEM Handle Leak

#### Root Cause

ASHMEM handle: anonymous shared memory handle used for IPC of a large amount of data. The root causes of ASHMEM handle leaks include:

- File descriptor not properly closed: close() is not called in a timely manner to release the handle after an ASHMEM region is created, leading to system resource leaks.
- Incomplete exception handling: When an exception occurs or an error branch is entered during code execution, allocated resources are not cleared, resulting in a handle leak.
- Typical omissions in ArkTS development: closeAshmem() is not called after Ashmem.create() is used, or the corresponding release operation (such as release()) is not performed after createPixelMap() is used. As a result, both memory and handle leaks occur.

#### Problem Analysis

**Problem analysis in the O&M state**

You can analyze the top 10 handles in the logs based on the [basic handle log analysis method](https://developer.huawei.com/consumer/en/doc/doccenter-app-quality/bpta-stability-fdleak-fault-mode-overreview#section9627141273). If the number of ASHMEM handles is the largest, the current handle leak can be identified as an ASHMEM handle leak.

```
Leaked fd Top 10:
20001	ashmem
10	eventpoll
8	eventfd
8	pipe
7	socket
5	/data/storage/el2/base/files/hiappevent/databases/ap*ev*nt.db
5	/data/storage/el2/base/files/hiappevent/databases/ap*ev*nt.db-dwr
5	/data/storage/el2/base/files/hiappevent/databases/ap*ev*nt.db-wal
3	/dev/null
3	/sys/kernel/debug/tracing/trace_marker
```

In addition to the common methods described in the problem analysis method in the O&M state, ASHMEM, as a special type of handle, has detailed maintenance and debugging information output for processes, as shown below. For details about the analysis method, see [Analyzing Basic Maintenance and Debugging Logs of the ASHMEM Memory](https://developer.huawei.com/consumer/en/doc/doccenter-app-quality/bpta-stability-ashmemleak-fault-mode-overreview#section170311436201).

```
Process ashmem detail info:
---------------------------------------------------------------------------------
Process_name	Process_ID	Fd	Cnode_idx	Applicant_Pid	Ashmem_name	Virtual_size	Physical_size	magic
audio_server	832	17	328231	832	dev/ashmem/PolicyVolumeMap	722	4096	2
composer_host	1467	20	328281	1659	dev/ashmem/hdi_smq	135168	135168	20
composer_host	1467	21	328281	1467	dev/ashmem/hdi_smq	135168	135168	21
composer_host	1467	41	328281	1465	dev/ashmem/gralloc_shared_attr	4096	4096	131
composer_host	1467	47	328281	1465	dev/ashmem/gralloc_shared_attr	4096	4096	23
composer_host	1467	48	328281	1465	dev/ashmem/gralloc_shared_attr	4096	4096	32
composer_host	1467	50	328281	1465	dev/ashmem/gralloc_shared_attr	4096	4096	25
composer_host	1467	53	328281	1465	dev/ashmem/gralloc_shared_attr	4096	4096	22
composer_host	1467	60	328281	1465	dev/ashmem/gralloc_shared_attr	4096	4096	4392
```

In addition, to address the ASHMEM handle leak issue, you can refer to [Methods of Obtaining Handle Stack Logs](https://developer.huawei.com/consumer/en/doc/doccenter-app-quality/bpta-stability-fdleak-fault-mode-overreview#section4734165151217) to extract the handle allocation call stack logs. Then, use the [handle stack analysis method](https://developer.huawei.com/consumer/en/doc/doccenter-app-quality/bpta-stability-fdleak-fault-mode-overreview#section1937413433216) to locate the specific code position of the application handle.

**Problem analysis in the development state**

If an ASHMEM handle leak occurs in the app, you can refer to [Analysis Methods in the Development State](https://developer.huawei.com/consumer/en/doc/doccenter-app-quality/bpta-stability-fdleak-fault-mode-overreview#section4840142124519), reproduce the issue based on the scenario, and use the Allocation function of the Profiler tool in DevEco Studio to locate the handle leak.

#### Case: ASHMEM Handle Leak

This case simulates a leak fault caused by a large number of unreleased ASHMEM handles. After detecting a handle leak in the app, the system manages and controls the app in the background. When the app is opened again, the app is cold started.

**Problem case analysis in the O&M state**

1. By subscribing to [resource leak events](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/resource-leak-events), developers can obtain the handle leak log **/data/storage/el2/log/resourcelimit/RESOURCE_OVERLIMIT_XXXX_XXXX.log** from the sandbox when a handle leak occurs in the app.
2. Analyze the following basic maintenance and debugging logs by referring to [Methods of Analyzing Basic Handle Logs](https://developer.huawei.com/consumer/en/doc/doccenter-app-quality/bpta-stability-fdleak-fault-mode-overreview#section9627141273). It can be confirmed that the type of the leaked handle is ASHMEM.
  ```
  Leaked fd Top 10:
  20001	ashmem
  10	eventpoll
  8	eventfd
  8	pipe
  7	socket
  5	/data/storage/el2/base/files/hiappevent/databases/ap*ev*nt.db
  5	/data/storage/el2/base/files/hiappevent/databases/ap*ev*nt.db-dwr
  5	/data/storage/el2/base/files/hiappevent/databases/ap*ev*nt.db-wal
  3	/dev/null
  3	/sys/kernel/debug/tracing/trace_marker
  ```
3. The ASHMEM basic maintenance and debugging logs provide information about each node that applies for the handle. You can analyze the specific service that uses the ASHMEM handle by referring to [Problem Analysis](#section17564184819411) to narrow down the scope of the fault.
4. If the handle stack is obtained, you can analyze it according to the steps provided in [Analysis Methods in the O&M State](https://developer.huawei.com/consumer/en/doc/doccenter-app-quality/bpta-stability-fdleak-fault-mode-overreview#section71361119142017). Click area 1 in the following figure to import the handle stack file, and then click area 2 to area 4 in sequence to filter out the leaked call stacks, as shown in areas 5 and 6 in the following figure.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/89/v3/rcdW2v_rQZ2I2lQ_0EtX4A/en-us_image_0000002824004651.png?HW-CC-KV=V1&HW-CC-Date=20261205T130731Z&HW-CC-Expire=31536000000&HW-CC-Sign=16A8C8FC7A380EC7908AE81FC451F86991D0C1E17E90B3F43A00CFCFC4BD03A5)
5. Analyze the code snippet pointed to by the call stack. It is found that the **AshmemFDLeak()** function is cyclically calling the **AshmemCreate()** function, and then enters the **AshmemOpenLocked()** function to apply for an ASHMEM handle, which is not released. As a result, the handle is leaked. The following figure shows the code snippet pointed to by the call stack.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/27/v3/dRUa4EyWSHKZ_9-J4CfAxQ/en-us_image_0000002823964677.png?HW-CC-KV=V1&HW-CC-Date=20261205T130731Z&HW-CC-Expire=31536000000&HW-CC-Sign=0EF1D6976A61C9768811FA6B139633C944A2DBE64F7D3CB8B51AAC384BF96616)
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f6/v3/XZlwTBpVQgKeA2keKKLhIg/en-us_image_0000002795564636.png?HW-CC-KV=V1&HW-CC-Date=20261205T130731Z&HW-CC-Expire=31536000000&HW-CC-Sign=20EF9971440A4655FAE6B303DD93DD9749D9F65A5A4A9BF4F2E03FED3949A6C0)

**Problem case analysis in the development state**

1. Complete the recording according to the steps provided in [Analysis Methods in the Development State](https://developer.huawei.com/consumer/en/doc/doccenter-app-quality/bpta-stability-fdleak-fault-mode-overreview#section4840142124519), and click areas 1 and 2 in the following figure in sequence. You can find the application call stack of the leaked handle in area 3 in the following figure.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b4/v3/U1F9ua28TNyStdwLfdM75g/en-us_image_0000002795564630.png?HW-CC-KV=V1&HW-CC-Date=20261205T130731Z&HW-CC-Expire=31536000000&HW-CC-Sign=093EE04792C9720A39AD38B0AE6EE025A3A9B8963B04E208283A8B6E6CDE00D2)
2. Analyze the code snippet pointed to by the call stack. It is found that the **AshmemFDLeak()** function is cyclically calling the **AshmemCreate()** function, and then enters the **AshmemOpenLocked()** function to apply for an ASHMEM handle, which is not released. As a result, the handle is leaked. The following figure shows the code snippet pointed to by the call stack.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3e/v3/GVC0U-eUSZynm7Fd0l-9Iw/en-us_image_0000002795404670.png?HW-CC-KV=V1&HW-CC-Date=20261205T130731Z&HW-CC-Expire=31536000000&HW-CC-Sign=A2D7EA4B465666548052D4E1EA1ABFBEEF0BEAC433CDE66FF0DEB56EF79BEC87)
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/21/v3/un-g2b3sRH61btF5jsjBFQ/en-us_image_0000002823964663.png?HW-CC-KV=V1&HW-CC-Date=20261205T130731Z&HW-CC-Expire=31536000000&HW-CC-Sign=B6738C91238965F51716253E86E028F3A0A027EE5864ADB1ED87EF9AE6FA1BCF)

**Handling suggestion**

- Follow the RAII principle and manage resources based on the object lifecycle.
- Ensure that all control flow paths execute resource cleanup code. Preferentially use language features to ensure resource release.
- Use the Ashmem.create() function in a standardized manner. After this function is called to create a shared memory region, a strict pairing mechanism must be established to ensure timely release.
- Release PixelMap resources in a timely manner after use. PixelMap is typically used extensively. Therefore, when image data no longer needs to be rendered or processed, the release API should be called immediately.

#### dmabuf Handle Leak

#### Root Cause

dmabuf handle: a handle used by hardware to directly access memory. The root causes of dmabuf handle leaks include:

- File descriptor not properly closed: close() is not called in a timely manner to release the handle after a dmabuf region is created, leading to system resource leaks.
- Incomplete exception handling: When an exception occurs or an error branch is entered during code execution, allocated resources are not cleared, resulting in a handle leak.
- Typical omissions in ArkTS development: OH_NativeBuffer_Unreference() is not called after OH_NativeBuffer_Alloc() is used, or the handle is not released in a timely manner after createPixelMap() is used. As a result, a large number of dmabuf handles are accumulated, causing resource leaks.

#### Problem Analysis

**Problem analysis in the O&M state**

You can analyze the top 10 handles in the logs based on the [basic handle log analysis method](https://developer.huawei.com/consumer/en/doc/doccenter-app-quality/bpta-stability-fdleak-fault-mode-overreview#section9627141273). If the number of dmabuf handles is the largest, the current handle leak can be identified as a dmabuf handle leak.

```
Leaked fd Top 10:
32698	dmabuf
10	eventpoll
8	eventfd
8	pipe
7	socket
5	/data/storage/el2/base/files/hiappevent/databases/ap*ev*nt.db
5	/data/storage/el2/base/files/hiappevent/databases/ap*ev*nt.db-dwr
5	/data/storage/el2/base/files/hiappevent/databases/ap*ev*nt.db-wal
3	/dev/null
3	/sys/kernel/debug/tracing/trace_marker
```

As a special type of handle, dmabuf has detailed maintenance and debugging information about the process, as shown below:

```
Process 	pid     	fd      	size_bytes	ino     	exp_pid 	exp_task_comm	buf_name	exp_name	buf_type	leak_type	ahost-cpid	ahost-iova	ahost-usage	
xample.dfx_test	28812   	67      	130965504	7899    	28812   	xample.dfx_test	srcImageSize-7008x4672-pixelMapSize-7008x4672-streamsize-3422437-mimetype-jpeg	mm_heap_helpers	pixelmap	pixelmap	28812   	0       	0       	
xample.dfx_test	28812   	69      	130965504	5397    	37152   	xample.dfx_test	srcImageSize-7008x4672-pixelMapSize-7008x4672-streamsize-32188836-mimetype-png	mm_heap_helpers	pixelmap	pixelmap	28812   	0       	0       	
xample.dfx_test	28812   	71      	130965504	7900    	28812   	xample.dfx_test	srcImageSize-7008x4672-pixelMapSize-7008x4672-streamsize-3422437-mimetype-jpeg	mm_heap_helpers	pixelmap	pixelmap	28812   	0       	0       	
xample.dfx_test	28812   	73      	130965504	7901    	28812   	xample.dfx_test	srcImageSize-7008x4672-pixelMapSize-7008x4672-streamsize-3422437-mimetype-jpeg	mm_heap_helpers	pixelmap	pixelmap	28812   	0       	0       	
xample.dfx_test	28812   	76      	147456  	7902    	28812   	xample.dfx_test	srcImageSize-192x192-pixelMapSize-192x192-streamsize-5386-mimetype-png	mm_heap_helpers	pixelmap	pixelmap	28812   	0       	0       	
xample.dfx_test	28812   	77      	131563520	5398    	1428    	allocator_host	srcImageSize-7008x4672-pixelMapSize-7008x4672-streamsize-3422437-mimetype-jpeg	mm_heap_helpers	pixelmap	pixelmap	28812   	0       	0       	
xample.dfx_test	28812   	80      	130965504	8829    	37152   	xample.dfx_test	srcImageSize-7008x4672-pixelMapSize-7008x4672-streamsize-32188836-mimetype-png	mm_heap_helpers	pixelmap	pixelmap	28812   	0       	0
```

You can refer to [Analyzing Basic DMA Memory Logs](https://developer.huawei.com/consumer/en/doc/doccenter-app-quality/bpta-stability-dmaleak-fault-mode-overreview#section170311436201) to find suspicious dmabuf handles and analyze the corresponding components and associated service scenarios to narrow down the scope of the check.

After obtaining the stack logs by referring to [Methods of Obtaining Handle Stack Logs](https://developer.huawei.com/consumer/en/doc/doccenter-app-quality/bpta-stability-fdleak-fault-mode-overreview#section4734165151217), you can perform the following steps to analyze the logs and locate the leak point:

1. Click **Open File** in area 1 in the following figure to import the handle stack logs.
2. Click **VM:others**, as shown in area 2 in the following figure. This corresponds to the dmabuf handle information.
3. Click **Call Trees** in area 3 in the following figure to view the handle application call stack.
4. Click **Created & Existing** in area 4 in the following figure to filter out the handles that have been applied for but not released and their call stacks.
5. Find the dmabuf handle that fails to be applied for and its call stack, as shown in areas 5 and 6 in the following figure.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/bd/v3/01jBZPYyS2eWjrajPdUjnQ/en-us_image_0000002795404692.png?HW-CC-KV=V1&HW-CC-Date=20261205T130731Z&HW-CC-Expire=31536000000&HW-CC-Sign=3C528E6B827869F56E8869FB253E7394E877434B28771BB705A526583EC7EC2F)

**Problem analysis in the development state**

If a dmabuf handle leak occurs in your app, you are advised to use the Allocation function of the Profiler tool in DevEco Studio to capture the abnormal increase points of handles.

1. After confirming that the issue is a handle leak, you can use the Allocation function of the Profiler tool in DevEco Studio to capture the number of handles and application call stack. For details, see [Memory Analysis: Allocation](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-insight-session-allocations).
2. After the recording starts, continuously try to reproduce the scenario where a handle leak occurred.
3. After the recording is complete, locate the handle leak point by referring to the preceding analysis approach in the O&M state.

#### Case: dmabuf Handle Leak

This case simulates a leak fault caused by a large number of unreleased dmabuf handles. After detecting a handle leak in the app, the system manages and controls the app in the background. When the app is opened again, the app is cold started.

**Problem case analysis in the O&M state**

If you encounter this issue in the O&M state, perform the following steps for analysis:

1. By subscribing to [resource leak events](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/resource-leak-events), developers can obtain the handle leak log **/data/storage/el2/log/resourcelimit/RESOURCE_OVERLIMIT_XXXX_XXXX.log** from the sandbox when a handle leak occurs in the app.
2. Analyze the following basic maintenance and debugging logs by referring to [Methods of Analyzing Basic Handle Logs](https://developer.huawei.com/consumer/en/doc/doccenter-app-quality/bpta-stability-fdleak-fault-mode-overreview#section9627141273). It can be confirmed that the type of the leaked handle is dmabuf.
  ```
  Leaked fd Top 10:
  32698	dmabuf
  10	eventpoll
  8	eventfd
  8	pipe
  7	socket
  5	/data/storage/el2/base/files/hiappevent/databases/ap*ev*nt.db
  5	/data/storage/el2/base/files/hiappevent/databases/ap*ev*nt.db-dwr
  5	/data/storage/el2/base/files/hiappevent/databases/ap*ev*nt.db-wal
  3	/dev/null
  3	/sys/kernel/debug/tracing/trace_marker
  ```
3. If the handle stack is obtained, you can analyze it according to the steps provided in [Problem Analysis](#section158103411211). Click area 1 in the following figure to import the handle stack file, and then click area 2 to area 4 in sequence to filter out the leaked call stacks, as shown in areas 5 and 6 in the following figure.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/cc/v3/XEsvjzl4SE2fLcnh4z32IQ/en-us_image_0000002824004669.png?HW-CC-KV=V1&HW-CC-Date=20261205T130731Z&HW-CC-Expire=31536000000&HW-CC-Sign=5E621EE17167B94292BA9EC74389250AD119226CCCE3041274AAF1AE8B10918E)
4. Analyze the code snippet pointed to by the call stack. It is found that the **InitLeak()** function of the app is cyclically calling the **ResourceFactory::CreateResource()** function, and then enters the **DmaBufResource::Acquire()** function to apply for a dmabuf handle, which is not released. As a result, the handle is leaked. The code snippet pointed to by the call stack is shown in the following figure.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2b/v3/9X2D0E68SWSdAIKFspBcJw/en-us_image_0000002795404666.png?HW-CC-KV=V1&HW-CC-Date=20261205T130731Z&HW-CC-Expire=31536000000&HW-CC-Sign=6E96A30624FB9DAC1727DC901504818AD7850580BC2E94EAA64EBDC2ABE9442B)
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/59/v3/y3UEJYNYRtauXdL7j73obA/en-us_image_0000002795404686.png?HW-CC-KV=V1&HW-CC-Date=20261205T130731Z&HW-CC-Expire=31536000000&HW-CC-Sign=83E5DADEAACEC86BC4610794439C2D0D6161D62B6B78AAC6F27DA9FA4A36B0EF)

**Problem case analysis in the development state**

If you encounter this issue in the development state, perform the following steps for analysis:

1. Complete the recording according to the steps provided in the problem analysis in the development state in [Problem Analysis](#section158103411211), and click the areas 1 and 2 in the following figure in sequence. You can find the application call stack of the leaked handle in area 3.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9d/v3/PQilwlo8SgCEb3y09hVmjA/en-us_image_0000002823964683.png?HW-CC-KV=V1&HW-CC-Date=20261205T130731Z&HW-CC-Expire=31536000000&HW-CC-Sign=CC203385C160F15A4FC5EFAA961E2A17A6838ABE7DD54E00875A7F8C7C7A85E5)
2. Analyze the code snippet pointed to by the call stack. It is found that the **InitLeak()** function of the app is cyclically calling the **ResourceFactory::CreateResource()** function, and then enters the **DmaBufResource::Acquire()** function to apply for a dmabuf handle, which is not released. As a result, the handle is leaked. The code snippet pointed to by the call stack is shown in the following figure.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ce/v3/v7DzghIbR9iXWCQKS0l9zQ/en-us_image_0000002824004663.png?HW-CC-KV=V1&HW-CC-Date=20261205T130731Z&HW-CC-Expire=31536000000&HW-CC-Sign=7E854CD509CEFD38795D702BE4CD2CB7509B5180A52BA74786DC0E4006D42B12)
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a6/v3/1sTuEPJhTY6gUc7CLZRL_A/en-us_image_0000002824004643.png?HW-CC-KV=V1&HW-CC-Date=20261205T130731Z&HW-CC-Expire=31536000000&HW-CC-Sign=B3A3355F5D1CDCEA7B5D893214B1B0AD5BF8C089777E8F1B1392F98A81256989)

**Handling suggestion**

- Follow the RAII principle and manage resources based on the object lifecycle.
- Ensure that all control flow paths execute resource cleanup code. Preferentially use language features to ensure resource release.
- Use functions related to the NativeBuffer class in a standardized manner. After creating a NativeBuffer instance, manage it strictly based on its lifecycle. Ensure that the destruction or release API is correctly called when the buffer data is no longer needed.
- Release PixelMap resources in a timely manner after use. PixelMap is typically used extensively. Therefore, when image data no longer needs to be rendered or processed, the release API should be called immediately.
