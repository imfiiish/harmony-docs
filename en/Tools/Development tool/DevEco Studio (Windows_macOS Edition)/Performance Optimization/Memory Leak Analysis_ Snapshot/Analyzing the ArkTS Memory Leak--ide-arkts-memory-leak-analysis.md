---
title: "Analyzing the ArkTS Memory Leak"
source: https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-arkts-memory-leak-analysis
fileName: ide-arkts-memory-leak-analysis
lang: en
section: "Tools > Development tool > DevEco Studio (Windows/macOS Edition) > Performance Optimization > Memory Leak Analysis: Snapshot"
updated: "2026-12-03 06:50:54"
---
# Analyzing the ArkTS Memory Leak

This section explains how to identify potential ArkTS memory leaks in an app and determine their root causes by comparing memory snapshots.

#### Identifying Memory Issues

1. Use the [real-time monitoring feature](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/realtime-monitor) to monitor the app's memory resources. Operate the app and observe changes in the Memory lane during execution.
  If memory usage remains stable or returns to a normal level after a temporary increase, the app likely does not have a memory leak. Conversely, if memory usage continues to increase without returning to a normal level, or grows significantly beyond expectations, a memory leak is probable.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/47/v3/uibIbfAWS6eY_RD4D-VG9w/en-us_image_0000002793023734.png?HW-CC-KV=V1&HW-CC-Date=20261205T130407Z&HW-CC-Expire=31536000000&HW-CC-Sign=09D32A24DEF35A2A16F39EF09A92D039EC6A0DB98EA5FB62807776B2EBF913FA)
2. Once a potential memory issue is identified, perform [deep recording](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/deep-recording) to capture detailed memory data of the app in the problematic scenario, so as to preliminarily locate the issue. in either the Allocation or Snapshot template to capture detailed data and analyze memory trends in the affected scenario.
3. Create an analysis task (taking the Allocation template as an example), and then deselect all lanes except the Memory lane to record only data in the Memory lane.
  Other lanes will capture data such as memory allocation and memory objects. To avoid extra overhead and impact on analysis, you are advised to exclude these lanes from recording.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7e/v3/tI6kLBstR0CSZjldh0XLFQ/en-us_image_0000002821743681.png?HW-CC-KV=V1&HW-CC-Date=20261205T130407Z&HW-CC-Expire=31536000000&HW-CC-Sign=4EC0021EA72C54AED093B21B050EA22911225F83E674EE182393A7571584E149)
4. Click ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/44/v3/RCUZvx_wReOnA4r6v2xIsQ/en-us_image_0000002821823685.png?HW-CC-KV=V1&HW-CC-Date=20261205T130407Z&HW-CC-Expire=31536000000&HW-CC-Sign=833E483B93B535EF64B035CE5D617BDF1F6041AA72516C4054F5B2C65D065612) to start recording.
5. During recording, continuously perform operations in the suspected scenario to help reproduce the issue.
6. To stop recording, click the stop or pause button, as shown in the figure below.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f0/v3/qp4TOeYqThSxHA-3H5HZKw/en-us_image_0000002821823679.png?HW-CC-KV=V1&HW-CC-Date=20261205T130407Z&HW-CC-Expire=31536000000&HW-CC-Sign=6A3CFF9B4DB94708FA5FE83D243EEA7ADF77EDF5CEE91AC322AB99C3D8B8C906)
7. After the recording is complete, expand the Memory lane. **ArkTS Heap** indicates the memory managed by the ARK VM. A significant increase here may indicate a leak in ARK VM heap memory. If the value of **ArkTS Heap** increases significantly, a memory leak may occur in the heap memory of the ARK VM. In this case, you can use the Snapshot template for further analysis.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/43/v3/AH9DfXyZT3GpGzFpxb530A/en-us_image_0000002821823681.png?HW-CC-KV=V1&HW-CC-Date=20261205T130407Z&HW-CC-Expire=31536000000&HW-CC-Sign=27507FD8573062EB02090819B82EF6E0B832063D600BDB7E216AA07CF3FD64E0)

#### Using the Snapshot Template to Analyze ArkTS Memory Issues

To analyze memory leak issues:

1. Use the Snapshot template to record data.
2. Take a snapshot before the issue occurs.
3. Reproduce the suspected issue, and take a second snapshot after the issue occurs.
4. Compare the two snapshots to identify the objects that may be causing the leak.
5. If multiple objects appear suspicious, repeat steps 2 to 4 with additional snapshots to detect trends and narrow down the root cause.

#### Recording Data with the Template

1. Connect the device and launch the app. Click the app selection box to select the target app. Select the **Snapshot** template, and click **Create Session** or double-click the **Snapshot** icon to create a snapshot session.
2. Click the triangle button to start recording.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f5/v3/dbEiDiCyQFufCNgJq_zduA/en-us_image_0000002821823689.png?HW-CC-KV=V1&HW-CC-Date=20261205T130407Z&HW-CC-Expire=31536000000&HW-CC-Sign=A982E74C5A84D06336AD7A31C2936B5B41DE8DFA31CF42699854F802D87C69C0)
3. When recording is in progress, all lanes on the right display "recording."
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/bc/v3/kqfv85zDSA-H5oTYsAqhug/en-us_image_0000002793023736.png?HW-CC-KV=V1&HW-CC-Date=20261205T130407Z&HW-CC-Expire=31536000000&HW-CC-Sign=52F623825BED3073576FB9893A54BD7924BCF0336D9742452F3BBB3905133156)
4. Click the snapshot button (marked as 1 in the figure below) to take the first heap snapshot as the baseline. When a purple bar appears (marked as 2), the snapshot has been successfully taken.
  The ARK VM automatically performs garbage collection (GC) before the snapshot, so manual GC triggering is not necessary.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a1/v3/OzYNO55UTLa0JFxsgj1mCA/en-us_image_0000002821823683.png?HW-CC-KV=V1&HW-CC-Date=20261205T130407Z&HW-CC-Expire=31536000000&HW-CC-Sign=65868A4AC3E10D5AB54F7601BD625C18752DC602F11E16FA27D02FFCE6A9B6F8)
5. Reproduce the suspected memory leak by performing the target operation repeatedly. To confirm whether a memory leak exists, perform the operation multiple times (for example, 5, 7, or 11 times). If each repetition leads to the creation of new instances that are not released (for example, five repetitions result in five retained instances), this suggests a potential memory leak. Repeating the operation more times, such as seven, can make the leak pattern more apparent and easier to analyze.
6. Take the second snapshot after the suspected leak occurs.
7. To stop recording, click the stop or pause button, as shown in the figure below.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/98/v3/EK5SJdgVSYeYlRWJ9ic8Tg/en-us_image_0000002821823693.png?HW-CC-KV=V1&HW-CC-Date=20261205T130407Z&HW-CC-Expire=31536000000&HW-CC-Sign=661CD7BAABE0AA0149482AD01F3BE9E3C8F633C886F53958B4601D0D119935D3)

#### Analyzing ArkTS Heap

1. Before each heap snapshot is taken, the ARK VM automatically triggers GC. As a result, the objects that remain in the snapshot are those that could not be reclaimed by the GC. By comparing two snapshots, you can identify which objects were added and retained after reproducing the suspected memory leak scenario. To begin the comparison, switch to the **Comparison** tab in the details area at the bottom of the window. The comparison shows the differences between snapshots (for example, Snapshot2 vs. Snapshot1, as shown below).
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/68/v3/AIL9WiScT2S4p3dGuij4SA/en-us_image_0000002792863764.png?HW-CC-KV=V1&HW-CC-Date=20261205T130407Z&HW-CC-Expire=31536000000&HW-CC-Sign=5D1B6AFEA8892674D619E33DB0F2DF6276E9B99FC8E1DC579F8BC02B80E855D4)
2. Focus on constructors that correlate strongly with the number of memory-leak-inducing operations and the service code. Assess whether these objects should logically remain in memory. Next, explore the reference chains by sorting them in descending order of **Distance**. This helps locate how and why the certain objects (typically those associated with the service logic) remain referenced.
  Select an instance node. The system calculates the shortest reference path from the GC Roots to the selected object and displays it in the **Shortest Paths** tab on the right in real time.

#### Analyzing Snapshot Data

#### Introduction to Common Objects

**JSArray**

Currently, all JSArray objects, when expanded, show the individual elements within the array.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1e/v3/GEdfzGhERUOF5qYLbwy5GA/en-us_image_0000002821823673.png?HW-CC-KV=V1&HW-CC-Date=20261205T130407Z&HW-CC-Expire=31536000000&HW-CC-Sign=23504A95A568FAF200E30DB75448F53B6D2F05DC806ECF2441260AA40296C815)

**__proto__** represents a prototype object; the **__proto__** objects of all arrays should be consistent. **length** represents a built-in property accessor that allows access to the length of the array.

**TaggedDict**

Located within the (array) tag, **TaggedDict** is generally a dictionary created internally by the VM and is not visible at the ArkTS code level.

**TaggedArray**

Located within the (array) tag, **TaggedArray** is generally an array created internally by the VM and is not visible at the ArkTS code level.

**COWArray**

Located within the (array) tag, **COWArray** is generally an array created internally by the VM and is not visible at the ArkTS code level.

**JSObject**

When a JSObject is expanded, it shows the following internal properties:

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/69/v3/b7dO4pZRSoKRHdw71YUtrA/en-us_image_0000002821743667.png?HW-CC-KV=V1&HW-CC-Date=20261205T130407Z&HW-CC-Expire=31536000000&HW-CC-Sign=EBA4AA048A4E01F332425EA597D2B21136037B5557EDC633FE8FA4E7738EAA85)

The following introduces the relationships between instantiated objects, declared objects, and constructors with a specific code example:

```
// HelloWorldPage.ets
class People {
  old: number
  name: string
  constructor(old: number, name: string) {
    this.old = old;
    this.name = name;
  }
  printOld() {
    console.log("old = ", this.old);
  }
  printName() {
    console.log("name = ", this.name);
  }
}

@Entry
@Component
struct HelloWorldPage {
  @State message: string = 'Hello World';
  private people: People = new People(20, "Tom");

  build() {
    Row() {
      Column() {
        Text(this.message)
          .fontSize(50)
          .fontWeight(FontWeight.Bold)
      }
      .width('100%')
    }
    .height('100%')
  }
}
```

The collected snapshot data is as follows.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c9/v3/9ierwWQHS_evC8d56pZDyg/en-us_image_0000002821743673.png?HW-CC-KV=V1&HW-CC-Date=20261205T130407Z&HW-CC-Expire=31536000000&HW-CC-Sign=A363807ED9B5017FE73969A778B351C37D6D05BC160F9BF6A40D6EB460314786)

The object with ID 202169 corresponds to **People**, which mainly declares the object's properties and methods.

The **__proto__** property of the instance points to the object declared at the time of definition. The declared object has the constructor function. When multiple objects are instantiated, there will be multiple instantiated objects, but there will be only one declared object and one constructor function.

**JSFunction**

Currently, all JSFunction objects are located within the (closure) tag. Expanding this tag will reveal all the JSFunction objects.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4a/v3/S-T2SuKZR6Oa7-wS4gwp4A/en-us_image_0000002821743675.png?HW-CC-KV=V1&HW-CC-Date=20261205T130407Z&HW-CC-Expire=31536000000&HW-CC-Sign=DAAC023536486EC22D5B2CB5403182B382388EE1EDB64C9BA10720A4FF001A70)

Upon expanding a function, you can see various properties within the function.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/80/v3/ylBZ1dhARE-c8u2_TJUuGg/en-us_image_0000002793023740.png?HW-CC-KV=V1&HW-CC-Date=20261205T130407Z&HW-CC-Expire=31536000000&HW-CC-Sign=C4FABB9082D71943EF0B53D6D5949D76B95BEC2A34B658FDC8334DBE33040565)

**HomeObject** represents the parent object, indicating to which object the method belongs. **_proto_** indicates the prototype object. **LexicalEnv** represents the closure context of the function. **name** represents a built-in property accessor that allows retrieval of the function name. **FunctionExtraInfo** provides additional information, such as function addresses recorded by some Node-APIs. **ProtoOrHClass** represents the prototype or hidden class.

If a function appears as **anonymous()**, it signifies an anonymous function. If it appears as **JSFunction()**, it suggests that the function may be a framework-level function without a set name upon creation. For these functions whose name is not directly visible, you can confirm their name by examining their references.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/03/v3/x1Ruc3VUT8mJkGcyMlhoHg/en-us_image_0000002792863768.png?HW-CC-KV=V1&HW-CC-Date=20261205T130407Z&HW-CC-Expire=31536000000&HW-CC-Sign=B1B218A2177FFA8D3FB40E09A0BBAD2A264E664199B3E1DE32D53F8F77330ACF)

**ArkInternalConstantPool**

Constant pool created by the VM, which is not visible at the ArkTS code level. String constants involved are displayed within the (array) tag.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e3/v3/GCwaYIauSuiebtYbKmdwFQ/en-us_image_0000002792863770.png?HW-CC-KV=V1&HW-CC-Date=20261205T130407Z&HW-CC-Expire=31536000000&HW-CC-Sign=9AF24468E8A9484E6E6CDC1DB96CEEE6FA8BF2D40E3F3CD718179391262E686C)

**LexicalEnv**

Closure variable context; a closure is structured as a chain, as shown below.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/91/v3/IIPlO4coTfacKdbf0ysGkA/en-us_image_0000002793023726.png?HW-CC-KV=V1&HW-CC-Date=20261205T130407Z&HW-CC-Expire=31536000000&HW-CC-Sign=CE90B30B457CCAAA351F4F3A978332AFB1257B339A4B72D100726420DE1ED030)

Node 733 is a closure array, where the element at index 0 is the closure of the caller (or that of its caller, and so on up the chain), the element at index 1 stores debugging information, and elements from index 2 onwards store the variables passed by the closure, with one variable passed in the example provided.

**InternalAccessor**

Built-in property accessor that includes getter and setter methods. Through the getter and setter, you can obtain and set the property value.

**LocalHandleRoot**

Reference handle (**napi_value**) for managing the lifecycle of JS objects, which is added in DevEco Studio 6.1.0 Release and located in the (handle) tag.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e0/v3/ZMZ8LZPdTjC-tTpGXhxV9A/en-us_image_0000002821743679.png?HW-CC-KV=V1&HW-CC-Date=20261205T130407Z&HW-CC-Expire=31536000000&HW-CC-Sign=79B6E5BDE40675F512D8CD2F75103BAD38BD2D430339CF474E1D3B230B3445E0)

**GlobalHandleRoot**

Reference handle (**napi_ref**) for managing the lifecycle of ArkTS/JS values, which is added in DevEco Studio 6.1.0 Release and located in the (handle) tag. By default, the address of **napi_ref** is not recorded.

**GlobalHandleObject**

Handle for recording **napi_ref** addresses and establishing the reference relationship between **napi_ref** and ArkTS objects, which is added in version 26.0.0 and located in the (handle) tag. This feature must be enabled by calling the [@util.ArkTSVM.setTrackGlobalRef](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-util#settrackglobalref) API. Once it is enabled, **napi_ref** addresses and reference relationships are recorded during snapshot export. You can analyze cross-language memory leaks based on **napi_ref** information in the snapshot.

As shown in the following figure, **ReferenceAddress:0x5b0b560160** is the **napi_ref** address, and the child node is the ArkTS object associated with **napi_ref**.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4c/v3/dLNjpqAfRYiPhFqQxXBGvg/en-us_image_0000002821743671.png?HW-CC-KV=V1&HW-CC-Date=20261205T130407Z&HW-CC-Expire=31536000000&HW-CC-Sign=7A0C1C8E173A8C2FC9F9E6F741DF4833340CA2F8D560B440F8D6D89C11921304)

**GlobalHandleObject** records ArkTS objects with **napi_ref**. These objects are a subset of **GlobalHandleRoot** objects.

**VMRoot**

Root node at the VM level, which is added in version 26.0.0 and located in the (handle) tag.

**FrameRoot**

Root node of the function call stack frame during GC traversal, which is added in version 26.0.0 and located in the (handle) tag.

**SourceTextModule**

Object created by the VM. When an app uses **export** to expose an object, the object is held by the **SourceTextModule** object.

The **EcmaModuleRecordName** property indicates the name of the file where the exported object resides, and the **EcmaModuleFileName** property indicates the name of the .abc file containing the exported object file. These properties are added in version 26.0.0. These two properties are not displayed if the .heapsnapshot file is converted from a .rawheap file generated by trimming the snapshot with the TRIM_LEVEL_2 level.

**Proxy-<*Object instance name*>**

Added in version 26.0.0. For class instances decorated with @Observed, or object instances decorated with state management V1 decorators (such as @State), the system automatically appends the object instance name after **Proxy**.

When process-level heap snapshot dump is enabled, object instance names are omitted from process-level heap snapshot dumps triggered by child threads.

**HeapMetadata**

ArkTS heap memory information that triggers out of memory (OOM), including **heapType**, **spaceType**, and **vmType**, which is added in version 26.0.0.

**heapType** indicates the heap where the OOM occurs, which can be **Local Heap**, **Shared Heap**, or **Process Heap**. **spaceType** indicates the type of the heap space where the OOM occurs. **vmType** indicates the current VM type, which can be **dynamic** (dynamic VM) or **static** (static VM).

#### Common Properties

| Property | Description |
| --- | --- |
| __proto__ | Prototype object |
| (object elements) | Object elements |
| (object properties) | Object properties |
| hclass | Hidden class |
| ArkInternalHash | Internal hash value of the ArkTS runtime |
| ProtoOrHClass | Pointer to either the prototype or hidden class |
| RawProfileTypeInfo | Runtime type profiling information |
| HomeObject | Parent class object |
| FunctionKind | Function type identifier |
| FunctionExtraInfo | Extra supplementary information of the function |
| prototype | Prototype object associated with the constructor or class object |
| Inlineproperty | Inline property |

#### Analysis Methods

**Viewing Object Names**

For declared objects, you can determine the object name through the **constructor** property.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/20/v3/pvWznfSESwaxA0TiFTxcLA/en-us_image_0000002792863780.png?HW-CC-KV=V1&HW-CC-Date=20261205T130407Z&HW-CC-Expire=31536000000&HW-CC-Sign=98E2C67087A163274C32C4BB7F62027C7AEA9DFE377D259B9D7D10564600ED5D)

For instantiated objects, which generally do not have a constructor, you need to expand the **__proto__** property and then look for **constructor**.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/bd/v3/HJFvMj8pQOyHSFd1ax1jhA/en-us_image_0000002792863784.png?HW-CC-KV=V1&HW-CC-Date=20261205T130407Z&HW-CC-Expire=31536000000&HW-CC-Sign=A95BE23E66CEFFEA40524EBFF778CC11C0158BC145C6664D9634B8581C5770DA)

If an object has some characteristic properties, you can search for the property names in the code to identify which specific object it is.

If there is an inheritance relationship between objects, you can continue expanding **__proto__** to trace the inheritance chain.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/39/v3/63owNCBdQji7uL9Yn3YdbQ/en-us_image_0000002821743685.png?HW-CC-KV=V1&HW-CC-Date=20261205T130407Z&HW-CC-Expire=31536000000&HW-CC-Sign=AAD686479F31E8A6C6ECFD87197719F2F6E715BDF3051A76278EFC18738FA6CE)

In the preceding figure, the **Man** object inherits from the **People** object.

For more common memory leak scenarios and ArkTS memory leak analysis cases, see [Fast Locating ArkTS Memory Leaks in the Development State](https://developer.huawei.com/consumer/en/doc/doccenter-app-quality/bpta-arkts-leak-in-develop).
