---
title: "Detecting JavaScript Memory Leaks"
source: https://developer.huawei.com/consumer/en/doc/doccenter-app-quality/bpta-stability-js-memleak-detection
fileName: bpta-stability-js-memleak-detection
lang: en
section: "Best practices > Application Quality > Stability  > Stability Detection > Development-State Stability Detection > Resource Leak Detection > Detecting Memory Leaks"
updated: "2026-11-23 13:54:06"
---
# Detecting JavaScript Memory Leaks

#### Detecting VM Memory Leaks Using Snapshot

#### Viewing Snapshot Details

1. Create a Snapshot-based tuning analysis task. For details, see In-depth Capture for Problem Locating.
  - In the task analysis window, you can zoom the timeline in or out by holding Ctrl and scrolling the mouse wheel, and pan it left or right by holding Shift and scrolling the mouse wheel. Alternatively, you can zoom the timeline in or out by pressing W or S, and pan it left or right by pressing A or D.
  - You can hover the pointer over any position in the lane and press M to add a single-point marker.
  - You can rectangle select a time period and press Shift+M to add a time period marker.
  - In the task analysis window, you can press Ctrl+, to select a single-point marker forward, and press Ctrl+. to select a single-point marker backward.
  - In the task analysis window, you can press Ctrl+[ to select a time period marker forward, and press Ctrl+] to select a time period marker backward.
2. Set an ArkTS Snapshot lane.
  Click ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c9/v3/yWAf2Qy0Q5SlQvtRhG9ryQ/en-us_image_0000002795563944.png?HW-CC-KV=V1&HW-CC-Date=20261205T130730Z&HW-CC-Expire=31536000000&HW-CC-Sign=CE7B4B699160E2BF50B7221787ADD6E3114501F69B792D4902289E8520636D9B) in the upper-left corner of the task to add or delete a lane. Click this button again to close the setting and make the setting take effect.
3. After the capture starts, you can view the memory usage of the Memory lane and click ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9f/v3/Nk14F7iQRbSquCeYXMAxgQ/en-us_image_0000002824003971.png?HW-CC-KV=V1&HW-CC-Date=20261205T130730Z&HW-CC-Expire=31536000000&HW-CC-Sign=96D884C4E8ECC7D5635992A1A0793C56948F129C66BE4CCC7456397338365C9F) in the upper-left corner of the task to start a snapshot.
  The purple block in the ArkTS Snapshot lane indicates that the snapshot is complete.
  - During capture, you can click ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d0/v3/VRiTw_h3Ro-e1eYC9fqIyw/en-us_image_0000002824003969.png?HW-CC-KV=V1&HW-CC-Date=20261205T130730Z&HW-CC-Expire=31536000000&HW-CC-Sign=9D8385BDBD15531F7F2576D20B5C06154906D16F8569AD8B9D5576C3150EFCAD) in the upper-left corner of the analysis task window to start memory reclamation.
  - When the garbage collector determines that a block of memory allocated by a program or process of the ARK VM tuning target is no longer reachable, it automatically reclaims that memory. This reduces the risk of program errors and unnecessary memory consumption.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c/v3/5g3J-fu6RYyMjXDq7BG0BA/en-us_image_0000002824003973.png?HW-CC-KV=V1&HW-CC-Date=20261205T130730Z&HW-CC-Expire=31536000000&HW-CC-Sign=8C57B987DDA51218480F53E1A922A928E3A97D4B4143AF713B1B6873AB9AFB15)

The **Statistics** tab displays details about the current snapshot.

- Constructor: constructor.
- Distance: distance from the GC root to this object.
- Shallow Size: actual size of the object itself.
- Retained Size: total amount of memory that can be freed when the current object is released.
- Native Size: size of native memory referenced by the object.
- Retained Native Size: total amount of native memory that can be freed when the current object is released.
- The digit x next to the constructor name indicates the number of objects of this type. You can click the collapse button to expand the objects.
- Click any object in the list. The path from GC roots to the object is displayed in the right pane. Through this path, you can see which entity holds the handle to the object.
- Objects marked with ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7b/v3/QMi4ORxsTN6eNWg-r9IXiQ/en-us_image_0000002795563956.png?HW-CC-KV=V1&HW-CC-Date=20261205T130730Z&HW-CC-Expire=31536000000&HW-CC-Sign=20160567A00CCD038AD2A5BE671FA47E4B01F155CDEF7C9D8827D4091E287EEF) are global objects, which can be accessed through the global window object.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/46/v3/Dpw74yHESh-YygWgW8sMcA/en-us_image_0000002823963997.png?HW-CC-KV=V1&HW-CC-Date=20261205T130730Z&HW-CC-Expire=31536000000&HW-CC-Sign=9C670055F51C4521EA2A6007A364D771B461332D03DD2F5056DDA5B5F9D1E75B)

#### Viewing Node Properties and Reference Chains

On the **Statistics** and **Comparison** tabs, when you expand any instance object node, you will see **<fields>** and **<references>**. These two nodes represent the attributes (or fields) of the instance object and the reference chain of the instance object, respectively.

In the **More** area, the **Fields** and **References** tabs display the attributes of the object selected in the **Detail** area and the reference chain of the object, respectively. They provide a convenient way to view the information about the selected object without navigating away.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9d/v3/xFctNbukSEOcxihNLBULMw/en-us_image_0000002824003987.png?HW-CC-KV=V1&HW-CC-Date=20261205T130730Z&HW-CC-Expire=31536000000&HW-CC-Sign=6C4F8C67062046DC34D60C5BDD834F036BD31AD8E74F94EF5DFB76BDF098E5C2)

#### Redirecting to a Node

When viewing memory objects, object attributes, and reference chains on the **Comparison** tab, you can click the redirection icon at the end of the row of an object. This redirects you to the object on the **Statistics** tab, where you can view the detailed object information.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/71/v3/2NqK8nU3SZeZFRk0fbsx8Q/en-us_image_0000002795563946.png?HW-CC-KV=V1&HW-CC-Date=20261205T130730Z&HW-CC-Expire=31536000000&HW-CC-Sign=41E4FFF4EBAA19976FB64A399E41D4329ACE036C01C0702BF468282A61C71DB8)

#### Switching Between Historical Nodes

After switching nodes between **Comparison** and **Statistics**, you can click the left or right arrow in the lower-left corner of the **Details** panel to move forward or backward to the next or previous historical node. This feature is available only when the arrows are activated (not grayed out).

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a1/v3/_D0K34Y8QN6nqOMGuZvKWQ/en-us_image_0000002823963981.png?HW-CC-KV=V1&HW-CC-Date=20261205T130730Z&HW-CC-Expire=31536000000&HW-CC-Sign=F1E0FCBB95ADE32310FFF66D0F6679F823B6253AE31668F5FB5B7F7485D3B734)

#### Comparing Snapshots

On the **Comparison** tab, use the selected snapshot as the base and the snapshot selected from the drop-down list as the target to generate a comparison result.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/32/v3/FevFpbm4R-CWTBXYdfRJoA/en-us_image_0000002824003985.png?HW-CC-KV=V1&HW-CC-Date=20261205T130730Z&HW-CC-Expire=31536000000&HW-CC-Sign=FD4A4E70A79ACC280364DBFD9DF7F71B2450E0839897776FDD3AF7B45C1622FA) On the **Comparison** tab, compare snapshots, including the number of added objects, number of deleted objects, count delta, allocated memory size, freed memory size, and memory size delta. Through continuous comparison, you can analyze and locate memory issues.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b4/v3/xulFdLPRSTuyHNFPr1K5lA/en-us_image_0000002824003983.png?HW-CC-KV=V1&HW-CC-Date=20261205T130730Z&HW-CC-Expire=31536000000&HW-CC-Sign=17F870DA04746495A831F4AA0AC75389D049C655926EA47C933F9C9C9BE0DADE)

#### Importing Heap Snapshots Offline

You can import heap snapshots offline via the DevEco Profiler by importing one or more .heapsnapshot files.

Click **Open File** in the **Create Session** area on the DevEco Profiler main page to import .heapsnapshot files.

- The .heapsnapshot files are raw heap dump files generated by the ARK VM.
- The size of a single file to import cannot exceed 150 MB.
- A maximum of 10 files can be imported in batches.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/11/v3/paTIJuI6SomzRf38ZA9hLg/en-us_image_0000002824003989.png?HW-CC-KV=V1&HW-CC-Date=20261205T130730Z&HW-CC-Expire=31536000000&HW-CC-Sign=E71C645F6E4EC7A39C47620F096D96BA469A181C7EE9C5871BEB243943B06838) You can import a .jsleaklist file that matches the .heapsnapshot file to display the memory leak objects collected by the JSLeakWatcher.

- The .jsleaklist files are generated by the JSLeakWatcher memory leak detection framework.
- The size of a single .jsleaklist file to import cannot exceed 30 MB.
- The imported .jsleaklist file is matched with an already imported .heapsnapshot file based on a hash value within the file.
- You can import multiple different .jsleaklist files sequentially or simultaneously. Re-importing does not override previously matched files. The total number of successfully matched files must not exceed the number of imported .heapsnapshot files.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/26/v3/7DclAXp2STiyHYZwLNWqkg/en-us_image_0000002824003963.png?HW-CC-KV=V1&HW-CC-Date=20261205T130730Z&HW-CC-Expire=31536000000&HW-CC-Sign=B732A8E6C976BA5B5640688C432DD3C2B38D00EB45D387A9ED5713A19568CA57)

#### Detecting VM Memory Leaks using IDE Tools

#### Procedure

To detect memory leak issues:

1. Take a snapshot before a memory leak occurs.
2. After triggering the memory leak operation, take another snapshot.
3. Compare the two snapshots to identify the objects that may be causing the leak.
4. When multiple objects are present in the comparison view, you can repeat step 2 multiple times, comparing each with the state before the operation to observe whether any objects show a clear linear growth trend, further narrowing down the scope of potential leaking objects.

#### Recording Snapshot Data

1. Connect the device and launch the app. Click the app selection box (① in the figure below) to select the target app. Select the Snapshot template, and click Create Session or double-click the Snapshot icon (② in the figure below) to create a snapshot session.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6e/v3/Vvj27jykTouH5y6JHCy9Gg/en-us_image_0000002795403992.png?HW-CC-KV=V1&HW-CC-Date=20261205T130730Z&HW-CC-Expire=31536000000&HW-CC-Sign=5A7DA698D8B36E91325C5811FA4BFEAB3F4E296AB8216AD550D63AA5BA8CFAD0)
2. Click the triangle button to start recording.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3c/v3/lbw7jbLYQUmKSvf1E-H1aA/en-us_image_0000002823963999.png?HW-CC-KV=V1&HW-CC-Date=20261205T130730Z&HW-CC-Expire=31536000000&HW-CC-Sign=BB4D778FE1417E098E948C753D5696A0FE8EFA80E7E49BDC86D706AD9F4D0AA1)
3. Once all the lanes on the right side show "recording," it indicates that the recording is in progress. You can end the recording by clicking the square button shown in the figure or the pause button on the left.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/0a/v3/DeEdJcLXSP6BcRwRPljB9w/en-us_image_0000002795563930.png?HW-CC-KV=V1&HW-CC-Date=20261205T130730Z&HW-CC-Expire=31536000000&HW-CC-Sign=BD228317E2B3CCF804D66B12CB52866E142F83127764A6E8457C6965FC74DACA)
4. Take a snapshot: When all the lanes on the right show "recording," click the snapshot button at ① in the figure. When a purple block at ② is displayed, it indicates that the snapshot has been taken.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8b/v3/uDJ5agXxS5yw3AHGJ4EbJA/en-us_image_0000002795563940.png?HW-CC-KV=V1&HW-CC-Date=20261205T130730Z&HW-CC-Expire=31536000000&HW-CC-Sign=B5EC61A7E54D47B11015793AD6430ED0B3501BF07D08391430D1019F4C220772)
5. After the recording is complete, click the button at ① in the figure to export the recording file, and click the button at ② to import a previously exported file.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/52/v3/cNgdfDogTwuMgLUwxkBBXw/en-us_image_0000002823963985.png?HW-CC-KV=V1&HW-CC-Date=20261205T130730Z&HW-CC-Expire=31536000000&HW-CC-Sign=67F07200F88FD3E27318BCBA641BB3B812273A78BDBE8DB5DCE2E70D2F1FB7B1)

#### Common VM Memory Objects

JSObject

Expanding a JSObject object reveals its internal properties.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d1/v3/H2M9d-LKTE-GDshpfg55QA/en-us_image_0000002823963983.png?HW-CC-KV=V1&HW-CC-Date=20261205T130730Z&HW-CC-Expire=31536000000&HW-CC-Sign=246C80E45ECDDF6033EFE65AA074DAAD2ED373C81E9EE9DD88F74C1925EC0908)

The following introduces the relationships between instantiated objects, declared objects, and constructors with a specific code example:

```
class People {
  old: number;
  name: string;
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
};
let p = new People(20, "Tom");
```

The collected snapshot data is as follows.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5a/v3/75vuCDINQYC8JQqQCLWtDQ/en-us_image_0000002823963987.png?HW-CC-KV=V1&HW-CC-Date=20261205T130730Z&HW-CC-Expire=31536000000&HW-CC-Sign=C00DDA09422DED236ECCDC53B1F682557C89FC35D9DB654B327A6F5FED2EFFA8)

The object with ID 92729 corresponds to **People**, which mainly declares the object's properties and methods.

The **_proto_** property of the instance points to the object declared at the time of definition. The declared object has the constructor function. When multiple objects are instantiated, there will be multiple instantiated objects, but there will be only one declared object and one constructor function.

JSFunction

Currently, all JSFunction objects are located within the (closure) tag. Expanding this tag will reveal all the JSFunction objects.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e5/v3/LwF1PaR3QPqlLzH_QHw47A/en-us_image_0000002824003979.png?HW-CC-KV=V1&HW-CC-Date=20261205T130730Z&HW-CC-Expire=31536000000&HW-CC-Sign=ABFD80FDF3C7ADAAC1E6AC922FFABA4C62D238F8FD58D4427FD7C4D6691AB56C)

Upon expanding a function, you can see various properties within the function.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/64/v3/Et9m8cUxT46Cq8p9klrD4w/en-us_image_0000002795403996.png?HW-CC-KV=V1&HW-CC-Date=20261205T130730Z&HW-CC-Expire=31536000000&HW-CC-Sign=EF7791AF005F4AA4925F8EA6B84DA1F755C0C67E7E906B025908C539965F49D6)

**HomeObject** represents the parent object, indicating the object to which the method belongs. **_proto_** indicates the prototype object. **LexicalEnv** represents the closure context of the function. **name** represents a built-in property accessor that allows retrieval of the function name. **FunctionExtraInfo** provides additional information, such as function addresses recorded by some Node-APIs. **ProtoOrHClass** represents the prototype or hidden class.

If a function appears as **anonymous()**, it signifies an anonymous function. If it appears as **JSFunction()**, it suggests that the function may be a framework-level function without a set name upon creation. For these functions whose names are not directly visible, you can confirm their names by examining their references.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/0f/v3/o-DUXzoVRIa98tBjjDrb-g/en-us_image_0000002795403994.png?HW-CC-KV=V1&HW-CC-Date=20261205T130730Z&HW-CC-Expire=31536000000&HW-CC-Sign=3E04E327CDE3F359E121B36A2187D5EA28FC09AA358C70F8A138D2A6ED4F5C05)

LexicalEnv

Closure variable context; a closure is structured as a chain, as shown below.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f5/v3/46BSuUzFRTSgN8rD4m9BEg/en-us_image_0000002824003977.png?HW-CC-KV=V1&HW-CC-Date=20261205T130730Z&HW-CC-Expire=31536000000&HW-CC-Sign=4B6B83F981D2A1575CA7E5F54C8C2AACE9DF3D6D1DA8FF6755B1FBE3C09B05FA)

Node 733 is a closure array, where the element at index 0 is the closure of the caller (or further up the chain of callers), the element at index 1 stores debug information, and elements from index 2 onwards store the variables passed by the closure, with one variable passed in the example provided.

InternalAccessor

Built-in property accessor that includes getter and setter methods. Through the getter and setter, you can obtain and set the property value.

**Analysis Methods**

Identifying object names

For declared objects, you can determine the object name through the **constructor** property.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d2/v3/ELfAU9XDS_umocvWS_vflw/en-us_image_0000002795404000.png?HW-CC-KV=V1&HW-CC-Date=20261205T130730Z&HW-CC-Expire=31536000000&HW-CC-Sign=52CBA26732A550F4EB2EBDFEF917C78A528D5A528BE387F3350F31DAECB59FF6)

For instantiated objects, which generally do not have a constructor, you need to expand the **_proto_** property and then look for **constructor**.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b/v3/RSe1_R75SqWj04T-B_8Zww/en-us_image_0000002795404006.png?HW-CC-KV=V1&HW-CC-Date=20261205T130730Z&HW-CC-Expire=31536000000&HW-CC-Sign=C9ECC2787D1578E57EC3BA857D2C2F04E592AAC2FBB156771E4F513431410EEE)

If an object has some characteristic properties, you can search for the property names in the code to identify which specific object it is.

If there is an inheritance relationship between objects, you can continue expanding **_proto_** to trace the inheritance chain.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/89/v3/rywA4p8uQ1af8h5IpgV2dg/en-us_image_0000002795563954.png?HW-CC-KV=V1&HW-CC-Date=20261205T130730Z&HW-CC-Expire=31536000000&HW-CC-Sign=677AE66F82749A9DBB4A7B2D8B9EBAFAE51596C1AFE577F903ADA939EA34184F)

In the preceding figure, the **Man** object inherits from the **People** object.
