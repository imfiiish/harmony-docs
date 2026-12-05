---
title: "High-Performance JSON Parsing"
source: https://developer.huawei.com/consumer/en/doc/doccenter-app-quality/bpta-high-performance-json-parsing
fileName: bpta-high-performance-json-parsing
lang: en
section: "Best practices > Application Quality > Performance  > Performance Optimization Cases > Optimizing Object Serialization"
updated: "2026-11-23 13:53:00"
---
# High-Performance JSON Parsing

#### Overview

JSON parsing is critical in application development for data storage and network transmission. However, conventional JSON parsing solutions often introduce performance bottlenecks and type safety concerns, struggling particularly with complex objects, large files, or high-concurrency scenarios.

[TurboTransJSON](https://gitcode.com/openharmony-sig/turbo_trans/blob/master/README.md) is a high-performance JSON parsing solution built on ArkTS capabilities. It addresses these limitations while offering advanced features:

- Comprehensive type support: covering system primitive types, common container types (array, map, and set), nested types, generics, polymorphism, and union types.
- Flexible decorator support: enabling class serialization via @Serializable and property customization with decorators such as @SerialName, @Required, and @Transient.
- System capability compatibility: working with Sendable objects (see Overview of Sendable Objects) and state management (see State Management Overview).
- Efficient large-file parsing: employing JsonNode's lazy-loading mechanism, utilizing JsonPointer for partial access, and supporting direct ArrayBuffer reading to boost file parsing and deserialization performance.

This topic guides you through key JSON serialization and deserialization scenarios using TurboTransJSON, highlighting its usage and performance advantages.

#### Deserialization into Service Types

#### When to Use

JSON data is widely used for structured interaction in data storage and network transmission scenarios. Imagine your application receives an API response from the server as a JSON string (such as **{"name":"zhangsan","age":28}**). The service layer needs to convert this into a custom **Person** type (containing strongly-typed properties like name and age) for further calls. However, the system-provided [@ohos.util.json tool (for JSON parsing and generation)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-json) can only deserialize a string into a simple object (such as **Object**), not directly into an instance of the target service type. To achieve type conversion, use either of the following methods:

1. Manually create the service object and iterate through the JSON properties to assign values. This leads to redundant code and is prone to errors.
2. Introduce third-party libraries like class-transformer to dynamically map fields using runtime reflection. However, reflection operations significantly impact performance (such as increasing parsing time by over 30%).

For such cases, you can use the TurboTransJSON library to optimize the parsing time.

#### How to Implement

TurboTransJSON employs a compiler code generation approach. When you use the decorators and Hvigor plugin provided by TurboTransJSON, the plugin generates serializer code corresponding to your custom types based on their definition and decorator configuration.

1. Decorator and metadata collection
  - You declare serialization rules for classes and properties (specifying aliases, marking fields as required or transient, and generating Sendable-compliant versions of classes) via decorators.
  - The plugin extracts structured metadata during compilation, performs consistency validation, and generates serialization/deserialization templates.
2. Code generation
  - Object read/write code is generated based on the templates, avoiding runtime reflection and string lookups.
3. Class reference path update
  - The plugin regenerates the corresponding serializer classes during compilation and synchronously updates the reference paths for the custom classes in the source code.

#### How to Develop

1. Introduce the TurboTransJSONPlugin and TurboTransJSON third-party library.
  - Plugin introduction: Add the following configuration to the hvigor/hvigor-config.json5 file in the project root directory:
    ```
    "dependencies": {
      // ...
      "@hadss/turbo-trans-json-plugin": "latest"
    },
    ```
  - Library introduction: Install the library using ohpm in the project or module directory:
    ```
    ohpm install @hadss/turbo-trans-core @hadss/turbo-trans-json
    ```
2. Add the relevant plugin configuration in hvigorfile.ts under the project root directory for the plugin to take effect:
  ```
  import { turboTransJsonPlugin } from '@hadss/turbo-trans-json-plugin';
  
  export default {
    system: appTasks,
    plugins: [
      // ...
      turboTransJsonPlugin(hvigor),
    ],
  };
  ```
3. Add the @Serializable decorator to your custom class to mark it as a custom serializable class.
  ```
  import { Serializable } from '@hadss/turbo-trans-core';
  
  @Serializable()
  export class Person {
    // ...
  }
  ```
4. After the initial plugin configuration, execute the following command to synchronize and apply the configuration to the module:
  ```
  hvigorw jsonSync
  ```
  This command scans the project for modules using the @Serializable annotation, automatically configures the **build-profile.json5** file, and generates the serializer code.
5. After obtaining network data, use the fromBuffer() or fromString() method provided by TJSON for deserialization to generate the corresponding service object.
  ```
  const response = await session.fetch(request);
  if (response && response.body) {
    this.person = TJSON.fromBuffer<Person>(response.body, Person);
  }
  ```

#### Cross-Thread Data Transmission

#### When to Use

In concurrent programming environments, data often needs to be passed between threads. When data is stored in JSON format, how to efficiently serialize and deserialize it becomes a key issue. Common scenarios include producer-consumer model, thread pool task submission, and asynchronous processing.

In real-time message processing scenarios, the efficiency of cross-thread data transmission directly impacts the overall performance of the app. For instance, a client's request processing thread needs to pass the processing result to an I/O thread for network transmission. If the serialization and deserialization process takes too long, it will severely affect the execution efficiency of the service logic, causing application interface lag and degrading user experience.

#### How to Implement

TurboTransJSON adopts the following optimization strategies for cross-thread data transmission:

- Binary serialization: In addition to the JSON text format, TurboTransJSON also supports a more compact binary format, which offers better serialization performance and smaller storage footprint.
- Sendable object conversion: TurboTransJSON supports conversion between Sendable objects and original objects. The Sendable object type supports multi-thread reference passing to reduce communication overhead.

#### How to Develop

1. Add the generateSendable: true property to the @Serializable decorator provided by TurboTransJSON.
  ```
  import { Serializable } from '@hadss/turbo-trans-core';
  
  @Serializable({ generateSendable: true })
  export class PersonWithSendable {
    // ...
  }
  ```
2. Define a child thread execution method. Within the child thread, create the original object and use the toSendable() method to convert it into a Sendable object, then return it to the main thread. This transmits data across threads by reference, avoiding the time cost of serialization/deserialization and preserving the object structure.
  ```
  // The buf parameter only demonstrates TJSON's serialization and deserialization capabilities for ArrayBuffer type
  @Concurrent
  function childThreadTask(buf: ArrayBuffer): lang.ISendable | undefined {
    const scores: number[] = TJSON.fromBuffer(buf, { classKey: 'Array', genericTypes: ['number']});
    const person = new PersonWithSendable('John', 20, 'man', scores);
    return (person as object as ITSerializable).toSendable();
  }
  ```
  After project compilation, the **PersonWithSendable** reference will point to the class generated by the plugin, which contains the **toSendable()** method.
3. Call the toOrigin() method on an instantiated object to convert the Sendable object returned by the child thread into your custom object.
  ```
  const scores = TJSON.toBuffer([10, 20, 30], { classKey: 'Array', genericTypes: ['number']});
  const task: taskpool.Task = new taskpool.Task(childThreadTask, scores);
  const data = await taskpool.execute(task);
  this.person = TJSON.toOrigin<PersonWithSendable>(data);
  ```

#### Large File Parsing

#### When to Use

Processing large JSON files ranging from tens to hundreds of MB is a frequent requirement in development, especially in scenarios like log analysis, data migration, and batch import/export. Using conventional methods to parse the entire file into memory at once can cause the memory usage to spike, potentially triggering out of memory (OOM) errors. Additionally, the time-consuming parsing process can trigger application freeze (AppFreeze), severely affecting application stability. Specifically introduced to handle such scenarios, TurboTransJSON addresses memory overload and parsing time issues at their root.

#### How to Implement

The TurboTransJSON library employs the following techniques for large file parsing:

- Lazy loading: Parses only specific parts of the data when needed. For large JSON files, you can skip unnecessary nodes and parse only the required sections, significantly reducing memory footprint.
- ArrayBuffer parsing: Reads the ArrayBuffer data directly and converts it into JsonNode objects, reducing the overhead of string conversion.
- Asynchronous API design: Provides asynchronous parsing APIs to prevent application freeze (AppFreeze) caused by main thread blocking.

#### How to Develop

1. Use the toJsonNodeFromBuffer() or toJsonNodeFromString() method to convert the ArrayBuffer data or a JSON string into a JsonNode object.
  ```
  // this.json.buffer is read citylots.json buffer
  let jsonNode = TJSON.toJsonNodeFromBuffer(buffer);
  ```
2. Use the JsonPointer-based partial access capability provided by JsonNode to call the at() method of JsonNode and read the specific segment requiring parsing.
  ```
  // json structure {features: [{ ... }]}
  const featureJsonNode = jsonNode.at('/features/0');
  ```
  Alternatively, use **get()** to obtain child nodes. Before using this method, check the type of **jsonNode**, as this method is only applicable to **JSON_ARRAY** and **JSON_OBJECT** types.
  ```
  private get(methodParam: string): ResourceStr {
    if (this.jsonNode.jsonType() === JsonNodeType.JSON_OBJECT) {
      const obj = this.jsonNode.jsonObject();
      const result = obj.get(methodParam);
      // ...
    } else if (this.jsonNode.jsonType() === JsonNodeType.JSON_ARRAY) {
      const arr = this.jsonNode.jsonArray();
      const index = parseInt(methodParam);
      if (!isNaN(index)) {
        const result = arr.get(index);
        // ...
      }
      // ...
    } else {
      // ...
    }
  }
  ```
3. Convert the read JsonNode part into the service object you need, while keeping other parts unparsed.
  CityLots type definition:
  ```
  @Serializable()
  export class CityLots {
    // ...
  }
  ```
  Use the **TJSON.fromJsonNode()** method to convert **JsonNode** into the service object:
  ```
  if (featureJsonNode.jsonType() === JsonNodeType.JSON_OBJECT) {
    const cityLots = TJSON.fromJsonNode<CityLots>(featureJsonNode, CityLots);
    // ...
  }
  ```
4. For service types that are not predefined, use the toPlainObjectAsync() method to convert JsonNode into a simple object. In actual service scenarios, use the JsonPointer-based partial access capability provided by JsonNode to read the required nodes, and then convert them via the toPlainObjectAsync() method to reduce the time cost of object creation.
  ```
  const obj: ESObject = await jsonNode.toPlainObjectAsync();
  ```

#### Performance Comparison

The test case input includes four JSON files of sizes 4 KB, 53 KB, 467 KB, and 2765 KB, corresponding to the datasets **small json**, **medium json**, **large json**, and **huge json**, respectively, to test the impact of JSON file size on serialization and deserialization speed.

In the following performance data, the deserialization method provided by **ohos.util.json** only deserializes data into a simple object (**Object**), not a custom class. **QuickTransformer** is implemented based on the **class-transformer** library.

Serialization performance comparison

| Dataset | ohos.util.json | QuickTransformer | TurboTransJSON |
| --- | --- | --- | --- |
| small json | 29.81 MB/s | 6.12 MB/s | 48.98 MB/s |
| medium json | 77.27 MB/s | 5.44 MB/s | 56.16 MB/s |
| large json | 52.06 MB/s | 9.51 MB/s | 44.36 MB/s |
| huge json | 86.40 MB/s | 18.90 MB/s | 116.10 MB/s |

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/89/v3/HUFjdRO6TsOv2yZ8jt9m7Q/en-us_image_0000002795564584.png?HW-CC-KV=V1&HW-CC-Date=20261205T130729Z&HW-CC-Expire=31536000000&HW-CC-Sign=9F887FB45A7F2DD7B0EA1EA73074DCC65983651EF4C40FC59221C615C6F8D2D0)

Deserialization performance comparison

| Dataset | ohos.util.json | QuickTransformer | TurboTransJSON |
| --- | --- | --- | --- |
| small json | 19.59 MB/s | 20.78 MB/s | 62.34 MB/s |
| medium json | 107.81 MB/s | 44.25 MB/s | 68.63 MB/s |
| large json | 82.39 MB/s | 57.49 MB/s | 68.81 MB/s |
| huge json | 170.10 MB/s | 140.40 MB/s | 207.90 MB/s |

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8e/v3/twPPjmeIRjeD-O6CNxaFHw/en-us_image_0000002824004621.png?HW-CC-KV=V1&HW-CC-Date=20261205T130729Z&HW-CC-Expire=31536000000&HW-CC-Sign=F09B3B9C6F9D42D3A00906979CA239450A6CD546B93576575C1E46143765AABC)

Analysis of the comparison data reveals:

- Compared with the serialization and deserialization methods provided by the system's ohos.util.json, TurboTransJSON demonstrates performance improvements when processing the small and huge json datasets. However, performance decreases for the medium and large json datasets. Note that the methods provided by ohos.util.json are only suitable for simple objects, which limits their usability.
- Compared with the methods provided by the third-party library QuickTransformer/class-transformer, TurboTransJSON demonstrates significant performance improvements in both serialization and deserialization scenarios.

#### Sample Code

[High-Performance JSON Parsing with TurboTransJSON](https://gitcode.com/HarmonyOS_Samples/TurboTransJSON/blob/master/README.en.md)
