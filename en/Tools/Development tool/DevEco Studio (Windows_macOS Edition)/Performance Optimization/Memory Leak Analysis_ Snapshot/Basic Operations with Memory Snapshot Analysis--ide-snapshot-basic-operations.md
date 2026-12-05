---
title: "Basic Operations with Memory Snapshot Analysis"
source: https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-snapshot-basic-operations
fileName: ide-snapshot-basic-operations
lang: en
section: "Tools > Development tool > DevEco Studio (Windows/macOS Edition) > Performance Optimization > Memory Leak Analysis: Snapshot"
updated: "2026-12-03 06:50:42"
---
# Basic Operations with Memory Snapshot Analysis

#### Function Description

DevEco Profiler provides memory snapshot analysis for ARK virtual machines (VMs). Based on the real-time memory usage, DevEco Profiler analyzes the memory usage and differences of ARK VMs at different time points.

The Snapshot analysis template supports the Memory and ArkTS Snapshot lanes. This section describes the ArkTS Snapshot lane. For details about the Memory lane, see [en-us_topic_0000002792862076.html#EN-US_TOPIC_0000002792862076__li6600547121414](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-insight-session-allocations-memory#li6600547121414).

#### Constraints

Due to privacy and security policies, memory snapshot analysis is not available for apps that have been released on AppGallery.

Before analysis, create a Snapshot analysis task and capture related data. For details, see [In-depth Capture for Problem Locating](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/deep-recording). Alternatively, click **Open File** in the [session area](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-profiler-session) and import historical data.

#### Viewing Snapshot Details

1. Click the **options** drop-down menu for the ArkTS Snapshot lane to set whether to capture data of the number type. By default, such data is not captured.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/0b/v3/OsopiDJWThOE4sZqusz_Lg/en-us_image_0000002821743657.png?HW-CC-KV=V1&HW-CC-Date=20261205T130407Z&HW-CC-Expire=31536000000&HW-CC-Sign=94E8794A3283FD8422BE05BF52E770038D42E4BECD4586B42E746A2FDBC2690D)
2. After the capture starts, observe memory usage in the Memory lane. Click ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/98/v3/Z4lNgObgQkyvgbz16953rw/en-us_image_0000002793023716.png?HW-CC-KV=V1&HW-CC-Date=20261205T130407Z&HW-CC-Expire=31536000000&HW-CC-Sign=2BE81C2D70A2456905E00119775FC06BA495B2F95202D7B0E56DDBC79A08F8FB) in the upper-left corner of the task to start a snapshot. Once the snapshot is complete, a purple block appears in the ArkTS Snapshot lane.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c6/v3/OBVHl29gRGm9puXrcSZwGg/en-us_image_0000002792863754.png?HW-CC-KV=V1&HW-CC-Date=20261205T130407Z&HW-CC-Expire=31536000000&HW-CC-Sign=7ED9785C565B2E8D77D97425B40AB35387B96C00CA783BFD7A54D1CE67AE956D)
  Click the purple block in the ArkTS Snapshot lane. The **Statistics** tab displays details for the current snapshot.
  - Constructor: constructor.
  - Count: number of objects.
  - Distance: distance from the Garbage Collection (GC) root to this object.
  - Shallow Size: actual size of the object itself.
  - Retained Size: total amount of memory that can be freed when the current object is released.
  - Native Size: size of the native memory that is referenced by this object.
  - Retained Native Size: total amount of native memory that can be freed when the current object is released.
  - Objects marked with ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/fe/v3/PBo_uFh3TU66AyCgXEMS7g/en-us_image_0000002792863728.png?HW-CC-KV=V1&HW-CC-Date=20261205T130407Z&HW-CC-Expire=31536000000&HW-CC-Sign=AB04CFE1BE59CFD95A6DCD1339C5751ED5AEFC061C3A69CFF5240BEB80676391) are global objects, which can be accessed through the global window object.
  - During capture, you can click ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f5/v3/71RmxwKLQKWAfrmJ4QPe6w/en-us_image_0000002792863712.png?HW-CC-KV=V1&HW-CC-Date=20261205T130407Z&HW-CC-Expire=31536000000&HW-CC-Sign=69535BB74116EF4BB2A2C4DE9B373D6DF92F0DF2DBE42807048F5A9BD53B7743) in the upper-left corner of the analysis task window to start memory reclamation.
  - When a segment of memory occupied by a program or process of the ArkVM tuning target is no longer accessed by the target in subsequent operations, the garbage collection mechanism automatically releases this memory back to the system, lowering the probability of program exceptions and eliminating redundant memory overhead.

#### Comparing Snapshots

In the **Comparison** tab of the ArkTS Snapshot lane, click any snapshot as the base snapshot and select another snapshot from the **CompareTo** drop-down list as the target. The comparison result of the two snapshots is displayed. The comparison covers the number of added and deleted items, number of incremental items, allocated size, released size, size increment, and more. Through iterative comparison, you can quickly pinpoint specific memory issues.

Since version 26.0.1, the **Size Delta(Allocate/Free)** column on the **Comparison** tab has been renamed to **Shallow Size Delta(Allocate/Free)**, and the **Retained Size Delta(Allocate/Free)** column has been added to analyze the size delta of retained memory.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/15/v3/EkWmBfiOR52U7UNOgaMSwA/en-us_image_0000002821823643.png?HW-CC-KV=V1&HW-CC-Date=20261205T130407Z&HW-CC-Expire=31536000000&HW-CC-Sign=40F732CB955572FF603DDD0BF2D89D7F86849D9884EE2F6B038BEA5C183A57CB)

#### Parsing App Object Name

The Ark runtime currently includes three categories of objects: Ark app objects, internal framework objects, and other JS objects. Since DevEco Studio 6.0.0 Beta1, the ArkTS Snapshot lane supports parsing of app object class names, helping you quickly locate the corresponding source code and improving troubleshooting efficiency.

1. System internal framework objects: core objects used to describe the HarmonyOS underlying framework, providing basic system capabilities. To facilitate viewing, such objects are currently classified under the constructor node (framework) in Statistics. All such objects start with _GLOBAL.
2. Ark app objects: objects used to represent specific components, modules, or resources in HarmonyOS applications. These objects must be named in the following format:
  ```
  com.example.app/MainModule@1.0.0/src/main/ets/MainPage.ets#MainPage(line: 10)[MainModule] // The format is BundleName/SelfModule@Version/FilePath/File#Class(line: xx)[RefModule].
  ```
3. Other JS objects: objects used to describe those related to the JavaScript engine in Ark Runtime, providing basic capabilities at the JavaScript language level. For example, JSArray and JSSharedObject.

In the Snapshot template, you can click the name of an Ark App Object on the **Attributes** tab to view its parsing result, helping you locate the problem. The parameters are described as follows:

- Module: module information
- Class: attribute name
- Path: path of the compiled source code You can click ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1e/v3/oMt9HCkbRIiAzNrgCpHMRQ/en-us_image_0000002792863710.png?HW-CC-KV=V1&HW-CC-Date=20261205T130407Z&HW-CC-Expire=31536000000&HW-CC-Sign=AD0DA57403905DC7010EDF52C3393F139BBDBC531E0D3653344DFE8B95398A49) next to the attribute name to navigate to the corresponding code in the project, facilitating debugging.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b4/v3/D_mxnzhaTcWIv44gYH4Zeg/en-us_image_0000002792863746.png?HW-CC-KV=V1&HW-CC-Date=20261205T130407Z&HW-CC-Expire=31536000000&HW-CC-Sign=C8EE5F8D027BEB71AFC872334A491925E5B05FBCED031385BE9628E64BF7A68B)

If the app is built in release mode with source code obfuscation enabled, the obfuscated data of Ark app objects will be displayed. You can view the source code information of the selected app object on the **Attributes** tab.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e1/v3/iKB1MN2EQSqINSPmgikjxw/en-us_image_0000002821823645.png?HW-CC-KV=V1&HW-CC-Date=20261205T130407Z&HW-CC-Expire=31536000000&HW-CC-Sign=A25717029886CC0CE519DEE48C84B88E0F045D2B0D42949FFA4BB520E9A61F81)

- Ensure that the project code path matches the parsing information. Otherwise, the navigation may fail.
- System internal framework objects (framework) provide only basic information and do not support navigation.
- line=0 after an object name indicates an invalid line number and cannot be used for navigation.

#### Checking Node Attributes and Reference Chains

In the **Statistics** and **Comparison** tabs of the ArkTS Snapshot lane, expand all instance object nodes to view **Fields** and **References**, which represent the attributes and reference chain information of the instance object, respectively. Alternatively, click an instance object and search for **Fields** and **References** in the **More** area on the right.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/10/v3/LlSAt8XyTvmEj8fhx2CPEQ/en-us_image_0000002821743617.png?HW-CC-KV=V1&HW-CC-Date=20261205T130407Z&HW-CC-Expire=31536000000&HW-CC-Sign=40CF23C31B83DD11544A74F193B68D86D7B88287EA300ED70333F9038C38A9B3)

#### Redirecting to a Node

When viewing memory objects, object properties, and reference chains on the **Comparison** tab of the ArkTS Snapshot lane, click the redirection icon at the end of the row containing the target object to navigate to the object on the **Statistics** tab for detailed information.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c8/v3/JS-PSN8MQfi9W7R__cgE9Q/en-us_image_0000002792863744.png?HW-CC-KV=V1&HW-CC-Date=20261205T130407Z&HW-CC-Expire=31536000000&HW-CC-Sign=98FD18AD562175951E85AB797ACB2A607A9E69153855194D8770457C1FF2050E)

#### Switching Between Historical Nodes

In the ArkTS Snapshot lane, after you perform node redirection between **Comparison** and **Statistics**, click the left or right arrow in the lower-left corner of the **Details** panel to move forward or backward to the next or previous historical node. This feature is available only when the left or right arrow is not dimmed.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8d/v3/L-6MiVLwRsmYS_y1zznvsw/en-us_image_0000002793023680.png?HW-CC-KV=V1&HW-CC-Date=20261205T130407Z&HW-CC-Expire=31536000000&HW-CC-Sign=8B7FFE98B5DB47D435CB4C72BE22C086CB584E264E37F57FDD88A24F39E38F85)

#### Obtaining the Dominator Tree of a Node

Since version 26.0.0, the ArkTS Snapshot lane supports one-click retrieval of the dominator tree. The system constructs a dominator tree of memory objects with GC Roots as the root nodes. After selecting an instance node, you can view its dominator tree in the **Dominator Paths** tab on the right pane.

In a dominator tree structure, a node is defined as the dominator of a target object if every path to the target object must pass through this node. By displaying the dominator chain from GC Roots to the target instance on the dominator tree, the system strips complex redundancies and cross-references, and directly locates the dominator responsible for the memory leak. Breaking the dominator on this path frees the associated memory, enabling more accurate and efficient resolution of memory leak issues.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/46/v3/RMGbzNu2S5KGa6KQvoWilg/en-us_image_0000002793023672.png?HW-CC-KV=V1&HW-CC-Date=20261205T130407Z&HW-CC-Expire=31536000000&HW-CC-Sign=5C279A51E778166070E30536C090E598EBB11D2D60B0063B739336792D9641AE)

#### Expanding a Reference Chain Towards Minimum Reference Distance

The ArkTS Snapshot lane supports one-click expansion of reference chains towards the minimum reference distance. The minimum reference distance refers to the shortest path from GC Roots to the selected instance object. Each step along this path decrements the **Distance** value by 1, ultimately reaching a node with Distance = 1. This provides clear visibility of which objects hold references to the target instance, enabling rapid root cause analysis.

#### DevEco Studio 6.1.0 Beta2 or Later

Select an instance node. The system calculates the shortest reference path from the GC Roots to the selected object and displays it in the **Shortest Paths** tab on the right pane.

In version 26.0.0 or later, clicking ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/76/v3/l3rjjjK2TL6yxkYh438Xcw/en-us_image_0000002793023694.png?HW-CC-KV=V1&HW-CC-Date=20261205T130407Z&HW-CC-Expire=31536000000&HW-CC-Sign=EF786557F5BC068209A21F9F76194BBF40DA8DDF41023AEFFDBC74A3599E7AE9) on the left of the **Shortest Paths** tab exports the data on the tab to the local side.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/05/v3/rcCfeMP9TXmKnLZQ_3398g/en-us_image_0000002792863732.png?HW-CC-KV=V1&HW-CC-Date=20261205T130407Z&HW-CC-Expire=31536000000&HW-CC-Sign=DE0259E78726AFBEC58354FFB97E21D1113F8365580683AC66F76D9536288789)

Since version 26.0.0, when an app is built in release mode and source code obfuscation is enabled, **Constructor** displays obfuscated source file paths. If the debug app has the corresponding **nameCache** file, click the **Show SourceClassName** button to display the original unobfuscated source paths. Otherwise, import the **nameCache** file corresponding to the debug app before clicking the button.

In addition, if the debug app has the corresponding **SourceMap** file, click the ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/16/v3/DfSsDOwyRt6qkjQZh-zdDw/en-us_image_0000002793023700.png?HW-CC-KV=V1&HW-CC-Date=20261205T130407Z&HW-CC-Expire=31536000000&HW-CC-Sign=409A8481AD4DBC3113274C465CC8653ECC4574A7D012DE69EFBF078133ED5A35) icon next to the source path to jump directly to the code location within the project for quick debugging. If no **SourceMap** file exists, import the **SourceMap** file for the debug app first, and then click the icon.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/0e/v3/dKLeYH6GTA2g9AVkiLM0HQ/en-us_image_0000002821743625.png?HW-CC-KV=V1&HW-CC-Date=20261205T130407Z&HW-CC-Expire=31536000000&HW-CC-Sign=DDFA6BAFC1D69DF6350A6B56BE4C9414EC453FF88589029EE7D6725E8E014D31)

#### Versions Earlier Than DevEco Studio 6.1.0 Beta2

Select a problematic instance node. When the **Path to GC Root** button in the bottom search bar becomes available, click it to enable the system to calculate the shortest reference path from the GC Roots to the selected node and display it in the **Shortest Paths** tab on the right.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d2/v3/XQoZUeSkQzWoL7pXM2Z_iQ/en-us_image_0000002821743659.png?HW-CC-KV=V1&HW-CC-Date=20261205T130407Z&HW-CC-Expire=31536000000&HW-CC-Sign=233AC8AD5CE6055654257125E796887440A94543FD8BCCA91DAD21E554593014)

Currently, the single-root path search (default), search with a specified number of root paths, and all-root path search are supported.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3f/v3/1nXPfKtdSRexLbVJjQySIA/en-us_image_0000002821823631.png?HW-CC-KV=V1&HW-CC-Date=20261205T130407Z&HW-CC-Expire=31536000000&HW-CC-Sign=6F273EF2ACE1EDC5D28CB3CA9DCA4F19ADC61676C763FD66DB54899AAF710CF2)

Once you set the search mode and click **OK**, the **More** area on the right automatically switches to the **Shortest Paths** tab to display the search results.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/12/v3/9gsehQVTQZagyVvPZcVtcA/en-us_image_0000002793023708.png?HW-CC-KV=V1&HW-CC-Date=20261205T130407Z&HW-CC-Expire=31536000000&HW-CC-Sign=E01ABF04FB2B3EB199F268CDBAE7A77B3018E8A6B7B1B5C2BAC84F61A34F9C40)

#### Merged Incoming References

Since DevEco Studio 6.1.1 Beta1, on the **Statistics** tab of the ArkTS Snapshot lane, you can select a constructor or an instance node, click **References** in the search bar at the bottom, and confirm the operation. The **Merged Incoming References** tab on the right displays the shortest paths from all instances under the selected constructor to GC Roots.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6b/v3/4ZlH9eAUSaSheZVjBmYs9Q/en-us_image_0000002792863748.png?HW-CC-KV=V1&HW-CC-Date=20261205T130407Z&HW-CC-Expire=31536000000&HW-CC-Sign=3B1AE2C10212629CCFA778C00FBBA55D5798FB607264EBB0BFFEA51544AAA8FE)

In 26.0.1 and later versions, on the **Statistics** tab of the ArkTS Snapshot lane, you can select a constructor, or drag with the left mouse button held down to select multiple constructors (alternatively, use **Ctrl+Click**, or **Command+Click** on macOS), then click **References** in the bottom search bar and confirm. On the **Merged Shortest Paths** tab on the right, you can view the shortest paths from all instances under the constructor(s) to GC Roots, or switch the direction to view the shortest paths from GC Roots to all instances under the constructor(s).

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e7/v3/_8StoxsvQXyv4YAbyNzhMA/en-us_image_0000002821743631.png?HW-CC-KV=V1&HW-CC-Date=20261205T130407Z&HW-CC-Expire=31536000000&HW-CC-Sign=2E20286C5F95CD7F61309CCCB05F9FC43B7B34F525059044F37194E02B1AE7FD)

#### Displaying Constructors or Objects by Clustering

#### Version 26.0.1 and Later

The **Statistics** and **Comparison** tabs of the ArkTS Snapshot lane support the following clustering rules, constructors, and objects.

**Supported constructor types**: all constructor nodes except **GlobalEnv**, **GlobalObject**, **HiddenClass(NonMovable)**, **SourceTextModule**, **Promise**, **PromiseRecord**, **PromiseCapability**, and **(handle)**. The **LocalHandleRoot** and **GlobalHandleRoot** objects in **(handle)** support display by clustering.

**Available clustering rules**: Merge Shortest Paths, Merge Same Property, Merge Same Property and Shortest Paths, Merge Same Name, Merge Native List, and Merge Same Name and Native List.

- Merge Shortest Paths: clustering by shortest reference chain from the object to GC Roots, with segments joined by "->".
- Merge Same Property: clustering by property.
  - JSArray: clustered by property name, with segments joined by ",".
  - Proxy: clustered by the value of the target property, with segments joined by ",".
  - PromiseReaction: clustered by the value of the handler property, with segments joined by ",".
  - Other constructors that support this clustering rule: clustered by "property name :: property value," with segments joined by ",".
- Merge Same Property and Shortest Paths: clustering by property and shortest reference chain. Results from clustering by property and shortest reference chain are joined by "|".
- Merge Same Name: clustering by name.
  - LocalHandleRoot and GlobalHandleRoot: The fields under these nodes are displayed in the format "index :: property name." Properties with the same name under fields are clustered and displayed.
  - Other constructors that support this clustering rule: Instances with the same name are clustered and displayed.
- Merge Native List: clustering by native list. Instance objects are clustered and displayed based on the native stack information on the Native List tab on the right.
  - If the Native List tab does not exist or contains no data, objects are clustered under NoNativeCallTree.
  - If the Native List tab contains only system code, objects are clustered under the group representing all call stacks and joined by "->".
  - If the Native List tab contains both custom code and system code, objects are clustered under the group representing custom code and joined by "->".
- Merge Same Name and Native List: clustering by name and native list. Results from clustering by name and native list are joined by "|".

The following table lists the clustering rules applicable to constructors or objects.

| Constructor/Object | Supported Clustering Rules |
| --- | --- |
| All constructor nodes except **GlobalEnv**, **GlobalObject**, **HiddenClass(NonMovable)**, **SourceTextModule**, **Promise**, **PromiseRecord**, **PromiseCapability**, **(handle)**, **(string)**, **(closure)**, **(framework)**, and **(array)** | Merge Shortest Paths, Merge Same Property, and Merge Same Property and Shortest Paths |
| **(string)** | Merge Shortest Paths |
| **(closure)**, **(framework)**, and **(array)** | Merge Shortest Paths, Merge Same Property, Merge Same Property and Shortest Paths, and Merge Same Name |
| **LocalHandleRoot** and **GlobalHandleRoot** | Merge Same Name, Merge Native List, and Merge Same Name and Native List |

The following table lists reasons why certain constructor nodes do not support clustering.

| Constructor Node | Reason for Not Supporting Clustering |
| --- | --- |
| **GlobalEnv** and **GlobalObject** | Unique objects in the VM. Clustering is not required. |
| **HiddenClass(NonMovable)** | Created internally by the VM and related to object storage addresses. You do not need to pay attention to them, so clustering is not required. |
| **SourceTextModule** | Created by the system to manage module-level objects. Each **SourceTextModule** corresponds to a .ts file and is already clustered automatically. |
| **Promise**, **PromiseRecord**, and **PromiseCapability** | Internal objects used during asynchronous task creation. You do not need to pay attention to them. For details, see the clustering results of **PromiseReaction**. |
| **(handle)** | There are four fixed objects in a node, and no further clustering is required. |

For **LocalHandleRoot** and **GlobalHandleRoot** objects, supported clustering rules vary across templates:

- The Allocation template supports three clustering rules: Merge Same Name, Merge Native List, and Merge Same Name and Native List.
- The Snapshot and ComMemory templates support only Merge Same Name.

After you select a constructor or an object on the **Statistics** or **Comparison** tab, the button in the bottom search bar becomes clickable. Click this button and configure the clustering rule. When you expand a constructor, contents will be displayed following the configured rule. The following uses the **Statistics** tab as an example.

When clustering is performed on the **Comparison** tab, **New** and **Delete** objects are not distinguished separately.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c1/v3/frASvQkuTgucXAlHtP3n0Q/en-us_image_0000002821743635.png?HW-CC-KV=V1&HW-CC-Date=20261205T130407Z&HW-CC-Expire=31536000000&HW-CC-Sign=C397D7A195350D3C49CC0124D1185FC64E1BAAA7E7B234222B0B960D9181BB15)

When you select a constructor node that does not support clustering, hover over the question mark icon next to the button at the bottom, and a tooltip will appear explaining why clustering is not supported.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8f/v3/otnPUMw2QaKB4OmXf7TwSg/en-us_image_0000002821743633.png?HW-CC-KV=V1&HW-CC-Date=20261205T130407Z&HW-CC-Expire=31536000000&HW-CC-Sign=043D6221DB0738830E53E81E3D824A32932DD0A5D5A9CB2B81B553D51F4E7FAD)

#### Version 26.0.0

Since version 26.0.0, the **Statistics** tab in the ArkTS Snapshot lane supports displaying constructors and objects using different clustering rules.

Currently, supported constructor types include **JSObject**, **JSSharedObject**, **JSArray**, **Proxy**, and **(string)**, and supported object types include **LocalHandleRoot** and **GlobalHandleRoot**.

Available clustering rules include: Merge Shortest Paths, Merge Same Property, Merge Same Property and Shortest Paths, ClassName, NativeList, and Merge ClassName and NativeList.

- Merge Shortest Paths: clustering by shortest reference chain from the object to GC Roots, with segments joined by "->".
- Merge Same Property: clustering by property.
  - JSObject and JSSharedObject: clustered in "property name :: property value" format, with segments joined by ",".
  - JSArray: clustered by property name, with segments joined by ",".
  - Proxy: clustered by the value of the target property, with segments joined by ",".
- Merge Same Property and Shortest Paths: clustering by property and shortest reference chain. Results from clustering by property and shortest reference chain are joined by "|".
- ClassName: clustering by class name. Fields with the same property name under fields are clustered and displayed.
- NativeList: clustering by native list. Instance objects are clustered and displayed based on the native stack information on the Native List tab on the right.
  - If the Native List tab does not exist or contains no data, objects are clustered under NoNativeCallTree.
  - If the Native List tab contains only system code, objects are clustered under the group representing all call stacks and joined by "->".
  - If the Native List tab contains both custom code and system code, objects are clustered under the group representing custom code and joined by "->".
- Merge ClassName and NativeList: clustering by class name and native list. Results from clustering by class name and native list are joined by "|".

The following table lists the clustering rules applicable to constructors or objects.

| Constructor/Object | Supported Clustering Rules |
| --- | --- |
| **JSObject** | Merge Shortest Paths, Merge Same Property, and Merge Same Property and Shortest Paths |
| **JSSharedObject** | Merge Shortest Paths, Merge Same Property, and Merge Same Property and Shortest Paths |
| **JSArray** | Merge Shortest Paths, Merge Same Property, and Merge Same Property and Shortest Paths |
| **Proxy** | Merge Shortest Paths, Merge Same Property, and Merge Same Property and Shortest Paths |
| **(string)** | Merge Shortest Paths |
| **LocalHandleRoot** | ClassName, NativeList, and Merge ClassName and NativeList |
| **GlobalHandleRoot** | ClassName, NativeList, and Merge ClassName and NativeList |

For **LocalHandleRoot** and **GlobalHandleRoot** objects, supported clustering rules vary across templates:

- The Allocation template supports three clustering rules: ClassName, NativeList, and Merge ClassName and NativeList.
- The Snapshot and ComMemory templates support only ClassName.

After you select a constructor or an object, the button in the bottom search bar becomes clickable. Click this button and configure the clustering rule. When you expand a constructor, contents will be displayed following the configured rule.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2b/v3/dYgQWD2lSSmJ9qcwF9Imrw/en-us_image_0000002793023710.png?HW-CC-KV=V1&HW-CC-Date=20261205T130407Z&HW-CC-Expire=31536000000&HW-CC-Sign=33DAA8D4744A0F3432918C053F44D70567FE313AE518B495D164713E7D99B6E3)

#### Visualizing Reference Chains

Since DevEco Studio 6.0.0 Beta1, the ArkTS Snapshot lane displays all reference chains in graph form. The system calculates the reference nodes around the target node and clearly presents the object's reference relationship in a relationship graph, making it easy to locate the root cause of issues.

Select an instance node or a reference node. When the **Visualization** button in the bottom search bar becomes available, click it and configure the search mode to enable the system to calculate the reference nodes around the selected node and display the reference relationship on the **Graph** tab.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a9/v3/OJyQZQswRpyw6tsCw7K5Pw/en-us_image_0000002821823661.png?HW-CC-KV=V1&HW-CC-Date=20261205T130407Z&HW-CC-Expire=31536000000&HW-CC-Sign=8FEE634C7E60F40EE56F7A3491E2EFDB53AE7E14690652580933A7890A395710)

A maximum of 30 reference nodes can be displayed. By default, 20 reference nodes are displayed. Currently, the following two reference chain expansion modes are supported:

- Retained Size: displays reference nodes by retained size in descending order.
- Distance: displays reference nodes by distance in ascending order.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/19/v3/HWgeFB3sRV-JarYvETe6PQ/en-us_image_0000002821743637.png?HW-CC-KV=V1&HW-CC-Date=20261205T130407Z&HW-CC-Expire=31536000000&HW-CC-Sign=14B9A8F3C41FAFAD4A643D3C3C018F86CA1DFCB2E74B8154EA72EC0E49B7843F)

Once you set the search mode and click **OK**, the bottom tab will automatically navigate to the **Graph** tab to display the search results. The central node is marked in red, and the line segments indicate the reference relationship between the two connected nodes.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/25/v3/hDZ6LyuxQomV5Pr0r4Z68w/en-us_image_0000002793023712.png?HW-CC-KV=V1&HW-CC-Date=20261205T130407Z&HW-CC-Expire=31536000000&HW-CC-Sign=A8CDC29AD64248BA8DF3EB828770F604DA6AF319ECD9604DDB5A5C3CBC80404C)

You can select a node to display its details on the **More** pane on the right, which includes the **Fields**, **References**, **Dominator Paths**, and **Shortest Paths** tabs. When you hover the pointer over a node or line segment in the graph, a tooltip will display the corresponding detailed information. The graph area supports dragging to pan and zooming via Ctrl + mouse wheel.

When you right-click a node, the displayed context menu includes the following options:

- Show More References: displays more reference chains of the current node. After this search mode is configured, the reference chain graph centered on the node is regenerated.
- Show Path to GC Root: displays the path from the current node to the GC root. After this search mode is selected, the reference chain graph centered on the node to the GC root is regenerated.
- Redraw with this node: redraws the reference chain graph centered on the node.
- Reveal in Statistics: displays the node on the Statistics tab.
- Clear Diagram: clears all content in the current graph and the activation status in the bottom bar.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1e/v3/ofswQsCsSAmXoRXymCV6cA/en-us_image_0000002793023696.png?HW-CC-KV=V1&HW-CC-Date=20261205T130407Z&HW-CC-Expire=31536000000&HW-CC-Sign=9450BD3FC420A7DD03C4741E564F6CDFEBD96E03BEE02497F15DB5BBE4E433A3)

After selecting **Show More References**, **Show Path to GC Root**, or **Redraw with this node**, you can click the left or right arrow in the lower-left corner of the details area to navigate back to the previous graph or forward to the next graph, respectively. In this way, you can switch between multiple (a maximum of three) graphs. This feature is available only when the left or right arrow is not dimmed.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ac/v3/wI6w0V0kTNWvZPsLwUdEVg/en-us_image_0000002821743643.png?HW-CC-KV=V1&HW-CC-Date=20261205T130407Z&HW-CC-Expire=31536000000&HW-CC-Sign=B880EADE3CE3D0F56E5A5F452E5A7334E28C135052B65DF5CAECA30FCAC3FFC8)

#### Searching for Memory Objects

The **Statistics** and **Comparison** areas of the ArkTS Snapshot lane support memory object search by object name. You can enter an object name in the bottom search box to perform a fuzzy search.

In version 26.0.0 and later, the search box at the bottom of the **Statistics** area allows you to locate the target object by object ID in the format of "@id".

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b2/v3/jrNuuz9qQ-OQoWFBl1JGeg/en-us_image_0000002821823637.png?HW-CC-KV=V1&HW-CC-Date=20261205T130407Z&HW-CC-Expire=31536000000&HW-CC-Sign=0C80738158B7AD89B11619D00EA189176111DFD866CC81E0765C740B3D950227)

#### Importing Memory Snapshot Files Offline

For version 26.0.0 and later, you can import one or more .rawheap files separately. The tool will automatically import the matching .jsleaklist files. The import fails if no matching .jsleaklist files can be found. You can also import one or more .jsleaklist files, and the tool will automatically import the matching .rawheap files. Alternatively, import one or more .heapsnapshot or .rawheap files first, and then manually import the matching .jsleaklist files.

For versions earlier than 26.0.0, you can import one or more .heapsnapshot or .rawheap files first, and then manually import the matching .jsleaklist files.

- When importing files, ensure that the selected .rawheap file and the matching .jsleaklist file are in the same folder.
- The size of a single .heapsnapshot or .rawheap file cannot exceed 1.5 GB, and the size of a single .jsleaklist file cannot exceed 30 MB.
- A maximum of 10 files can be imported in batches.
- Simultaneous import of .rawheap and .jsleaklist files is supported.
- For files generated by JSLeakWatcher, a .rawheap file and a .jsleaklist file are considered matching if they share the same file name. The .jsleaklist file and the .heapsnapshot file are matched by the hash value contained in the files.

1. Click **Open File** in the **Create Session** area on the DevEco Profiler main page to import .heapsnapshot, .rawheap, or .jsleaklist files.
2. After the offline import succeeds, memory leak objects collected by JSLeakWatcher are displayed on the **Leaks** pane.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ef/v3/ewBdNhyASnaklWaKf9HVCA/en-us_image_0000002821823651.png?HW-CC-KV=V1&HW-CC-Date=20261205T130407Z&HW-CC-Expire=31536000000&HW-CC-Sign=3D22DF9B9CF40B1D63095EAE037B3A7D6CC1DCC762049B3EAE1031C80EC96201)

#### Parsing Memory Objects

Since DevEco Studio 6.1.0 Beta2, DevEco Profiler allows you to import [nameCache](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-exception-stack-parsing-principle#section19215122372720) files (code obfuscation products) and [sourceMap](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-exception-stack-parsing-principle#section666114451518) files (ArkTS debugging products) to restore the file names and paths. The **nameCache** file is used as an example.

Before the file is imported, the **Class** field shows **y10**.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/30/v3/cUbyWrdeSfGOmKF76U2D7g/en-us_image_0000002792863714.png?HW-CC-KV=V1&HW-CC-Date=20261205T130407Z&HW-CC-Expire=31536000000&HW-CC-Sign=87C17BC993C299A6178C25B1BA42D2E0897EE273E827952D3463DD3B5E15DB12)

After the **nameCache** file is imported by clicking ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ea/v3/sDYXTIh7Q1W1U2D9HtvlYA/en-us_image_0000002792863734.png?HW-CC-KV=V1&HW-CC-Date=20261205T130407Z&HW-CC-Expire=31536000000&HW-CC-Sign=97F3C19E299EA735ED8C17B7B348CDB78289E642178DFD4674E5792CEB5B0B55) on the toolbar, the **Class** field shows the file name **TestLaunchPage**.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/eb/v3/08DJZm38QjGhP2Q8P6GD8w/en-us_image_0000002821743629.png?HW-CC-KV=V1&HW-CC-Date=20261205T130407Z&HW-CC-Expire=31536000000&HW-CC-Sign=66C3201B0B118EB88DE2FAA4C9F779FC4F069C902E0B1EC953D4B1A9F5610D51)
