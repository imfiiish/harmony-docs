---
title: "High-Performance Protobuf Parsing"
source: https://developer.huawei.com/consumer/en/doc/doccenter-app-quality/bpta-high-performance-protobuf-parsing
fileName: bpta-high-performance-protobuf-parsing
lang: en
section: "Best practices > Application Quality > Performance  > Performance Optimization Cases > Optimizing Object Serialization"
updated: "2026-11-23 13:53:02"
---
# High-Performance Protobuf Parsing

#### Overview

In cross-language communication, [Protocol Buffers](https://protobuf.dev/) (Protobuf) enables efficient exchange of structured data through serialization and deserialization. [TurboTransProtobuf](https://gitcode.com/openharmony-sig/turbo_trans/blob/master/README.md) is a high-performance ArkTS-based Protobuf parsing solution that provides comprehensive optimizations over [protobufjs](https://ohpm.openharmony.cn/#/en/detail/@ohos%2Fprotobufjs):

- Full type support: It supports all data types defined in .proto files, including map, oneof, any, and arrays, as well as keywords such as singular, optional, and required.
- System ecosystem compatibility: It natively supports the Sendable type and seamlessly adapts to the code generation process of the hvigor plug-in, ensuring consistency between project building and running.
- Dual-protocol compatibility: It supports both proto2 and proto3 natively with no extra configuration.
- High performance: It implements core serialization and deserialization logic at the native layer, delivering over 20% higher performance than protobufjs.

This topic focuses on typical scenarios of Protobuf serialization and deserialization, and introduces the key usage and performance advantages of the TurboTransProtobuf framework.

#### Deserialization into Service Objects

#### How to Use

Protobuf is widely used in data storage and network transmission, which involve data serialization and deserialization. For example, backend services generate Protobuf binary data using other languages. The client retrieves the data through network requests and converts it into service objects. Developers usually use the third-party library protobufjs to implement serialization and deserialization. However, large data volumes may cause issues such as parsing timeouts and memory leaks. The TurboTransProtobuf library is designed to address these issues.

#### How to Implement

TurboTransProtobuf achieves high-performance deserialization through native-layer optimization and code generation. TurboTransProtobufPlugin generates ArkTS files based on the structure defined in the **.proto** file and optimizes performance through the following process:

1. Metadata collection and verification
  - You should first define the data structure in the .proto file.
  - The plugin parses the .proto file at compile time, collects field information, and verifies the validity.
2. Code generation
  - The plugin generates efficient encode()/decode() methods based on the data structure defined in .proto and supports the @Sendable decorator to eliminate memory copies during cross-thread data transfer.
3. Code output
  - The plugin automatically generates the corresponding ArkTS code (.ets file) during compilation. You can directly reference the types in the generated .ets file.

#### How to Develop

1. Import TurboTransProtobufPlugin and the TurboTransProtobuf third-party library.
  - Add the following configuration to the hvigor/hvigor-config.json5 file in the project root directory:
    ```
    "dependencies": {
      // ...
      "@hadss/turbo-trans-protobuf-plugin": "latest"
    },
    ```
  - Import the third-party library by running the following ohpm command in the project directory or module:
    ```
    ohpm install @hadss/turbo-trans-protobuf
    ```
2. To activate the plugin, add the following plugin configuration to the hvigorfile.ts file in the project root directory:
  ```
  import { turboTransProtobufPlugin } from '@hadss/turbo-trans-protobuf-plugin';
  
  export default {
    system: appTasks,
    plugins: [
      // ...
      turboTransProtobufPlugin({
        saveDir: 'src/main/ets/model', // Save directory for generated code
        scanDir: ['protofile'], // Directories to scan for .proto files
        sendable: true, // Whether to enable @Sendable support
      }),
    ],
  };
  ```
3. Write the .proto file in accordance with Protobuf specifications and store it in the module directory. In this project, the file path relative to the root directory is entry/protofile/UserProfile.proto.
  ```
  syntax = "proto2";
  message UserProfile {
   required int32 age = 1;
   optional string name = 2;
   optional int64 birth_year = 3;
   optional fixed32 height = 4;
   required bool is_student = 5;
  }
  ```
  During the compilation phase, the plugin automatically generates ETS code based on the configuration defined in Step 2. The generated code is stored in the path specified by **saveDir** in **hvigorfile.ts**. In the sample code project, the generated file path is **entry/src/main/ets/model/UserProfile.ets** (located in the directory of the **entry** module).
4. Define a child thread task using the @Concurrent decorator and call the static decode() method exposed in the code automatically generated by the plugin in Step 3 to implement the corresponding data processing logic.
  ```
  @Concurrent
  function decodeUser(buf: ArrayBuffer): UserProfile | undefined {
    try {
      return UserProfile.decode(buf);
    } catch (error) {
      Logger.error(`UserProfile decode error: ${JSON.stringify(error)}`);
      return undefined;
    }
  }
  ```
5. Schedule the child thread through taskpool.execute() to deserialize the binary data into service objects.
  ```
  let res = await taskpool.execute(decodeUser, encodeBuf) as UserProfile | undefined;
  ```

#### Cross-Thread Data Transmission

#### How to Use

In concurrent programming, data often needs to be transferred between threads. When data is stored in Protobuf format, efficient serialization and deserialization become critical. In real-time message processing scenarios, the efficiency of cross-thread data transmission directly impacts the overall app performance. For example, after a client's request processing thread completes the service logic, it needs to pass the result to the I/O thread for network transmission. If the serialization and deserialization processes take a long time, the execution efficiency of the service logic will be severely affected, causing UI jank and degrading user experience.

#### How to Implement

TurboTransProtobuf adopts the following optimization strategy for cross-thread data transmission:

- Sendable object conversion: TurboTransProtobufPlugin generates classes decorated with @Sendable to enable cross-thread memory sharing.

#### How to Develop

1. After configuring the plugin and third-party library dependencies, ensure the sendable property is set to true in the hvigorfile.ts file in the project root directory.
  ```
  import { turboTransProtobufPlugin } from '@hadss/turbo-trans-protobuf-plugin';
  
  export default {
    system: appTasks,
    plugins: [
      // ...
      turboTransProtobufPlugin({
        saveDir: 'src/main/ets/model', // Save directory for generated code
        scanDir: ['protofile'], // Directories to scan for .proto files
        sendable: true, // Whether to enable @Sendable support
      }),
    ],
  };
  ```
  Once compilation is complete via DevEco Studio or the **hvigorw** command, a class decorated with **@Sendable** will be generated.
2. Define a child thread task using the @Concurrent decorator and call the static encode() method exposed in the code automatically generated by the plugin in Step 1 to implement the corresponding data processing logic.
  ```
  @Concurrent
  function encodeUser(obj: UserProfile): ArrayBuffer | undefined {
    try {
      return UserProfile.encode(obj);
    } catch (error) {
      Logger.error(`UserProfile encode error: ${JSON.stringify(error)}`);
      return undefined;
    }
  }
  ```
3. Service objects created with TurboTransProtobuf-generated code support the Sendable feature. When these objects are transferred across threads, the system transmits data through memory sharing, eliminating the performance overhead incurred by cross-thread data copying.
  ```
  let messageSimple = new UserProfile();
  messageSimple.age = 25;
  messageSimple.name = 'Alice';
  messageSimple.birth_year = 1999;
  messageSimple.height = 175;
  messageSimple.is_student = true;
  let res = await taskpool.execute(encodeUser, messageSimple) as ArrayBuffer | undefined;
  ```

#### Large Protobuf Data Parsing

#### How to Use

In large data processing scenarios, handling large Protobuf data (tens of MB to 100 MB) transmitted over the network is a common performance challenge. Parsing such data directly on the main thread may cause UI stutters or even app freezes, severely degrading user experience. Typical scenarios include:

- Danmaku data processing: In live streaming scenarios, massive real-time danmaku messages (for example, millions of messages per minute) are received, parsed in Protobuf format, and rendered to the UI.
- Real-time log analysis: E-commerce platforms receive real-time user behavior logs, where a single request may contain millions of records.
- Remote data migration: Structured data (such as historical order records) is imported or exported in batches through network interfaces.
- Internet of Things (IoT) device data processing: Device-reported data (such as sensor data streams) obtained from network interfaces is parsed.

In these scenarios, parsing large data directly on the main thread may result in app unresponsiveness due to excessive memory consumption or CPU-intensive operations. By scheduling parsing tasks to child threads and applying memory optimization policies, you can significantly improve app smoothness.

#### How to Implement

For large Protobuf data parsing, the server first splits the generated data into fragments for parallel transmission via child threads, then sends the fragmented data to the client using an asynchronous transmission mechanism. After receiving the data, the client reassembles it in child threads and performs deserialization once all fragments are received. TurboTransProtobuf optimizes large data parsing performance through the following mechanisms:

- Native-layer performance: The core deserialization logic is implemented at the native level, delivering over 20% higher performance than JavaScript-only solutions (such as ProtobufJS). When creating an object, a Sendable object is created at the native layer. This ensures the deserialization result can be directly transferred across threads, eliminating memory copying.
- Child-thread parsing: HarmonyOS Worker mechanism is used to offload large data parsing tasks to child threads, preventing main thread blocking.

#### How to Develop

1. After configuring the plugin and third-party library dependencies, ensure the sendable property is set to true in the hvigorfile.ts file in the project root directory.
  ```
  import { turboTransProtobufPlugin } from '@hadss/turbo-trans-protobuf-plugin';
  
  export default {
    system: appTasks,
    plugins: [
      // ...
      turboTransProtobufPlugin({
        saveDir: 'src/main/ets/model', // Save directory for generated code
        scanDir: ['protofile'], // Directories to scan for .proto files
        sendable: true, // Whether to enable @Sendable support
      }),
    ],
  };
  ```
  Once compilation is complete via DevEco Studio or the **hvigorw** command, a class decorated with **@Sendable** will be generated.
2. After generating the data, the server serializes the data within a child thread, splits it into fragments for parallel transmission, and sends the fragmented data to the client.
  ```
  private workerInstance = new worker.ThreadWorker('entry/ets/workers/ServerWorker.ets');
  // ...
          let arrayBuffer: ArrayBuffer | undefined;
          // ...
            arrayBuffer = await taskpool.execute(encodeBulletBatch,
              DataGenerateUtil.generateBulletBatch(res.data)) as ArrayBuffer | undefined;
            // ...
          if (arrayBuffer) {
            try {
              this.workerInstance.postMessage(arrayBuffer);
            } catch (err) {
              Logger.error(`Failed to post message to worker: ${JSON.stringify(err)}`);
            }
            this.workerInstance.onmessage = (e: MessageEvents): void => {
              let data: ArrayBuffer = e.data;
              this.sendBigData(client, data);
            };
          }
  ```
3. After receiving the data, the client reassembles it in child threads and performs deserialization once all fragments are received. The generated Sendable object requires no memory copying and is directly transferred to the main thread via the memory sharing mechanism.
  ```
  workerPort.onmessage = (event: MessageEvents): void => {
    const data: ArrayBuffer = event.data;
    const unpackedChunk = unpackArrayBuffer(data);
    // ...
      workerPort.postMessage(unpackedChunk.chunkIndex);
      // ...
  
    // Reassemble fragmented data in worker thread
    const reassembledBuffer = ArrayBufferAssemblerUtil.receiveChunk(
      unpackedChunk.dataId,
      unpackedChunk.chunkIndex,
      unpackedChunk.totalChunks,
      unpackedChunk.chunkData
    );
    if (reassembledBuffer) {
      ArrayBufferAssemblerUtil.clean();
      // Transfer Sendable object to main thread via memory sharing
      let res: BulletBatch | null | undefined = null;
      // Deserialize and send in single operation
      // ...
        res = BulletBatch.decode(reassembledBuffer);
        workerPort.postMessageWithSharedSendable(res);
        // ...
    }
  };
  ```

#### Sample Code

[High-Performance Protobuf Parsing with TurboTransProtobuf](https://gitcode.com/HarmonyOS_Samples/turbo-trans-protobuf/blob/master/README.en.md)
