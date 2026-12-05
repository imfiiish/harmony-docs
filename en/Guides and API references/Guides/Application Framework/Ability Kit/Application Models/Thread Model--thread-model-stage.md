---
title: "Thread Model"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/thread-model-stage
fileName: thread-model-stage
lang: en
section: "Guides and API references > Guides > Application Framework > Ability Kit > Application Models"
updated: "2026-12-02 11:49:59"
---
# Thread Model

A thread is the basic unit for the operating system to perform computing and scheduling. It is an execution flow within a process and shares the resources of the process. A process can contain multiple threads.

#### Thread Type

There are three types of threads in the [stage model](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/ability-terminology#stage-model):

- Main thread
  - Draws the UI.
  - Manages the ArkTS engine instance of the main thread so that multiple UIAbility components can run on it.
  - Manages ArkTS engine instances of other threads, for example, using TaskPool to create or cancel tasks, and starting and terminating Worker threads.
  - Distributes interaction events.
  - Processes application code callbacks (event processing and lifecycle management).
  - Receives messages sent by the TaskPool and Worker threads.
- TaskPool Thread
  - Used for time-consuming operations and provides APIs for setting the scheduling priority and load balancing. It is recommended.
- Worker Thread
  - Used for time-consuming operations and supports inter-thread communication.
    For details about the operation mechanism, communication method, and usage of **TaskPool** and **Worker**, see [Comparison Between TaskPool and Worker](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/taskpool-vs-worker).
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/0/v3/QNO_PwVBR3miKDjlSjIpgQ/en-us_image_0000002800268580.png?HW-CC-KV=V1&HW-CC-Date=20261205T130412Z&HW-CC-Expire=31536000000&HW-CC-Sign=3AF4A63C623B27BC39453D334BFA5574E8A8FE8C64E2178B9512B87911A605AB)

- TaskPool manages the number of threads that can be created and their lifecycle. However, you need to maintain the lifecycle of Worker threads.
- Multiple components can exist in the same thread. For example, both UIAbility and UI components exist in the main thread. In the stage model, EventHub is used for data communication.
- To view thread information about an application process, run the hdc shell command to enter the shell CLI of the device, and then run the ps -p <pid> -T command, where <pid> indicates the process ID of the application.

#### Using EventHub for Intra-Thread Communication

[EventHub](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-application-eventhub) provides APIs for sending and processing events in threads, including subscribing to, unsubscribing from, and triggering events. [Using EventHub for Data Synchronization](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/uiability-data-sync-with-ui#using-eventhub-for-data-synchronization) describes the development procedure by using data synchronization between the UIAbility component and the UI as an example.
