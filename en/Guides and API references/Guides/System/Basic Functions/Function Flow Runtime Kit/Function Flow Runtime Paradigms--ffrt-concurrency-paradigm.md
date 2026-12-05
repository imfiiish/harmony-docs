---
title: "Function Flow Runtime Paradigms"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/ffrt-concurrency-paradigm
fileName: ffrt-concurrency-paradigm
lang: en
section: "Guides and API references > Guides > System > Basic Functions > Function Flow Runtime Kit"
updated: "2026-12-02 11:52:42"
---
# Function Flow Runtime Paradigms

To cope with fixed task execution sequence, flexible priority-based scheduling, and complex task dependencies in actual services, Function Flow Runtime (FFRT) supports three paradigms: serial queue, concurrent queue, and task graph.

#### Serial Queue

The serial queue is often used for:

1. Sequential execution: The serial queue ensures that tasks are executed one by one in sequence, avoiding data inconsistency and errors caused by out-of-order execution.
2. Data security: The serial queue prevents multiple threads from competing for shared resources concurrently, ensuring data consistency and security.
3. Task scheduling: The serial queue can schedule the execution sequence of complex tasks. For example, it ensures that a task begins after the previous one completes when tasks with multiple dependencies are performed.
4. Simplified development: The serial queue is simpler and clearer compared with manual mutex management and synchronization. You only need to add tasks to the queue for automatic system scheduling and execution, simplifying development and debugging.
5. Resource management: The serial queue can limit the number of concurrent tasks and avoid resource competition and overload, optimizing system resource usage.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/39/v3/9hwrWfkFSxi61w49mPC_8A/en-us_image_0000002828549789.png?HW-CC-KV=V1&HW-CC-Date=20261205T130441Z&HW-CC-Expire=31536000000&HW-CC-Sign=C200D2662D3FCC112CF88D0D5E472FB175D3EDC440B873BBA7FD0530A2256F20)

For details about the development sample, see [Serial Queue (C)](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/ffrt-concurrency-serial-queue-c) or [Serial Queue (C++)](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/ffrt-concurrency-serial-queue-cpp).

#### Concurrent Queue

The concurrent queue is often used for:

1. Concurrency improvement: The concurrent queue allows concurrent execution of multiple tasks, fully utilizing the computing capability of the multi-core processor and significantly improving the concurrency and overall performance of the system.
2. Efficient resource utilization: The concurrent queue can allocate tasks to available CPU cores to optimize resource usage and reduce task waiting time and resource competition.
3. Flexible task scheduling: The concurrent queue can schedule tasks based on priorities and QoS to ensure that key tasks can be executed in a timely manner and improve the system response speed.
4. Resource impact prevention: The concurrent queue can set the maximum concurrency to avoid system resource impact caused by excessive concurrent tasks, ensuring system stability and performance.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/fe/v3/yjthDjOnRyWoREK2jMc6Bg/en-us_image_0000002828669717.png?HW-CC-KV=V1&HW-CC-Date=20261205T130441Z&HW-CC-Expire=31536000000&HW-CC-Sign=DE81218E36D5DE508BC4D1D063C5888C0A85A66DCF1111526E69B34D75FD466B)

For details about the development sample, see [Concurrent Queue (C)](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/ffrt-concurrency-concurrent-queue-c) or [Concurrent Queue (C++)](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/ffrt-concurrency-concurrent-queue-cpp).

#### Task Graph

The task graph is often used for:

1. Complex task dependency: In actual applications, tasks have complex dependencies among each other. The task graph represents task dependencies by using directed graphs to clearly manage and schedule tasks.
2. Dynamic task scheduling: The task graph can dynamically adjust task scheduling and dependencies and execution sequence according to the running conditions.
3. Concurrent task execution: The task graph allows multiple independent tasks to be executed concurrently, making full use of system computing resources and improving concurrency and execution efficiency.
4. Structured concurrency: The clear task lifecycles and dependencies in the task graph ensure that the creation and completion of concurrent tasks are explicit in the code structure, reducing the complexity and errors of concurrent programming.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/79/v3/XYyAO3PJT2aKuom7hVaoMw/en-us_image_0000002800269832.png?HW-CC-KV=V1&HW-CC-Date=20261205T130441Z&HW-CC-Expire=31536000000&HW-CC-Sign=4F1F7219931D0B147D95E9B6FD124AD4ABA8DDB3B32D58154CB3736F7C85BDAB)

For details about the development sample, see [Task Graph (C)](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/ffrt-concurrency-graph-c) or [Task Graph (C++)](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/ffrt-concurrency-graph-cpp).

#### Job Partner

Since API version 20, FFRT supports the Job Partner feature. The Job Partner concurrency paradigm is often used to solve the following scenarios:

1. **Multithreaded collaboration**: In many real-world applications, some functionalities must run in a specific environment, while others can run in any environment. This is when multithreaded collaboration is needed: certain functionalities run in thread A, then switch back to thread B, and finally return to thread A.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2d/v3/Jj2knfeNS_O5LD4S9-xnWw/en-us_image_0000002800109896.png?HW-CC-KV=V1&HW-CC-Date=20261205T130441Z&HW-CC-Expire=31536000000&HW-CC-Sign=451648310C1A63DF01A8DC6BC9E348FA009D5E7FF16D3CCA7BEA802C232DC1F7)
2. **Dynamic concurrent scheduling**: In some scenarios, the number of concurrent tasks fluctuates dynamically. By adjusting the number of workers dynamically, you can maximize performance and reduce scheduling overhead.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/85/v3/IeBVtXoKQAOqQVrq8tJ1eA/en-us_image_0000002828549791.png?HW-CC-KV=V1&HW-CC-Date=20261205T130441Z&HW-CC-Expire=31536000000&HW-CC-Sign=D9C62D5CC1F7B1AE0B9FACF2CE07B586D718EDCE9CACF43EF062EF5891C8C16B)
  The parameters in the figure are as follows:
  - job_num: number of submitted tasks.
  - partner_num: number of workers.
  - threshold: threshold for starting the worker.
  - ratio: ratio of the number of tasks to the number of workers.
  - max: maximum number of workers.

For details about the development example of the collaborative concurrency paradigm, see [Job Partner (C++)](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/ffrt-concurrency-job-partner-cpp).
