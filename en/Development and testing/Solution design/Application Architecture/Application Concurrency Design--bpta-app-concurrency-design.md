---
title: "Application Concurrency Design"
source: https://developer.huawei.com/consumer/en/doc/doccenter-architecture/bpta-app-concurrency-design
fileName: bpta-app-concurrency-design
lang: en
section: "Development and testing > Solution design > Application Architecture "
updated: "2026-11-23 13:48:26"
---
# Application Concurrency Design

#### Overview

ArkTS is the development language of HarmonyOS apps. It maintains the basic syntax style of TypeScript (TS) and enhances static check to improve code standardization. In addition, it enhances some features based on TypeScript to improve development experience and execution efficiency, especially the concurrency capability.

This section is intended for HarmonyOS app designers or developers. It describes the typical scenarios that may occur during the app concurrency design and recommended solutions, and provides the key points and reference cases.

#### Typical Service Scenarios

In HarmonyOS app development, you can reference the following typical scenarios to design concurrent service solutions for apps.

|  |  |  |  |
| --- | --- | --- | --- |
| No. | Scenario | Scenario Name | Description |
| 1 | Concurrency capability selection | [Concurrent execution of time-consuming tasks](#section15392153922413) | Independent time-consuming tasks are executed in an independent child thread. TaskPool is recommended. |
| 2 | [Concurrent execution of resident tasks](#section76941238135110) | Resident time-consuming tasks are executed in an independent child thread. Worker is recommended. |  |
| 3 | [Memory sharing concurrency service](#section196265243512) | Memory sharing concurrency services are developed. TaskPool and Worker APIs are recommended. |  |
| 4 | [Concurrent execution of continuous tasks](#section484614505514) | Continuous tasks do not exclusively occupy threads. TaskPool is recommended. |  |
| 5 | Concurrent task management | [Associated execution of multiple tasks (serial dependency)](#section843404931116) | Tasks executed in sequence should not be executed concurrently. |
| 6 | [Associated execution of multiple tasks (tree dependency)](#section154701412191218) | Tasks are scheduled after their dependencies are executed. |  |
| 7 | [Synchronous waiting for results of multiple tasks (task group)](#section13759133112128) | Subsequent operations can be performed only after all the execution results of multiple tasks are returned. |  |
| 8 | [Priority-based scheduling of multiple tasks](#section873704510120) | Different priorities are set for different tasks. |  |
| 9 | [Delayed task scheduling](#section18304175813129) | Task scheduling is delayed. |  |
| 10 | Inter-thread communication | [Inter-thread communication in the same language (ArkTS)](#section35851753051) | Describes the communication between ArkTS threads. |
| 11 | [Inter-thread communication across languages (C++ and ArkTS)](#section101785720619) | Describes the communication between C++ and ArkTS threads. |  |
| 12 | [Inter-thread module sharing (singleton mode)](#section19259192873) | Describes the scenario where an intra-process singleton is used. |  |
| 13 | [Inter-thread immutable data sharing](#section154816558122) | Describes the scenario where immutable data is shared. |  |
| 14 | [Producer-consumer pattern](#section9833163071612) | Describes the scenario where the producer-consumer pattern is used. |  |

#### Architecture of the Concurrency Capability

#### Overview

The concurrency capability framework is as follows.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/54/v3/vXl5Jmy9ThqpULoX1jzPcg/en-us_image_0000002795564930.png?HW-CC-KV=V1&HW-CC-Date=20261205T130646Z&HW-CC-Expire=31536000000&HW-CC-Sign=14D50B0A34CC38971D5BD5361FF029229B1A4F6B830ED098AD2E0B9658C388B7)

- Main thread: executes UI services, lightweight operations, and single I/O tasks. It shares the system I/O thread pool with other ArkTS threads and does not block the ArkTS threads.
- High-concurrency task pool: executes time-consuming tasks, encapsulates the task entry, and collects the module load. You do not need to manage the thread lifecycle manually.
- Worker thread: executes resident tasks, CPU-intensive tasks, and time-consuming tasks. The maximum number of threads is 64.
- FFRT task pool:
  1. System tasks: tasks distributed by the system to the FFRT thread, such as asynchronous I/O tasks.
  2. User tasks: Time-consuming C/C++ tasks created by developers, which support load balancing and thread lifecycle management.
- Pthread: applies C/C++ modules and executes time-consuming ArkTS-irrelevant tasks running in the background. The number of threads is not limited.

#### Differences Between the Concurrency Model and the Industry Model

#### Memory Sharing Concurrency Model

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ed/v3/o1YIP-jbTfuOqDU2InV4zA/en-us_image_0000002823964979.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T130646Z&HW-CC-Expire=31536000000&HW-CC-Sign=CA36F2993ECDEF309A1381C16A2D3A68A1B472270CC89EF90A86ECF68014C687)

The memory sharing model refers to the concurrency mechanism in which different threads share the memory and use locks to protect the critical area. For services that contain I/O operations or locks, multiple threads need to be started to execute different services to avoid blocking, as shown in the following figure.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a2/v3/a4DgwnutR5GtIbfRROMwMg/en-us_image_0000002824004967.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T130646Z&HW-CC-Expire=31536000000&HW-CC-Sign=6FB576C4432002A604118D9C189693038FB367CC133E7FF5EF93E18F7D44959D)

There are often hundreds of threads in an app, increasing scheduling overheads and memory usage.

#### ArkTS Concurrency Model

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2/v3/cVqwmZ79SoSOzSiS69xUBA/en-us_image_0000002824004965.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T130646Z&HW-CC-Expire=31536000000&HW-CC-Sign=C299AB0F302AF62D45ADDC7432C080D184F47E8E086C6F92EF3EC889D09D9B15)

ArkTS uses the thread model featuring memory isolation. Different threads communicate with each other through messages and run lock-free. I/O operations are distributed by the system to the background I/O task pool without blocking the ArkTS upper-layer logic, as shown in the following figure.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/48/v3/vgDnJcMhS6i-Oxo1iSH0Rg/en-us_image_0000002795404990.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T130646Z&HW-CC-Expire=31536000000&HW-CC-Sign=7BB69AE1CF9C7591056553F83A09E40B4F090DF583F783E24783DF3C60DA97A0)

Asynchronous I/Os do not block ArkTS threads, and the task pool and I/O thread pool are managed by the system, improving efficiency.

ArkTS supports the concurrency capabilities of TaskPool and Worker. The following describes their functionalities.

For details about the operation mechanism of TaskPool, see [TaskPool](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/taskpool-introduction). TaskPool provides an entry for distributing tasks to queues with different priorities. Its bottom layer manages a certain number of worker threads and obtains tasks from the queue for execution. Worker threads are automatically scaled based on the number of tasks and threads to ensure execution efficiency. Their capacity cannot be expanded indefinitely, and the maximum number of worker threads is the number of cores minus 1.

For details about the operation mechanism of Worker, see [Worker](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/worker-introduction). The Worker thread of an empty task is about 2 MB. Therefore, the number of threads must be controlled to avoid excessive memory.

#### Differences Between ArkTS and Traditional Memory Sharing Concurrency

According to the comparison of the preceding concurrency models, asynchronous I/O operations in ArkTS are distributed to the I/O task pool, ensuring non-blocking execution. While Java requires a large number of threads to block I/O operations.

Moreover, ArkTS uses the concurrency model that features memory isolation, in which objects cannot be shared across threads and inter-thread data communication is required. While Java can access objects of different threads and requires locks to protect thread data.

#### Concurrency Capability Selection

#### Overview

This section classifies common concurrency scenarios and provides corresponding solutions to HarmonyOS app development.

#### Concurrent Execution of Time-consuming Tasks

- Scenario
  During the implementation of an app service, if a relatively independent time-consuming task is executed in the main thread, the UI service of the main thread will be blocked, causing frame freezing and frame loss, which affects user experience. Therefore, independent time-consuming tasks should be executed in a separate child thread. Typical time-consuming tasks include CPU-intensive tasks, I/O-intensive tasks, and synchronization tasks.
  Common service scenarios are as follows.
  |  |  |  |  |  |
  | --- | --- | --- | --- | --- |
  | Scenario | Description | Scenario Type |  |  |
  | CPU-Intensive Task | I/O-Intensive Task | Synchronization Task |  |  |
  | Image/Video encoding and decoding | Encodes and decodes images or videos before displaying them. | **√** | **√** | **×** |
  | Compression/Decompression | Decompresses a local package or compresses a local file. | **√** | **√** | **×** |
  | JSON parsing | Serializes and deserializes JSON strings. | **√** | **×** | **×** |
  | Model operation | Performs model operations and analysis on data. | **√** | **×** | **×** |
  | Network download | Downloads resources, images, and files on an intensive network. | **×** | **√** | **×** |
  | Database operation | Saves chat records, page layout, and music list information to the database, or reads the database to display related information when the app is started for the second time. | **×** | **√** | **×** |
  The preceding service scenarios are independent time-consuming tasks that feature short task execution periods, fewer interactions with external systems, and limited input and output. These tasks can be distributed to background threads for execution. Using TaskPool can reduce development workload, avoid complex lifecycle management, and prevent thread flooding. You only need to add these independent tasks to the TaskPool queue and wait for the results.
- Solution
  ArkTS provides the concurrency capability of TaskPool, and can distribute independent time-consuming tasks to child threads for execution, to meet the concurrent execution requirements in the preceding service scenarios. You only need to perform the following three steps to complete concurrent task programming.
  Step 1: Encapsulate the task to be executed in a child thread into a function decorated by @Concurrent.
  Step 2: Distribute the task to the child thread through the task execution API of TaskPool.
  Step 3: After the asynchronous execution is complete, obtain the result in the host thread and perform subsequent processing.
- Key points
  1. Consider communication overhead when executing tasks in TaskPool.
    TaskPool uses the concurrency model featuring memory isolation and object transmission across threads has performance overhead. Therefore, the size of objects transferred between threads and the interaction frequency need to be controlled. (The typical time required for 200 KB is about 1 ms.)
  2. Ensure that tasks running in TaskPool are not blocked. Otherwise, their execution time will be excessively long. (Non-asynchronous execution must not exceed 3 minutes.)
    If the execution time of a task exceeds 3 minutes, the thread in the task pool is occupied. As a result, other tasks cannot be scheduled. In this case, the system reclaims these tasks.
    Asynchronous I/O operations, such as network download and file access, are distributed to the I/O thread pool and are not affected by the preceding rules.
  3. Ensure that tasks executed in TaskPool do not have context dependencies.
    TaskPool tasks execute on child threads with a context distinct from that of the host thread. Therefore, you must ensure task independence. Internal implementation dependencies should be passed via parameters or imported through [ArkTS modularization](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-runtime-module).
- Case reference
  ```
  import { BusinessError } from '@kit.BasicServicesKit';
  import { hilog } from '@kit.PerformanceAnalysisKit';
  import { taskpool } from '@kit.ArkTS';
  
  // ...
  @Concurrent
  async function foo(a: number, b: number) {
    return a + b;
  }
  
  function executeTaskPool() {
    taskpool.execute(foo, 1, 2).then((ret: Object) => { // Result processing
      hilog.info(DOMAIN, TAG, FORMAT, 'Return:' + ret);
    }).catch((err: BusinessError) => {
      hilog.error(DOMAIN, TAG, FORMAT, `taskpool execute error. Cause code: ${err.code},message: ${err.message}`);
    });
  }
  ```
- Differences from the industry solution
  The thread pool solution is used in the industry, which is the same as the TaskPool solution.
- Solution not recommended
  You are not advised to use Worker to implement independent time-consuming tasks.

#### Concurrent Execution of Resident Tasks

- Scenario
  During the implementation of app services, if there are continuous (more than 3 minutes) and low-concurrency resident tasks, you can use Worker to run the time-consuming logic in the background thread to avoid frame loss and frame freezing caused by blocking the main thread.
  Resident tasks refer to tasks that run longer than transient tasks, rather than tasks that can keep alive in the background. The lifecycle of a resident task may be the same as that of the main thread.
  Common service scenarios are as follows.
  |  |  |  |
  | --- | --- | --- |
  | Scenario | Description | Scenario Type |
  | Game platform scenario | Enables the child thread as the main logic thread of the game service. The UI thread is only responsible for rendering. | Resident task |
  | Production line hardware pressure test | Blocks the calling of hardware capability to perform the aging test. | Blocked task |
- Solution
  ArkTS provides the Worker concurrency capability and supports communication between worker threads and host threads. You need to proactively create and close the Worker thread.
  Step 1: Create a **Worker** object.
  Step 2: Bind the **Worker** object in the Worker thread and process the logic that needs to be executed in the child thread.
  Step 3: Enable the bidirectional communication and data processing between host thread and child thread.
- Key points
  1. Maintain the lifecycle of Worker proactively.
    Worker will not be destroyed once it is created. It will keep running if it is not in the task state, which wastes resources. Therefore, idle worker threads need to be terminated in a timely manner.
  2. Ensure that the number of child worker threads running at the same time does not exceed 64.
  3. Set callbacks of listening events of Worker.
    **onmessage**: event handler executed when the host thread receives a message sent by Worker created by the host thread. The handler is executed in the host thread.
    **onerror**: event handler executed when an exception occurs during Worker execution. The handler is executed in the host thread.
    **onmessageerror**: event handler executed in the host thread when the Worker object receives a message that cannot be serialized.
    **onexit**: event handler executed in the host thread when the Worker object is destroyed.
- Reference
  [@ohos.worker (Starting the Worker)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-worker)
- Differences from the industry solution
  Independent threads are used to execute resident tasks, consistent with the industry solution.
- Solution not recommended
  You are not advised to distribute resident tasks to TaskPool.

#### Memory Sharing Concurrency Service

- Scenario
  Most HarmonyOS apps are migrated from prototype apps developed using shared memory model languages (such as Java). You need to consider the differences between the thread model featuring memory isolation and shared memory model in the initial survey phase, and design the app architecture.
- Solution
  You are advised to use the TaskPool and Worker APIs for multithreaded concurrency development using ArkTS language.
  TaskPool applies to independent tasks. Tasks are executed in threads, and the thread lifecycle does not need to be concerned. To improve the thread pool scheduling efficiency, you are not advised to execute resident tasks.
  Worker applies to tasks that occupy threads for a long time. The thread lifecycle needs to be managed proactively.
- Key points
  If I/O operations are not frequently performed during app development, you do not need to enable the exclusive thread.
  In concurrency scenarios, pay attention to the differences in the thread model featuring memory isolation to ensure that child thread tasks are independent, and reduce external data interaction and performance overhead.
  If memory sharing is required, you can use the Node-API at the C++ layer or define a **Sendable** object to implement data sharing between threads.
- Differences from the industry solution
  In Java, concurrent multi-thread access typically relies on shared memory. In HarmonyOS app development, the thread model featuring memory isolation is used. Pay attention to their differences.
- Solution not recommended
  The granularity of concurrent tasks should be controlled to avoid frequent cross-thread interactions.

#### Concurrent Execution of Continuous Tasks

- Scenario
  During the implementation of an app service, if an independent time-consuming task that needs to run for a long time is executed in the main thread, the UI service will be blocked, causing frame freezing and frame loss, and affecting user experience. You should execute the independent continuous task in an independent child thread.
  Typical scenarios of continuous tasks are as follows.
  |  |  |
  | --- | --- |
  | Scenario | Description |
  | Periodic sensor data collection | Periodically collects sensor information (such as location and speed sensor information), and runs permanently during app running. |
  | Socket port information listening | Listens for socket data for a long time and responds irregularly. |
  These scenarios involve independent continuous tasks with extended execution periods and minimal external interaction. Once dispatched to background threads, these tasks need to respond periodically to retrieve results. Using TaskPool can reduce development workload, and avoid complex lifecycle management and thread flooding. You only need to add independent continuous tasks to the TaskPool queue and wait for the results.
- Solution
  ArkTS provides the TaskPool capability to concurrently execute continuous tasks in child threads. You only need to perform three steps to complete concurrent programming. The implementation is as follows:
  Step 1: Encapsulate the task that needs to be executed in a child thread into a function decorated with @Concurrent.
  Step 2: Distribute the task to the child thread through the continuous task execution API of TaskPool.
  Step 3: Receive data irregularly and return the data to the host thread for processing during task execution.
- Key points
  Unlike a blocking task, a continuous task runs for a long period of time, but does not block threads for a long time each time it is executed. Therefore, you are not advised to encapsulate tasks that require exclusive threads as continuous tasks.
- Case reference
  ```
  import { BusinessError } from '@kit.BasicServicesKit';
  import { hilog } from '@kit.PerformanceAnalysisKit';
  import { taskpool } from '@kit.ArkTS';
  const DOMAIN = 0x0000;
  const TAG = 'ConcurrencyCapabilitySelection2';
  const FORMAT = '%{public}s';
  @Concurrent
  async function foo() {
    try {
      // Long listening and other tasks
      taskpool.Task.sendData();
    } catch (err) {
      hilog.error(0x0000, 'TAG', '%{public}s', `sendData failed. Cause code: ${err.code},message: ${err.message}`);
    }
  }
  
  function executeTaskPool() {
    let longTask: taskpool.LongTask = new taskpool.LongTask(foo);
    longTask.onReceiveData((msg: Object) => {
      // Listening callback
      hilog.info(DOMAIN, TAG, FORMAT, `onReceiveData, ${msg}`);
    });
  
    taskpool.execute(longTask).then(() => {
      hilog.info(DOMAIN, TAG, FORMAT, 'execute success');
    }).catch((err: BusinessError) => {
      hilog.error(DOMAIN, TAG, FORMAT, `taskpool execute error. Cause code: ${err.code},message: ${err.message}`);
    });
  }
  ```
- Differences from the industry solution
  The industry solution uses an independent thread pool, while HarmonyOS uses schedulable tasks.
- Solution not recommended
  You are not advised to use Worker to implement non-resident continuous tasks.
  A continuous task is an independent task that runs continuously for a long time, for example, listening for an event. Once the task is executed, any other input will not be received. Although Worker (recommended for resident background tasks) can also be used, TaskPool is preferred because it is more convenient and consumes fewer resources. For details, see [Implementation Characteristics Comparison Between Worker and TaskPool](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/taskpool-vs-worker#implementation-characteristics-comparison).

#### Concurrent Task Management

#### Overview

Currently, multiple task execution modes are available to manage the execution sequence and priority of tasks. This section classifies the scenarios where task execution modes need to be controlled and describes the HarmonyOS app development solution design specific to each scenario.

#### Associated Execution of Multiple Tasks (Serial Dependency)

- Scenario
  In the app service implementation, the serial queue mechanism is used to execute multiple tasks in a specific sequence to avoid concurrency and disorder. The serial queue ensures the task execution sequence and data consistency, prevents multithreaded competition and deadlock, simplifies multithreaded programming, and applies to scenarios where subsequent tasks depend on the completion of preceding tasks.
  Common service scenarios are as follows.
  |  |  |
  | --- | --- |
  | Scenario | Description |
  | API execution queue | Calls module APIs, with execution sequence requirements. |
  | Rendering instruction queue | Operates the DOM tree and performs rendering in sequence. |
  | Traversing program package during startup | Starts serial operations such as traversing mini program packages, clearing packages, and loading resources. |
- Solution
  You can use the **SequenceRunner** API of ArkTS to add multiple tasks to a serial queue so that the tasks can be executed in sequence. You can also create multiple serial queues for grouping management to meet the serial execution requirement in the foregoing scenario. The following steps describe how to create and execute a serial task queue.
  Step 1: Create tasks from task_1 to task_n that need to be executed in serial.
  Step 2: Create a **SequenceRunner**.
  Step 3: Add the tasks to **SequenceRunner** in sequence.
- Key points
  1. Do not use addDependency in tasks added to the serial queue.
    Additional task dependencies may cause serial queue conflicts. Even if the added dependencies comply with the serial queue sequence, they will be intercepted.
  2. Note that tasks added to the serial queue are also restricted by TaskPool.
    If a task in the serial queue fails to be executed or is canceled, subsequent tasks will still be executed.
- Case reference
  ```
  import { BusinessError } from '@kit.BasicServicesKit';
  import { hilog } from '@kit.PerformanceAnalysisKit';
  import { taskpool } from '@kit.ArkTS';
  // ...
  @Concurrent
  function additionDelay(delay: number): void {
    let start: number = new Date().getTime();
    while (new Date().getTime() - start < delay) {
      continue;
    }
  }
  
  @Concurrent
  function waitForRunner(resString: string): string {
    return resString;
  }
  
  async function seqRunner() {
    let result: string = '';
    let task1: taskpool.Task = new taskpool.Task(additionDelay, 300);
    let task2: taskpool.Task = new taskpool.Task(additionDelay, 200);
    let task3: taskpool.Task = new taskpool.Task(additionDelay, 100);
    let task4: taskpool.Task = new taskpool.Task(waitForRunner, 50);
  
    let runner: taskpool.SequenceRunner = new taskpool.SequenceRunner();
    runner.execute(task1).then(() => {
      result += 'a';
    }).catch((err: BusinessError) => {
      hilog.error(DOMAIN, TAG, FORMAT, `taskpool execute error. Cause code: ${err.code},message: ${err.message}`);
    });
  
    runner.execute(task2).then(() => {
      result += 'b';
    }).catch((err: BusinessError) => {
      hilog.error(DOMAIN, TAG, FORMAT, `taskpool execute error. Cause code: ${err.code},message: ${err.message}`);
    });
  
    runner.execute(task3).then(() => {
      result += 'c';
    }).catch((err: BusinessError) => {
      hilog.error(DOMAIN, TAG, FORMAT, `taskpool execute error. Cause code: ${err.code},message: ${err.message}`);
    });
  
    await runner.execute(task4).catch((err: BusinessError) => {
      hilog.error(DOMAIN, TAG, FORMAT, `taskpool execute error. Cause code: ${err.code},message: ${err.message}`);
    });
    hilog.info(DOMAIN, TAG, FORMAT, 'SequenceRunner: result is :' + result);
  }
  ```
- Differences from the industry solution
  There is no unified specification in the industry for processing after a task in a serial queue fails to be executed.
  In the current HarmonyOS app development, even if a task fails to be executed, subsequent tasks still continue to be executed. If subsequent tasks depend on the output of the previous task, you need to handle the exception when the task fails.

#### Associated Execution of Multiple Tasks (Tree Dependency)

- Scenario
  The task dependency mechanism is used to manage the execution sequence of concurrent tasks. You can specify a task to be executed only after another task is complete, thereby building a complex task execution process. Task dependencies help control the dependencies between tasks to ensure that tasks are executed in the expected sequence. In TaskPool, task dependency is implemented through [addDependency()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-taskpool#adddependency11) and [removeDependency()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-taskpool#removedependency11).
  Common service scenarios are as follows.
  |  |  |  |  |  |
  | --- | --- | --- | --- | --- |
  | Scenario | Description | Scenario Type |  |  |
  | CPU-Intensive Task | I/O-Intensive Task | Synchronization Task |  |  |
  | Image decoding | Parses a large image, splits the large image data into *n* copies, executes the data in *n* tasks, and processes and returns the result through a task on which the *n* tasks depend. | **√** | **√** | **×** |
  | Database operation | Executes task A after the result of task B is obtained. After task B is executed, the result is updated to the database. After obtaining the result of task B from the database, task A that depends on task B will be executed. | **×** | **√** | **×** |
  | Network download | Task A downloads data, and task B processes the data. The execution of task B depends on the result of task A. | **×** | **√** | **×** |
- Solution
  TaskPool provides the [addDependency()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-taskpool#adddependency11) and [removeDependency()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-taskpool#removedependency11) APIs to set task dependencies. By default, tasks do not depend on each other.
  TaskPool maintains the task dependency list and calls [addDependency()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-taskpool#adddependency11) or [removeDependency()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-taskpool#removedependency11) to update the list. You can query the list before task execution. If a task depends on other tasks, the task waits until the dependent tasks are complete. If a task is depended on by other tasks, the dependent tasks are added to the queue after the task is complete.
- Key points
  1. Set task dependency properly. If the execution of two tasks does not depend on the result of each other, you do not need to set the dependency.
  2. When setting the dependency, ensure that a high-priority task does not depend on a low-priority task. Otherwise, the priority setting of the high-priority task may become invalid.
  3. Consider the interaction among task dependencies, task groups and serial queues.
    - Dependencies cannot be set for tasks that have been executed.
    - Dependencies cannot be set for tasks within the same task group.
    - Dependencies cannot be set for tasks in a serial queue.
    - Tasks with dependencies cannot be executed again after being executed.
    - Tasks with dependencies cannot be added to the same task group.
    - Tasks with dependencies cannot be added to a serial queue.
- Case reference
  ```
  import { taskpool } from '@kit.ArkTS';
  import { hilog } from '@kit.PerformanceAnalysisKit';
  import { BusinessError } from '@kit.BasicServicesKit';
  
  // ...
  @Concurrent
  function updateSAB(args: Uint32Array) {
    if (args[0] == 0) {
      args[0] = 100;
      return 100;
    } else if (args[0] == 100) {
      args[0] = 200;
      return 200;
    } else if (args[0] == 200) {
      args[0] = 300;
      return 300;
    }
    return 0;
  }
  
  function executeTaskPool() {
    let sab = new SharedArrayBuffer(20);
    let typedArray = new Uint32Array(sab);
    let task1 = new taskpool.Task(updateSAB, typedArray);
    let task2 = new taskpool.Task(updateSAB, typedArray);
    let task3 = new taskpool.Task(updateSAB, typedArray);
    try {
      task1.addDependency(task2);
      task2.addDependency(task3);
    } catch (err) {
      hilog.error(DOMAIN, TAG, FORMAT, `sendData failed. Cause code: ${err.code},message: ${err.message}`);
    }
  
    taskpool.execute(task1).then((res: object) => {
      hilog.info(DOMAIN, TAG, FORMAT, 'taskpool:: execute task1 res: ' + res);
    }).catch((err: BusinessError) => {
      hilog.error(DOMAIN, TAG, FORMAT, `taskpool execute error. Cause code: ${err.code},message: ${err.message}`);
    });
  
    taskpool.execute(task2).then((res: object) => {
      hilog.info(DOMAIN, TAG, FORMAT, 'taskpool:: execute task2 res: ' + res);
    }).catch((err: BusinessError) => {
      hilog.error(DOMAIN, TAG, FORMAT, `taskpool execute error. Cause code: ${err.code},message: ${err.message}`);
    });
  
    taskpool.execute(task3).then((res: object) => {
      hilog.info(DOMAIN, TAG, FORMAT, 'taskpool:: execute task3 res: ' + res);
    }).catch((err: BusinessError) => {
      hilog.error(DOMAIN, TAG, FORMAT, `taskpool execute error. Cause code: ${err.code},message: ${err.message}`);
    });
  }
  ```
- Differences from the industry solution
  Most task dependency mechanisms implemented in the industry are similar to that of TaskPool.

#### Synchronous Waiting for Results of Multiple Tasks (Task Group)

- Scenario
  Multiple tasks are executed concurrently. After all tasks are completed, a complete result is returned. If any task fails or is canceled, the entire task result will be considered as a failure.
  |  |  |  |
  | --- | --- | --- |
  | Scenario | Description | Scenario Type |
  | Parsing images to generate histograms | For concurrent acceleration, an image is split into multiple **ArrayBuffers** for parsing, and the parsing results are returned and concatenated into a complete histogram for rendering. | CPU-intensive task |
- Solution
  Currently, the task group capability is provided by the **TaskPool** module. The following uses the histogram generated from an image as an example.
  Step 1: Define a **@Concurrent** function, and encapsulate the parsing logic of the **ArrayBuffer** that carries the image data into a concurrent function.
  Step 2: Traverse the **ArrayBuffer**, construct a concurrent parsing task for each **ArrayBuffer**, and add these tasks to the task group.
  Step 3: Execute the task group using **TaskPool**, and execute the histogram concatenation logic or exception handling logic in the callback function.
- Key points
  1. Ensure that tasks in a task group achieve the same objective and output the same result.
  2. Do not use a task group when tasks that complete first are prioritized for processing, because the result of the task group is returned only after all tasks are executed.
- Case reference
  ```
  import { BusinessError } from '@kit.BasicServicesKit';
  import { hilog } from '@kit.PerformanceAnalysisKit';
  import { taskpool } from '@kit.ArkTS';
  
  // ...
  // Define asynchronous tasks
  @Concurrent
  function imageProcessing(arrayBuffer: ArrayBuffer): ArrayBuffer {
    // Here add business logic, the input is ArrayBuffer, and the output is an ArrayBuffer storing the parsed results.
    let message: ArrayBuffer = arrayBuffer;
    return message;
  }
  
  let taskGroup: taskpool.TaskGroup = new taskpool.TaskGroup();
  let TASK_POOL_CAPACITY: number = 10;
  
  function histogramStatistic(pixelBuffer: ArrayBuffer): void {
    // Add tasks to the task group
    let byteLengthOfTask: number = pixelBuffer.byteLength / TASK_POOL_CAPACITY;
    for (let i = 0; i < TASK_POOL_CAPACITY; i++) {
      let dataSlice: ArrayBuffer = (i === TASK_POOL_CAPACITY - 1) ? pixelBuffer.slice(i * byteLengthOfTask) :
      pixelBuffer.slice(i * byteLengthOfTask, (i + 1) * byteLengthOfTask);
      let task: taskpool.Task = new taskpool.Task(imageProcessing, dataSlice);
      try {
        taskGroup.addTask(task);
      } catch (err) {
        hilog.error(DOMAIN, TAG, FORMAT, `addTask failed. Cause code: ${err.code},message: ${err.message}`);
      }
    }
    try {
      taskpool.execute(taskGroup, taskpool.Priority.HIGH).then((res: Object[]): void | Promise<void> => {
        // Result data processing
        hilog.info(DOMAIN, TAG, FORMAT, `res:${res}`);
      }).catch((error: BusinessError) => {
        hilog.error(DOMAIN, TAG, FORMAT, `taskpool excute error: ${error}`);
      });
    } catch (error) {
      hilog.error(DOMAIN, TAG, FORMAT, `taskpool excute error: ${error}`);
    }
  }
  ```

#### Priority-based Scheduling of Multiple Tasks

- Scenario
  Priority reflects the importance of a task in the current service scenario. In concurrent scenarios, the resources of the system and thread pool are limited. In this case, the system allocates more resources to high-priority tasks to ensure timeliness, while the scheduling of low-priority tasks is delayed. Therefore, TaskPool provides a multi-task priority scheduling mechanism to help you set priorities based on service scenarios.
  Common service scenarios are as follows.
  |  |  |  |  |  |
  | --- | --- | --- | --- | --- |
  | Scenario | Description | Scenario Type |  |  |
  | CPU-Intensive Task | I/O-Intensive Task | Timeliness |  |  |
  | High-resolution image data processing (500 ms) | When an input or beautified image is taken, the image data is processed in TaskPool and returned to the main thread for rendering within a certain millisecond. To ensure the timeliness of tasks and avoid affecting user experience, you can set a high priority to ensure that tasks are scheduled first. | **√** | **×** | **√** |
  | Log flushing | Service log information is written to files or databases. This operation has a lower priority. | **×** | **√** | **×** |
- Solution
  TaskPool provides four priority attributes: **HIGH**, **MEDIUM**, **LOW**, and **IDLE**.
  Currently, only **taskpool.Task** supports priority setting. The default priority is **MEDIUM**. You can call **taskpool.execute()** to explicitly specify the priority.
  TaskPool schedules high-priority, medium-priority, and low-priority tasks in the ratio of 5:5:1. Specifically, a medium-priority task is executed after five high-priority tasks, and a low-priority task is executed after five medium-priority tasks. This ratio is configured to ensure that high-priority tasks are executed first, medium-priority tasks are scheduled properly, and low-priority tasks are not ignored.
  The underlying priority mechanism is integrated with Quality of Service (QoS). Therefore, the three attributes correspond to different thread priorities. High-priority tasks are preferentially scheduled in the TaskPool queue and obtain more system resources during CPU scheduling.
  The **IDLE** [priority](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-taskpool#priority) is used to mark time-consuming tasks (such as data synchronization and backup) that need to be run in the background, and is the lowest priority. Tasks marked with **IDLE** are executed only when all threads are idle and occupy only one thread for execution.
- Key points
  1. Set the number of high-priority tasks properly. If there are too many high-priority tasks in a specific scenario, the task pool cannot effectively distinguish the priorities. As a result, priority scheduling may be degraded to execution based on the enqueue sequence. In addition, high-priority tasks preempt system resources, affecting the execution of other threads and apps.
  2. Allocate priorities when depending on the execution of multiple tasks. This prevents high-priority tasks from depending on low-priority ones, that is, priority inversion.
- Case reference
  ```
  import { BusinessError } from '@kit.BasicServicesKit';
  import { hilog } from '@kit.PerformanceAnalysisKit';
  import { taskpool } from '@kit.ArkTS';
  
  // ...
  function executeTaskPool(bufferArray: ArrayBuffer): void {
    taskpool.execute(execColorInfo, bufferArray, taskpool.Priority.HIGH).catch((error: BusinessError) => {
      hilog.error(DOMAIN, TAG, FORMAT, `taskpool excute error: ${error}`);
    });
  }
  
  @Concurrent
  async function execColorInfo(bufferArray: ArrayBuffer): Promise<ArrayBuffer> {
    if (!bufferArray) {
      return new ArrayBuffer(0);
    }
    const newBufferArr = bufferArray;
    let colorInfo = new Uint8Array(newBufferArr);
    let PIXEL_STEP = 2;
    for (let i = 0; i < colorInfo?.length; i += PIXEL_STEP) {
      // data processing
    }
    hilog.info(0x0000, 'ConcurrentTaskManagement4', '%{public}s', `execColorInfo success`);
    return newBufferArr;
  }
  ```
- Differences from the industry solution
  The priority mechanism in the industry is similar to that in TaskPool.
- Solution not recommended
  You are not advised to set too many high priorities or improper priorities.

#### Delayed Task Scheduling

- Scenario
  During app service implementation, not all tasks need to be executed immediately. Some tasks need to be executed after a period of time.
  Common service scenarios are as follows.
  |  |  |
  | --- | --- |
  | Scenario | Description |
  | Delayed execution of cache services without affecting the cold start time | During app startup, there are a large number of low-priority tasks, such as resource download on the level-2 page. You need to set the execution time to 3 seconds to prevent the cold start from being affected. |
- Solution
  TaskPool provides the delayed execution capability, which is only supported by **taskpool.Task** currently. You only need to perform the following three steps to implement delayed execution.
  Step 1: Create a task.
  Step 2: Call **taskpool.executeDelayed**, and enter the following in sequence: delay time, task, priority (if it is left empty, **MEDIUM** is used by default).
  Step 3: Receive and process the data returned by the delayed task.
- Key points
  1. You are not advised to use delayed task scheduling unless necessary. In complex service scenarios, delayed task scheduling may cause result processing sequence problems, affecting the normal running of app services.
  2. You are not advised to delay multiple tasks to be executed at the same time. This may cause task queuing, which affects the execution of some tasks after the specified delay time.
- Case reference
  ```
  import { BusinessError } from '@kit.BasicServicesKit';
  import { hilog } from '@kit.PerformanceAnalysisKit';
  import { taskpool } from '@kit.ArkTS';
  
  // ...
  @Concurrent
  function concurrentTask(num: number): number {
    hilog.info(0x0000, 'TAG', '%{public}s', 'Add the task that needs to be executed with delay');
    return num;
  }
  
  function executeTaskPool() {
    // create a task
    let task: taskpool.Task = new taskpool.Task(concurrentTask, 100);
    // Delayed execution of task
    taskpool.executeDelayed(3000, task, taskpool.Priority.HIGH).then((value: Object) => {
      // Processing delayed task results
      hilog.info(DOMAIN, TAG, FORMAT, 'taskpool result: ' + value);
    }).catch((err: BusinessError) => {
      hilog.error(DOMAIN, TAG, FORMAT, `taskpool execute error. Cause code: ${err.code},message: ${err.message}`);
    });
  }
  ```
- Differences from the industry solution
  Most solutions in the industry provide the task delay scheduling capability, which is similar to the task delay scheduling in TaskPool.
- Solution not recommended
  You are not advised to use delayed task scheduling unless necessary to prevent improper delay result processing.

#### Inter-Thread Communication

#### Overview

Inter-thread communication refers to data exchange between concurrent threads. It is supported by ArkTS, C++, and other programming languages. The following will describe the details of inter-thread communication in different languages.

#### Inter-Thread Communication in the Same Language (ArkTS)

- Scenario
  ArkTS threads include the main thread, TaskPool thread, and Worker thread. These threads can communicate with each other through different APIs.
  Common service scenarios are as follows.
  |  |  |
  | --- | --- |
  | **Scenario** | **Description** |
  | Host JS thread and TaskPool thread | TaskPool is used to distribute tasks to child threads. It applies to the scenario where a TaskPool subtask needs to communicate with the host thread. |
  | Host JS thread and Worker thread | Worker is used to start a child thread to execute tasks. It applies to the scenario where a Worker child thread needs to communicate with the host thread. |
  | Any two JS threads | Scenario where any two JS threads need to communicate with each other. |
- Solution
  |  |  |  |
  | --- | --- | --- |
  | **Cross-Thread Interaction Scenario** | **Communication Mode** | **Communication Priority** |
  | Host JS thread to TaskPool thread | After the parameters are passed, the task is distributed. Forward communication is not supported. | Supported. |
  | TaskPool thread to host JS thread | When the result is returned, **sendData** triggers the asynchronous callback of the host JS thread. The underlying implementation is **uv_async_send**. | Not supported. |
  | Host JS thread to Worker thread | **postMessage** and **onmessage** are used for asynchronous communication. | Not supported. |
  | Worker thread to host JS thread | Asynchronous mode: **postMessage** and **onmessage** are used for asynchronous communication. Synchronous mode: The worker thread can synchronously call the method registered by the host main thread and return the result. | Not supported. |
  | Any two JS threads | You can use **@ohos.emitter** to implement bidirectional asynchronous communication. | Supported. |
- Key points
  You are advised to use the TaskPool and Worker APIs for ArkTS thread communication.
- References
  [@ohos.worker (Starting the Worker)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-worker)
  [@ohos.taskpool (Starting the Task Pool)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-taskpool)
  [@ohos.events.emitter (Emitter)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-emitter)
- Differences from the industry solution
  The thread communication uses the message loop mechanism, consistent with that in the industry.

#### Inter-Thread Communication Across Languages (C++ and ArkTS)

- Scenario
  An ArkTS thread contains the ArkTS running environment that is made up of the main thread, TaskPool thread, and Worker thread. HarmonyOS allows you to develop C++ services using the Node-API and create threads at the C++ layer. Therefore, C++ threads need to communicate with ArkTS threads.
  Common service scenarios are as follows.
  |  |  |
  | --- | --- |
  | Scenario | Description |
  | ArkTS thread (ArkTS) and pthread | Communication between ArkTS thread (ArkTS) and pthread |
  | ArkTS thread (C++) and pthread | Communication between ArkTS thread (C++) and pthread |
  | Two pthreads | Communication between C++ threads |
- Solution
  |  |  |  |
  | --- | --- | --- |
  | **Cross-Thread Interaction Scenario** | **Communication Mode** | **Communication Priority** |
  | ArkTS thread (ArkTS) to pthread | Not supported. The communication between ArkTS and C++ is supported. | Not involved. |
  | Pthread to ArkTS thread (ArkTS) | **napi_threadsafe_function** is used. | Supported. |
  | Pthread to ArkTS thread (C++) |  |  |
  | ArkTS thread (C++) to pthread | Communication that can be customized. | Developer-defined behavior. |
  | Two pthreads |  |  |
- Case reference
  ```
  // napi_init.cpp
  struct CallbackData {
      napi_env env;
      napi_async_work asyncWork = nullptr;
      napi_threadsafe_function tsfn = nullptr;
      int32_t data = -1;
  };
  
  static void CallJs(napi_env env, napi_value jsCb, void *context, void *data) {
      CallbackData *callbackData = reinterpret_cast<CallbackData *>(data);
      napi_value global;
      assert(napi_get_global(env, &global) == napi_ok);
      napi_value number;
      assert(napi_create_int32(env, callbackData->data, &number) == napi_ok);
      assert(napi_call_function(env, global, jsCb, 1, &number, nullptr) == napi_ok);
  }
  static void NativeThread(void *data) {
      CallbackData *callbackData = reinterpret_cast<CallbackData *>(data);
      /* Cross-thread call */
      {
          assert(napi_acquire_threadsafe_function(callbackData->tsfn) == napi_ok);
  
          callbackData->data = 123456;
          napi_status status = napi_call_threadsafe_function(callbackData->tsfn, callbackData, napi_tsfn_blocking);
          assert(status == napi_ok);
      }
  }
  static void ThreadFinished(napi_env env, void *data, [[maybe_unused]] void *context) {
      CallbackData *callbackData = reinterpret_cast<CallbackData *>(data);
  
      assert(napi_release_threadsafe_function(callbackData->tsfn, napi_tsfn_release) == napi_ok);
      ;
      callbackData->asyncWork = nullptr;
      callbackData->tsfn = nullptr;
      delete callbackData;
  }
  static napi_value NativeCall(napi_env env, napi_callback_info info) {
      napi_value resourceName = nullptr;
      CallbackData *callbackData = new CallbackData;
      callbackData->env = env;
  
      napi_value jsCb = nullptr;
      size_t argc = 1;
  
      assert(napi_get_cb_info(env, info, &argc, &jsCb, nullptr, nullptr) == napi_ok);
      assert(argc == 1);
  
      assert(napi_create_string_utf8(env, "Call thread-safe function from c++ thread", NAPI_AUTO_LENGTH, &resourceName) ==
             napi_ok);
      napi_status status;
      status = napi_create_threadsafe_function(env, jsCb, nullptr, resourceName, 0, 1, callbackData, ThreadFinished,
                                               callbackData, CallJs, &(callbackData->tsfn));
      assert(status == napi_ok);
      return nullptr;
  }
  ```
  ```
  import { hilog } from '@kit.PerformanceAnalysisKit';
  import nativeModule from 'libentry.so';
  // ...
  @Component
  export struct InterThreadCommunication1 {
    build() {
      NavDestination() {
        Column() {
          Button($r('app.string.multithreaded_communication_title'))
            .width('100%')
            .onClick(() => {
              nativeModule.nativeCall((a: number) => {
                hilog.info(DOMAIN, TAG, FORMAT, 'Received data from thread-function: %{public}d', a);
              })
              hilog.info(DOMAIN, TAG, FORMAT, `click nativeCall success`);
            })
        }
        // ...
      }
      .title($r('app.string.multithreaded_communication_title'))
    }
  }
  ```
- Differences from the industry solution
  1. When Java threads communicate with C++ threads, JNI is used in the industry, which is similar to the Node-API mechanism.
  2. When Java threads communicate with C++ threads, C++ threads can directly call Java methods in attach mode. When developing a HarmonyOS app, you need to use napi_threadsafe_function for asynchronous communication.
- Solution not recommended
  You are not advised to add synchronization mechanisms such as wait at the C++ layer. Otherwise, problems such as suspension or frame loss may occur.

#### Inter-Thread Module Sharing (Singleton Mode)

- Scenario
  The initialization of the unique ArkTS instance of a process is complex and takes a long time. If initialization is performed in the main thread, the app startup time will be prolonged and the execution of the main thread will be blocked. Therefore, you are advised to initialize instances in ArkTS child threads. After the initialization is complete, the main thread can directly use the instance.
  Common service scenarios are as follows.
  |  |  |
  | --- | --- |
  | Scenario | Description |
  | SDK initialization | Call the **Init** function of the API in the ArkTS child thread to obtain a singleton object, and transfer the object to other ArkTS threads after the initialization is complete. |
- Solution 1
  Step 1: Use the C++ singleton mode for encapsulation with the JS shell at the upper layer, and perform initialization in the child thread.
  Step 2: Notify the main thread that the initialization is complete so the main thread can import and use the singleton instance.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/33/v3/ycIG6QCgTeWv9zjQ_xb7kQ/en-us_image_0000002823964977.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T130646Z&HW-CC-Expire=31536000000&HW-CC-Sign=63D82C1E8F58B54A0AA31931D7B4EB9F5E34DC9B970E978F08CAB1AB9D2EB6DB)
- Key points
  1. JS module object
    The exported object defined by the module is the object obtained by the user during import.
    JS functions in the JS module object are bound to the native static methods of the module using Node-API. When a JS function is called, the native static method will be used.
  2. Native instance
    The member module object **ExternalReference** is obtained by using **GetCurrentInstance** (standard singleton implementation) of the native class. The same module in the process specifies the same native singleton. This design is applicable to the native implementation of existing thread-safe C++ classes. Native member methods must be protected.
    The module object, even if it contains other JS members, is similar to a local variable, that is, it is not shared between threads.
  3. Native static method
    Native static methods are used to implement the native functionalities of the corresponding module. You can use **napi_get_cb_info** to obtain the **'this'** object of the JS binding function, use **'this'** to obtain the native instance bound to the JS module object, and then call the native member method corresponding to the native instance to implement the corresponding functionality.
    As mentioned above, non-thread-safe operations on global variables cannot be performed in method implementation.
  4. Lifecycle
    Module objects are destructed when the main thread exits.
    If refined control is required, you can bind **finalizeCallback** for management. When a thread object is reclaimed, the destructor method will be called.
- Case reference
  ```
  // napi_init.cpp
  class Singleton {
  public:
      static Singleton &GetInstance() {
          static Singleton instance;
          return instance;
      }
      static napi_value GetAddress(napi_env env, napi_callback_info info) {
          uint64_t addressVal = reinterpret_cast<uint64_t>(&GetInstance());
          napi_value napiAddress = nullptr;
          napi_create_bigint_uint64(env, addressVal, &napiAddress);
          return napiAddress;
      }
      static napi_value GetSetSize(napi_env env, napi_callback_info info) {
          std::lock_guard<std::mutex> lock(Singleton::GetInstance().numberSetMutex_);
          uint32_t setSize = Singleton::GetInstance().numberSet_.size();
          napi_value napiSize = nullptr;
          napi_create_uint32(env, setSize, &napiSize);
          return napiSize;
      }
      static napi_value Store(napi_env env, napi_callback_info info) {
          size_t argc = 1;
          napi_value args[1] = {nullptr};
          napi_get_cb_info(env, info, &argc, args, nullptr, nullptr);
          if (argc != 1) {
              napi_throw_error(env, "ERROR: ", "store args number must be one");
              return nullptr;
          }
          napi_valuetype type = napi_undefined;
          napi_typeof(env, args[0], &type);
          if (type != napi_number) {
              napi_throw_error(env, "ERROR: ", "store args is not number");
              return nullptr;
          }
          std::lock_guard<std::mutex> lock(Singleton::GetInstance().numberSetMutex_);
          uint32_t value = 0;
          napi_get_value_uint32(env, args[0], &value);
          Singleton::GetInstance().numberSet_.insert(value);
          return nullptr;
      }
  
  private:
      Singleton() {}                                    // Private constructor to prevent external instantiation of objects
      Singleton(const Singleton &) = delete;            // Do not copy the constructor
      Singleton &operator=(const Singleton &) = delete; // The assignment operator is prohibited
  
  public:
      std::unordered_set<uint32_t> numberSet_{};
      std::mutex numberSetMutex_{};
  };
  ```
  ```
  import { BusinessError } from '@kit.BasicServicesKit';
  import { hilog } from '@kit.PerformanceAnalysisKit';
  import { taskpool } from '@kit.ArkTS';
  import singleton from 'libentry.so';
  
  // ...
  @Concurrent
  function getAddress() {
    let address = singleton.getAddress();
    hilog.info(0x0000, 'TAG', '%{public}s', 'taskpool:: address is ' + address);
  }
  
  @Concurrent
  function store(a: number, b: number, c: number) {
    let size = singleton.getSetSize();
    hilog.info(0x0000, 'TAG', '%{public}s', 'set size is ' + size + ' before store');
    singleton.store(a);
    singleton.store(b);
    singleton.store(c);
    size = singleton.getSetSize();
    hilog.info(0x0000, 'TAG', '%{public}s', 'set size is ' + size + ' after store');
  }
  
  @Component
  export struct InterThreadCommunication2 {
    build() {
      NavDestination() {
        Column() {
          Button($r('app.string.singleton_pattern_title'))
            .width('100%')
            .onClick(() => {
              let address = singleton.getAddress();
              hilog.info(DOMAIN, TAG, FORMAT, `host thread address is ${address}`);
              let task1 = new taskpool.Task(getAddress);
              taskpool.execute(task1).catch((err: BusinessError) => {
                hilog.error(DOMAIN, TAG, FORMAT,
                  `taskpool execute error. Cause code: ${err.code},message: ${err.message}`);
              });
  
              let task2 = new taskpool.Task(store, 1, 2, 3);
              taskpool.execute(task2).catch((err: BusinessError) => {
                hilog.error(DOMAIN, TAG, FORMAT,
                  `taskpool execute error. Cause code: ${err.code},message: ${err.message}`);
              });
  
              let task3 = new taskpool.Task(store, 4, 5, 6);
              taskpool.execute(task3).catch((err: BusinessError) => {
                hilog.error(DOMAIN, TAG, FORMAT,
                  `taskpool execute error. Cause code: ${err.code},message: ${err.message}`);
              });
            })
        }
        // ...
      }
      .title($r('app.string.singleton_pattern_title'))
    }
  }
  ```
- Solution 2
  Step 1: Use the ArkTS object to define a singleton of the Sendable class, encapsulate the singleton into a shared module (intra-process sharing), and initialize the singleton in the child thread.
  Step 2: After the initialization is complete, notify the main thread of using the singleton object.
- Key points
  The sendable class must meet certain restrictions. For details, see [@Sendable Decorator](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-sendable#sendable-decorator).
- Case reference
  ```
  // Demo.ets
  "use shared"
  
  @Sendable
  export class Demo {
    private static instance: Demo;
  
    private constructor() {
    }
  
    public static getInstance(): Demo {
      if (!Demo.instance) {
        Demo.instance = new Demo();
      }
      return Demo.instance;
    }
  
    public init(): void {
      // initialization logic
    }
  }
  ```
  ```
  import { BusinessError } from '@kit.BasicServicesKit';
  import { hilog } from '@kit.PerformanceAnalysisKit';
  import { taskpool } from '@kit.ArkTS';
  import { Demo } from './Demo';
  const DOMAIN = 0x0000;
  const TAG = 'InterThreadCommunication3';
  const FORMAT = '%{public}s';
  @Concurrent
  function initSingleton(): void {
    let demo = Demo.getInstance();
    demo.init();
    hilog.info(0x0000, 'InterThreadCommunication3', '%{public}s', `initSingleton success`);
    // Notify the main thread that initialization is complete
  }
  
  async function executeTaskPool(): Promise<void> {
    let task = new taskpool.Task(initSingleton);
    await taskpool.execute(task).then(() => {
      hilog.info(0x0000, 'InterThreadCommunication3', '%{public}s', `executeTaskPool success`);
    }).catch((err: BusinessError) => {
      hilog.error(DOMAIN, TAG, FORMAT, `taskpool execute error. Cause code: ${err.code},message: ${err.message}`);
    });
  }
  ```
- Differences from the industry solution
  In the ClassLoader mechanism of Java, all types are static and unique. Therefore, classes can be easily imported and the singleton mode is supported. In HarmonyOS app development, the shared module is used to ensure that the class is loaded only once to ensure uniqueness.

#### Inter-Thread Immutable Data Sharing

- Scenario
  Sendable objects can be read and written by multiple threads after being sent to other TS threads. You need to use the asynchronous lock mechanism to manage the objects. To ensure data accuracy in multi-thread access, you can use the lock mechanism or change the object to read-only.
  The following are common service scenarios.
  |  |  |
  | --- | --- |
  | Scenario | Description |
  | Global environment variable sharing | Variables that do not need to be updated, such as the resource loading entry, configuration parameters, and global variables generated during app startup, can be frozen and shared to multiple ArkTS child threads. |
  | Immutable sharing of one-time products | The page layout data is generated by the service in phases using the worker thread. After being transmitted and cached in the UI thread, it cannot be modified and may be used as the input of UI rendering for multiple times. |
- Solution
  You can use freeze APIs to make the shared objects read-only.
  Step 1: Define the service logic and generate the required Sendable object.
  Step 2: Use the **Object.Freeze** API to freeze the object before sending it to other ArkTS threads.
  Step 3: Share the object with other ArkTS threads through the message communication mechanism of TaskPool or Worker.
- Key points
  Objects that have been frozen cannot be modified. If you try to modify them, an ArkTS exception will be thrown.
- Case reference
  The following uses global environment variable sharing as an example:
  ```
  import { hilog } from '@kit.PerformanceAnalysisKit';
  import { worker } from '@kit.ArkTS';
  import { freezeObj } from './freezeObj';
  // ...
  @Sendable
  export class GlobalConfig {
    // Some configuration properties and methods
    init() {
      // Initialization-related logic
      freezeObj(this) // Freeze the current object after initialization is completed.
    }
  }
  
  function executeTaskPool() {
    try {
      let globalConfig = new GlobalConfig();
      globalConfig.init();
      const workerInstance = new worker.ThreadWorker('entry/ets/workers/Worker.ets`', { name: 'Worker1' });
      workerInstance.postMessage(globalConfig);
      hilog.info(DOMAIN, TAG, FORMAT, `executeTaskPool success`);
    } catch (err) {
      hilog.error(DOMAIN, TAG, FORMAT, `postMessage failed. Cause code: ${err.code},message: ${err.message}`);
    }
  }
  ```
  ```
  // The worker file path is: entry/ets/workers/Worker.ets
  // Worker.ets
  import { MessageEvents, ThreadWorkerGlobalScope, worker } from '@kit.ArkTS';
  import { GlobalConfig } from '../pages/InterThreadCommunication4';
  import { hilog } from '@kit.PerformanceAnalysisKit';
  
  const workerPort: ThreadWorkerGlobalScope = worker.workerPort;
  workerPort.onmessage = (e: MessageEvents) => {
    let globalConfig: GlobalConfig = e.data;
    hilog.info(0x0000, 'TAG', '%{public}s', `globalConfig: ${globalConfig}`);
    // use the globalConfig object
  }
  ```
  ```
  // freezeObj.ts
  export function freezeObj(obj: any) {
    Object.freeze(obj);
  }
  ```
- Differences from the industry solution
  In the memory sharing model, Java or C++ objects are visible to different threads. Sendable objects can be used only after their references are sent to other threads.

#### Producer-Consumer Pattern

- Scenario
  The producer-consumer pattern has the following features:
  1. There can be one or more producers that concurrently produce data.
  2. Consumers can consume data one by one or concurrently.
  3. There is a data buffer. Producers store data in the buffer, and consumers obtain data from the buffer. When the buffer is full, producers stop producing data. When the buffer is empty, consumers go to sleep.
  Common service scenarios are as follows.
  |  |  |  |
  | --- | --- | --- |
  | Scenario | Description | Scenario Type |
  | Page preloading in a reading app | Each time a user turns a page or jumps to another page, multiple previous and next pages need to be preloaded. The loading requests of previous and next pages are cached in a loading queue, and the page layout parsing tasks in the queue are executed concurrently. | CPU-intensive task + I/O-intensive task |
  | Local file upload | A user uploads one or more files at a time in the main thread. The upload requests are stored in the upload queue, and files in the queue are uploaded to the cloud concurrently. | CPU-intensive task + I/O-intensive task |
- Solution
  The following uses the reading app scenario as an example:
  Step 1: Each time a user turns a page, the system generates preload requests for the previous and next pages.
  Step 2: Download the original data of multiple pages from the cloud through network APIs.
  Step 3: Parse page data concurrently through TaskPool to generate page objects, which describe the page layout and components.
  Step 4: Return the TaskPool execution result to the cache queue of the UI thread.
  Step 5: Render a page object in the cache queue, which is close to the current page.
- Key points
  1. If the page object is returned to the main thread and only its data is required, you can serialize the data and pass it between threads. If the page object references multiple custom objects, you need to define the page object as a Sendable object so that it can be completely returned to the UI thread.
  2. If the original data on the page is shared between TS threads, you can execute the download task in the UI thread (asynchronous concurrency, without blocking the UI thread). If the data is not shared between TS threads, execute the download task in the TaskPool worker thread.
  3. You are not advised to use the concurrent module to process logic in latency-sensitive scenarios. Concurrency can offload tasks from the UI thread to worker threads, but it may increase the latency (about 500 μs when tasks are not queued).
- Differences from the industry solution
  1. In the memory sharing model, Java or C++ objects are visible to different threads. In the inter-thread memory isolation model of ArkTS, objects are serialized (copied) when used by different threads. Sendable objects can be used only after their references are sent to other threads.
  2. The Sendable object has many constraints. You are advised to define only the objects that must be shared as Sendable objects. Common ArkTS objects hold the Sendable objects and connect the entire process.

#### Sample Code

- Multi-Thread Feature Using Sendable
