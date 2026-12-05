---
title: "Memory Leak Faults Caused by JS Objects Being Held by the JS Side for a Long Time"
source: https://developer.huawei.com/consumer/en/doc/doccenter-app-quality/bpta-arkweb-oom-js-object-held-by-js-object
fileName: bpta-arkweb-oom-js-object-held-by-js-object
lang: en
section: "Best practices > Application Quality > Stability  > Stability Issue Analysis > Stability Fault Types > Memory Leak Fault Modes > ArkWeb OOM Fault Modes"
updated: "2026-11-23 13:54:13"
---
# Memory Leak Faults Caused by JS Objects Being Held by the JS Side for a Long Time

The ArkWeb V8 engine uses the garbage collection (GC) mechanism to ensure that the memory occupied by JavaScript objects is released after JavaScript code execution is complete. To deallocate memory in a timely manner during JavaScript code execution, you need to manage the lifecycle of JavaScript objects. This topic analyzes the engine OOM issue caused by high memory usage of JavaScript objects in two scenarios and demonstrates the heap memory characteristics through heap snapshot files.

#### Root Cause

- The lifecycle of an object created within a function is the same as that of the function. When objects that consume a large amount of memory, such as Array, Map, Set, Object, and Class, are used in conjunction with syntax such as loops and recursion, the engine OOM issue occurs.
- A closure function can reference temporary objects outside the closure, and the lifecycle of these objects is extended to be the same as that of the closure function. When a closure is added to the microtask queue, the lifecycle of the objects is further extended until the microtask is executed. A large number of objects, excessive memory usage of a single object, and microtask queue stacking can all lead to engine OOM.

#### Analyzing Memory Leaks

1. Obtain the heap snapshot of the problem scenario and use the DevTools tool of the Chrome browser to display the memory usage of various JS objects.
2. Sort the memory usage in descending order and pay attention to the memory usage of Stack roots and Micro tasks.
3. You can analyze the memory usage of each object based on the source code to find the object that causes the OOM.

#### Keywords

Find Stack roots or Micro tasks in the Heap Snapshot reference chain.

- Stack roots: temporary variables created inside a function, which are classified as Stack roots when a Heap Snapshot is generated.
- Micro tasks: microtasks added to the microtask queue using the Promise or queueMicrotask syntax, which are classified as Micro tasks when a Heap Snapshot is generated.

#### Case 1: Heap Memory Leak Caused by Oversized Temporary Objects

The following is a negative test case that aims to illustrate memory leaks caused by the creation of oversized temporary objects. In this test case, two temporary objects that occupy a large amount of memory are created within the **func()** function. Before the execution of the **func()** function is complete, the memory occupied by these two objects is not released. As a result, the heap memory usage remains high.

```
function func()
{
    // Create a sufficiently large local object inside the function.
    let bigObject = new Array(1024 * 1024 * 20).fill(0);
    debugger;
    for (let index = 0; index < bigObject.length; index++) {
        bigObject[index] = index;
    }
}
func();
const msgEl = document.getElementById('message');
msgEl.innerHTML = 'JS execute finish.';
```

During DevTools debugging in the Chrome browser, after the JS executes the first temporary object creation, it pauses at the debugger statement. You can use hidumper to obtain and analyze the snapshot to understand the characteristics of the temporary object in the heap memory snapshot, which helps analyze similar problem scenarios.

#### Analysis

The method of obtaining the heap snapshot in the problem scenario has been described in [Heap Memory Snapshot](https://developer.huawei.com/consumer/en/doc/doccenter-app-quality/bpta-overview-of-arkweb-oom-fault-modes#section1276158153214). This topic describes how to use the DevTools tool of the Chrome browser to analyze the heap snapshot file.

1. Open Chrome and press F12 to open DevTools.

2. On the **Memory** tab page, click **Load profile** to upload the memory snapshot file, as shown in the following figure.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/55/v3/2R-yjTfWSWqI0SKo9_7EZQ/en-us_image_0000002823965415.png?HW-CC-KV=V1&HW-CC-Date=20261205T130731Z&HW-CC-Expire=31536000000&HW-CC-Sign=21637E3BC65F8391A18B8FF96E56313758526CA8D56B756DBF9BF79C4A46822E)

3. By default, the Summary view (grouped by object constructor) is displayed. The objects are sorted by retained size in descending order. As shown in the following figure, 98% of the memory is distributed in the **Array** object.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6f/v3/sZ3wJMWXS0CCPJ68Y4GdrA/en-us_image_0000002795405430.png?HW-CC-KV=V1&HW-CC-Date=20261205T130731Z&HW-CC-Expire=31536000000&HW-CC-Sign=EAAA3CADFEE52B51050AFB92B0EC3A9BC87E49A013FFE0BC50AB5EB00CA790AF)

4. Switch to the **Containment** view (traced by reference relationship) and sort the objects by retained size in descending order. Estimate the accumulated retained size of each node and find the node with the largest accumulated value, as shown in the following figure.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f/v3/GI5_glXfRU2u8lPb_H1AfQ/en-us_image_0000002823965417.png?HW-CC-KV=V1&HW-CC-Date=20261205T130731Z&HW-CC-Expire=31536000000&HW-CC-Sign=34D614BE8BB82EDF355F2974F33DD9426E5D587F69AEA3458B1AAFE0BDEA9EFE)

A large amount of memory is referenced by stack roots, indicating that the current memory distribution is mainly concentrated on local variables on the stack.

In the **Containment** view, the **Retained Size** of **Stack roots** is 0 in the results sorted by retained size in descending order. Therefore, you cannot conclude that the memory distribution is mainly concentrated on local variables on the stack by expanding the nodes with the largest retained size in sequence. In the **Summary** view, you can see that the **Array** object has two references: **Stack roots** and **DevTools console**. The retained size of the **Array** object cannot be accumulated to stack roots. The reference from the **DevTools console** is irrelevant to the test case itself. When DevTools pauses at a breakpoint in the JavaScript code, it references all local variables near the breakpoint.

The method of expanding the nodes with the largest retained size in sequence is a simplified version of the method for measuring the memory usage of all referenced objects under a node. In most cases, this method is effective and feasible.

5. Based on the object types and other information provided in the memory snapshot, check whether the lifecycle of the memory leak object is reasonable and whether it can be optimized.

#### Prevention Suggestions

For OOM issues caused by temporary objects allocated within a function, check the JavaScript code to determine whether a large amount of memory is allocated on the stack (such as allocation of ultra-large arrays and capacity expansion) or whether the function is recursively called. If the memory on the stack cannot be reclaimed and keeps accumulating, an OOM issue occurs. You need to sort out the service logic and provide a proper scope and lifecycle for temporary objects to reduce the peak memory usage of temporary objects.

#### Case 2: Memory Leak Caused by Microtasks Referencing Temporary Objects for a Long Time

The following is a negative test case, which aims to show that a memory leak occurs when a microtask references a temporary object for a long time. In this case, the temporary object **bigObject** created by **func()** is referenced in the **closure**, and the **closure** is added to the microtask queue. When the execution of **func()** is complete, the **closure** becomes the only reference to **bigObject**. Before the **closure** is executed, the memory occupied by **bigObject** is not released, and the heap memory usage remains high.

```
function func()
{
    // Create a sufficiently large local object inside the function.
    let bigObject = new Array(1024 * 1024 * 20).fill(0);
    let closure = () => {
        for (let index = 0; index < bigObject.length; index++) {
            bigObject[index] = index;
        }
    };
    // Enqueue the closure into the microtask queue.
    Promise.resolve().then(closure);
}
// After the fun function finishes execution, its reference to the large object ends,
// and the closure in the microtask queue becomes the only reference to the large object.
func();
debugger;
const msgEl = document.getElementById('message');
msgEl.innerHTML = 'JS execute finish.';
```

During Chrome DevTools debugging, after **func()** is executed, the debugger statement is suspended. You can use hidumper to obtain and analyze the snapshot to understand the characteristics of temporary objects in the microtask queue on the heap memory snapshot, which helps analyze similar problem scenarios.

#### Analysis

The method of obtaining the heap snapshot in the problem scenario has been described in [Heap Memory Snapshot](https://developer.huawei.com/consumer/en/doc/doccenter-app-quality/bpta-overview-of-arkweb-oom-fault-modes#section1276158153214). This topic describes how to use the DevTools tool of the Chrome browser to analyze the heap snapshot file.

1. Open Chrome and press F12 to open DevTools.

2. On the **Memory** tab page, click **Load profile** to upload the memory snapshot file, as shown in the following figure.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c6/v3/IerU7uFqSue-MbrStNTM6A/en-us_image_0000002824005407.png?HW-CC-KV=V1&HW-CC-Date=20261205T130731Z&HW-CC-Expire=31536000000&HW-CC-Sign=C6D37E390885B5F5AB9A9FF1D38FA247F0173CEB6ACB2955348115440D6861DE)

3. By default, the **Summary** view (grouped by object constructor) is displayed. The objects are sorted by retained size in descending order. As shown in the following figure, 97% of the memory is occupied by **bigObject**.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a3/v3/HG_XgxRbQCOHOJPDz7SiJg/en-us_image_0000002795565370.png?HW-CC-KV=V1&HW-CC-Date=20261205T130731Z&HW-CC-Expire=31536000000&HW-CC-Sign=DF7A45F3D076D8B6BC553EA02A5B4421F78C414E03C4104AF9DDCEBA4DC5CD48)

4. Switch to the **Containment** view (traced by reference relationship), sort the objects by retained size in descending order, and expand the nodes with the largest retained size until they cannot be further divided, as shown in the following figure.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/eb/v3/XRKWOpFKTbSc-C9dxrQgGw/en-us_image_0000002795565372.png?HW-CC-KV=V1&HW-CC-Date=20261205T130731Z&HW-CC-Expire=31536000000&HW-CC-Sign=5D6101AB56BEB484488AD524FCD3DFCA37728832E498EC20EF4ADF0B1255B3E1)

A large amount of memory is referenced by microtasks, indicating that the current memory distribution is concentrated on the variables referenced by microtasks.

5. Based on the object types and other information in the memory snapshot, review the usage of the Promise or queueMicrotask syntax and check whether the service logic has a backlog of microtask queues or whether microtasks have referenced external variables for a long time.

#### Prevention Suggestions

For OOM issues caused by the microtask queue, review the JavaScript code context to check whether the microtask queue is in a backlog state for a long time or whether a large number of microtasks hold object references outside closures and are not completed. You need to optimize the usage of Promise or queueMicrotask in service scenarios.
