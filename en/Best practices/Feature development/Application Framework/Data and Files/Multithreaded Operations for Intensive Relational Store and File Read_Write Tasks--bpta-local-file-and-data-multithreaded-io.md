---
title: "Multithreaded Operations for Intensive Relational Store and File Read/Write Tasks"
source: https://developer.huawei.com/consumer/en/doc/doccenter-feature-dev/bpta-local-file-and-data-multithreaded-io
fileName: bpta-local-file-and-data-multithreaded-io
lang: en
section: "Best practices > Feature development > Application Framework > Data and Files"
updated: "2026-11-23 13:48:49"
---
# Multithreaded Operations for Intensive Relational Store and File Read/Write Tasks

#### Overview

Each process in an app has a main thread, which is responsible for UI drawing, ArkTS instance creation and destruction, event distribution and processing, and ability lifecycle management. For details, see [Thread Model (Stage Model)](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/thread-model-stage). Performing time-consuming operations on the main thread will cause UI drawing to lag. Therefore, avoid placing time-consuming operations on the main thread when developing apps. ArkTS provides the multi-thread concurrency capability, which allows multiple code segments to be executed at the same time. This topic describes how to use multithreading to prevent the main thread from being blocked during intensive file and database read/write operations.

#### How to Implement

Intensive read/write operations will cause a substantial amount of task scheduling and data copying, which may block the main thread. The system provides TaskPool and the **Sendable** object to prevent blocking.

TaskPool is used to create a multi-thread running environment for an app. It is easy to use and can effectively avoid occupying the main thread. The **Sendable** object provides efficient communication between concurrent instances. With its pass-by-reference capability, it can avoid the low efficiency of traditional communication means in data interactions among multiple concurrent instances and further enhances system performance in complex scenarios like intensive read/write operations, providing strong support for the efficient and stable operation of the system.

#### TaskPool

The following describes how to use TaskPool to read and write data and improve performance.

#### How to Implement

TaskPool provides a multi-thread running environment for an app. It helps reduce resource consumption and improve system performance. With TaskPool, you do not need to care about the lifecycle of thread instances. For details, see [TaskPool](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/taskpool-introduction).

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3d/v3/dWSyCMaXTmuSNIOEwNwCiA/en-us_image_0000002824004739.png?HW-CC-KV=V1&HW-CC-Date=20261205T130733Z&HW-CC-Expire=31536000000&HW-CC-Sign=E1EA94007DD44FCFFB3446BC1494B08968950A4330A4B4BC7735024DFD745E77)

TaskPool has the following advantages in executing intensive read/write operations:

1. Automatic task distribution: When TaskPool is used to perform intensive read/write operations, the thread pool automatically distributes tasks to worker threads for execution without manual intervention.
2. Non-blocking main thread: Tasks are completed on worker threads, which effectively prevents the main thread from being blocked. As such, the main thread can continue to perform other operations, ensuring smooth running of the entire system.
3. Resource conservation: TaskPool provides unified thread management, which, combined with dynamic scheduling and load balancing algorithms, creates an optimized system resource environment for intensive read/write operations, ensuring smooth execution.

#### Using TaskPool to Read/Write Files

**How to Develop**

1. Encapsulate the write() function, and use @Concurrent to decorate it. The function to be executed concurrently must use this decorator. Otherwise, the verification will fail.
  ```
  @Concurrent
  function writeFile(fd: number[], content: string, times: number) {
    for (let i: number = 0; i < times; i++) {
      fileIo.write(fd[i], content).catch(() => {
        hilog.error(0x0000, 'FileTaskPool', '%{public}s', 'writeFile error');
      });
    }
  }
  ```
2. Encapsulate the read() function and use @Concurrent to decorate it. Loop reading is used to read a file. It is commonly used for reading large files. The Array<ArrayBuffer> stores the information in a large file.
  ```
  @Concurrent
  function readFile(fd: number[], path: string, fileName: string, times: number): Array<Array<ArrayBuffer>> {
    let result: Array<Array<ArrayBuffer>> = [];
    for (let i = 0; i < times; i++) {
      let buffSize: number = 4096;
      try {
        let state = fileIo.statSync(path + fileName + JSON.stringify(i) + CommonConstants.FILE_SUFFIX);
        if (state.size === 0){
          return result;
        }
        let buffer: ArrayBuffer = new ArrayBuffer(Math.min(buffSize, state.size));
        let off: number = 0;
        let len: number = fileIo.readSync(fd[i], buffer, { offset: off, length: buffSize });
        let readLen: number = 0;
        let bufferList: Array<ArrayBuffer> = [];
        while (len > 0) {
          readLen += len;
          bufferList.push(buffer);
          off = off + len;
          if ((state.size - readLen) < buffSize) {
            buffSize = state.size - readLen;
          }
          len = fileIo.readSync(fd[i], buffer, { offset: off, length: buffSize });
        }
        result.push(bufferList);
      } catch (error) {
        hilog.error(0x0000, 'FileTaskPool', '%{public}s', 'readFile error');
      }
    }
    return result;
  }
  ```
3. Call taskpool.execute() to execute the tasks. The first parameter passed in specifies the function to call, and other parameters are the parameters of the called function.
  ```
  async write(): Promise<void> {
    try {
      await taskpool.execute(writeFile, this.fd, this.content, this.times);
    } catch (error) {
      hilog.error(0x0000, 'FileTaskPool', '%{public}s', 'write error');
    }
    // ...
    return;
  }
  
  async read(): Promise<number> {
    try {
      let value = await taskpool.execute(readFile, this.fd, this.path, this.fileName,
        this.times) as object as Array<Array<ArrayBuffer>>;
      // ...
      return value.length;
    } catch (error) {
      hilog.error(0x0000, 'FileTaskPool', '%{public}s', 'read error');
      return 0;
    }
  }
  ```

#### Using TaskPool to Read/Write a Relational Store

**How to Develop**

1. Encapsulate the function for writing data to a relational store and use @Concurrent to decorate the function.
  ```
  @Concurrent
  async function insert(context: common.UIAbilityContext, valueBucket: Array<relationalStore.ValuesBucket>,
    config: relationalStore.StoreConfig) {
    try {
      const store = await relationalStore.getRdbStore(context, config);
      store.batchInsert('EMPLOYEE', valueBucket).catch(() => {
        hilog.error(0x0000, 'DatabaseTaskPool', '%{public}s', 'batchInsert error');
      });
    } catch (error) {
      hilog.error(0x0000, 'DatabaseTaskPool', '%{public}s', 'batchInsert error');
    }
  }
  ```
2. Encapsulate the function for reading data from the relational store, and call getRow() and goToNextRow() to cyclically read data that meets the specified conditions. In this example, all data is to be read.
  ```
  @Concurrent
  async function read(context: common.UIAbilityContext, config: relationalStore.StoreConfig) {
    try {
      const store = await relationalStore.getRdbStore(context, config);
      const predicates = new relationalStore.RdbPredicates('EMPLOYEE');
      const resultSet = store.querySync(predicates);
      let ValuesBucketArray: ValuesBucket[] = [];
      if (resultSet.rowCount === 0) {
        return ValuesBucketArray;
      }
      resultSet.goToFirstRow();
      do {
        const ValuesBucket = resultSet.getRow() as ValuesBucket;
        ValuesBucketArray.push(ValuesBucket);
      } while (resultSet.goToNextRow());
      resultSet.close();
      return ValuesBucketArray;
    } catch (error) {
      hilog.error(0x0000, 'DatabaseTaskPool', '%{public}s', 'batchInsert error');
      return;
    }
  }
  ```
3. Call taskpool.execute() to execute the tasks.
  ```
  async insertRDB(): Promise<void> {
    try {
      await taskpool.execute(insert, this.context, this.valueBucketArray, STORE_CONFIG);
    } catch (error) {
      hilog.error(0x0000, 'DatabaseTaskPool', '%{public}s', 'insertRDB error');
  
    }
    return;
  }
  ```

#### Using Sendable for Higher Performance

In the previous section, we discussed how to use TaskPool for read/write operations to address the task distribution issues in intensive read/write scenarios. However, during actual development, how to effectively transfer data in read/write scenarios can also pose challenges. The system provides **@Sendable** to address this issue. Let's dive into the details.

#### How to Implement

To implement pass-by-reference of **Sendable** data between concurrent instances, the **Sendable** object is allocated in the shared heap (**SharedHeap**) to implement memory sharing across concurrent instances. For details about the data types, see [Sendable Data Types](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-sendable#sendable-data-types).

**SharedHeap** is a process-level heap space. Different from the local heap (**LocalHeap**) of a VM, which can be accessed only by a single concurrent instance, **SharedHeap** can be accessed by all threads. The cross-thread behavior of a **Sendable** object is pass-by-reference. Therefore, a **Sendable** object may be referenced by multiple concurrent instances. Whether a **Sendable** object is alive depends on whether it is referenced by all concurrent instances. For details, see [Implementation Principle of Sendable](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-sendable#implementation-principle-of-sendable).

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d6/v3/wXqRK35WSw6LDGsVEsu2xw/en-us_image_0000002823964753.png?HW-CC-KV=V1&HW-CC-Date=20261205T130733Z&HW-CC-Expire=31536000000&HW-CC-Sign=F6E29A134C74ED7F060E82013731FB1C0A95227D7BBA6B162447D3BDF714A9F6)

In intensive I/O processing scenarios, file read/write operations involve the transmission of a large amount of data, while database read/write operations are usually encapsulated into classes for transmission. **Sendable** uses references instead of data copying, effectively reducing the serialization time and improving performance. You can use **Sendable** to:

- Transfer a large amount of data (more than 100 KB) across concurrent instances.
- Pass a class instance carrying methods across concurrent instances.

#### Using **@Sendable** to Passing Large DataSets for File Read and Write

**How to Develop**

1. When using @Sendable to write a file, you need to define a Sendable object to store the data to write, and then encapsulate a TaskPool function to pass the data.
  ```
  @Sendable
  class Content {
    content: string;
  
    constructor(content: string) {
      this.content = content;
    }
  }
  ```
  ```
  @Concurrent
  function writeFile(fd: number[], content: Content, times: number) {
    for (let i: number = 0; i < times; i++) {
      fileIo.write(fd[i], content.content).catch(() => {
        hilog.error(0x0000, 'FileSendable', '%{public}s', 'writeFile error');
      });
    }
  }
  ```
2. When reading data, encapsulate the TaskPool function and use collections.Array instead of Array and use collections.ArrayBuffer instead of ArrayBuffer to receive the result value. When using Sendable, ensure that the data type is supported by Sendable. For details, see Sendable Data Types.
  ```
  @Concurrent
  function readFile(fd: number[], path: string, fileName: string,
    times: number): collections.Array<collections.Array<collections.ArrayBuffer>> {
    let result: collections.Array<collections.Array<collections.ArrayBuffer>> =
      new collections.Array<collections.Array<collections.ArrayBuffer>>();
    for (let i = 0; i < times; i++) {
      let buffSize: number = 4096;
      try {
        let state = fileIo.statSync(path + fileName + JSON.stringify(i) + CommonConstants.FILE_SUFFIX);
        if (state.size === 0) {
          return result;
        }
        let buffer: collections.ArrayBuffer = new collections.ArrayBuffer(Math.min(buffSize, state.size));
        let off: number = 0;
        let len: number = fileIo.readSync(fd[i], buffer as ArrayBuffer, { offset: off, length: buffSize });
        let readLen: number = 0;
        let bufferList: collections.Array<collections.ArrayBuffer> = new collections.Array<collections.ArrayBuffer>();
        while (len > 0) {
          readLen += len;
          bufferList.push(buffer);
          off = off + len;
          if ((state.size - readLen) < buffSize) {
            buffSize = state.size - readLen;
          }
          len = fileIo.readSync(fd[i], buffer as ArrayBuffer, { offset: off, length: buffSize });
        }
        result.push(bufferList);
      } catch (error) {
        hilog.error(0x0000, 'FileSendable', '%{public}s', 'readFile error');
      }
    }
    return result;
  }
  ```
3. Call taskpool.execute() to execute the tasks.
  ```
  async write(): Promise<void> {
    try {
      await taskpool.execute(writeFile, this.fd, this.content, this.times);
    } catch (error) {
      hilog.error(0x0000, 'FileSendable', '%{public}s', 'execute error');
    }
    // ...
    return;
  }
  
  async read(): Promise<number> {
    try {
      let value = await taskpool.execute(readFile, this.fd, this.path, this.fileName,
        this.times) as collections.Array<collections.Array<collections.ArrayBuffer>>;
      // ...
      return value.length;
    } catch (error) {
      hilog.error(0x0000, 'FileSendable', '%{public}s', 'read error');
      return 0;
    }
  }
  ```

#### Using @Sendable for Relational Store Read/Write Operations

**How to Develop**

1. When using @Sendable to write data to a relational store, encapsulate the data to write and decorate it with @Sendable, and then pass it to the TaskPool function.
  ```
  @Sendable
  class SharedValuesBucket {
    NAME: string;
    AGE: number;
    SALARY: number;
  
    constructor(NAME: string, AGE: number, SALARY: number) {
      this.NAME = NAME;
      this.AGE = AGE;
      this.SALARY = SALARY;
    }
  }
  ```
  ```
  @Concurrent
  async function insert(context: common.UIAbilityContext, valueBucket: Array<SharedValuesBucket>,
    config: relationalStore.StoreConfig) {
    try {
      const store = await relationalStore.getRdbStore(context, config);
      store.batchInsert('EMPLOYEE', valueBucket as object as Array<relationalStore.ValuesBucket>).catch(() => {
        hilog.error(0x0000, 'SharedValuesBucket', '%{public}s', 'batchInsert error');
      });
    } catch (error) {
      hilog.error(0x0000, 'SharedValuesBucket', '%{public}s', 'batchInsert error');
    }
  }
  ```
2. When reading data, call getSendableRow() to directly obtain the Sendable form of the current row of data.
  ```
  @Concurrent
  async function read(context: common.UIAbilityContext, config: relationalStore.StoreConfig) {
    try {
      const store = await relationalStore.getRdbStore(context, config);
      const predicates = new relationalStore.RdbPredicates('EMPLOYEE');
      const resultSet = store.querySync(predicates);
      let ValuesBucketArray: sendableRelationalStore.ValuesBucket[] = [];
      if (resultSet.rowCount === 0) {
        return ValuesBucketArray;
      }
      resultSet.goToFirstRow();
      do {
        const ValuesBucket = resultSet.getSendableRow();
        ValuesBucketArray.push(ValuesBucket);
      } while (resultSet.goToNextRow());
      resultSet.close();
      return ValuesBucketArray;
    } catch (error) {
      hilog.error(0x0000, 'SharedValuesBucket', '%{public}s', 'read error');
      return;
    }
  }
  ```
3. Call taskpool.execute() to execute the tasks.
  ```
  async insertRDB(): Promise<void> {
    try {
      await taskpool.execute(insert, this.context, this.valueBucketArray, STORE_CONFIG);
    } catch (error) {
      hilog.error(0x0000, 'SharedValuesBucket', '%{public}s', 'insertRDB error');
    }
    return;
  }
  
  async readRDB(): Promise<number> {
    try {
      let value = await taskpool.execute(read, this.context, STORE_CONFIG) as sendableRelationalStore.ValuesBucket[];
      return value.length;
    } catch (error) {
      hilog.error(0x0000, 'SharedValuesBucket', '%{public}s', 'readRDB error');
      return 0;
    }
  }
  ```

#### Sample Code

- Using TaskPool and @Sendable to Read/Write RDB Store and Files
