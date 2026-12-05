---
title: "Analyzing Web Page Memory Using DevTools"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/use-jsvm-about-analyze-memory-usage
fileName: use-jsvm-about-analyze-memory-usage
lang: en
section: "Guides and API references > Guides > NDK Development > Code Development > Using JSVM-API > JSVM Performance Debugging Guides"
updated: "2026-12-02 11:46:59"
---
# Analyzing Web Page Memory Using DevTools

#### Enabling DevTools

DevTools is a built-in tool of the Chrome browser. After you [download](https://www.google.com.hk/intl/en_uk/chrome/) and launch Chrome, press **F12** or **Shift+Ctrl+I** on the page where memory analysis is needed to start DevTools.

#### Obtaining JS Heap Memory Snapshots

On the **Memory** panel, select **Heap snapshot** and click **Take snapshot** to capture a memory snapshot of the current page.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c5/v3/tWb0vekNRRWcHY5e248S_w/en-us_image_0000002828670609.png?HW-CC-KV=V1&HW-CC-Date=20261205T130512Z&HW-CC-Expire=31536000000&HW-CC-Sign=A02129A9B87C318376DCC8822753E62854815F641A1C59350D9905A6F2F900A1)

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/bd/v3/hB_b9n4cQUKUrRrbW5W82Q/en-us_image_0000002800270722.png?HW-CC-KV=V1&HW-CC-Date=20261205T130512Z&HW-CC-Expire=31536000000&HW-CC-Sign=9CFC671287F7CAA0F98E33FEF813E9BDC90092DD903E95D88F9FFB67E03B4E2E)

#### Analyzing Heap Snapshots

#### Summary

The **Summary** tab displays the overview of the current memory snapshot. Key details include:

- **Constructor**: the constructor of an object.
- **Distance**: distance from the reference chain of the GC root to the object. If the distances of objects of the same type are different, the code logic may be incorrect.
- **Object Count**: total number of objects constructed by the current constructor, which is a gray number next to the constructor.
- **Shallow Size**: memory size occupied by an object.
- **Retained Size**: total memory that the system VM can release after an object is released.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/37/v3/NB0-s_7wQH2_DsXuZim87g/en-us_image_0000002800110786.png?HW-CC-KV=V1&HW-CC-Date=20261205T130512Z&HW-CC-Expire=31536000000&HW-CC-Sign=71BC7FD858F35C7D4CAEFE61E05FC4B85EC0B6348A6C43DFD4CD4002639EE2BD)

A filter panel on the right side of the **Summary** tab allows you to focus on specific objects. For example, selecting "Objects allocated between Snapshot 2 and Snapshot 3" (as shown below) helps locate where memory issues occur.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3e/v3/Y8Mjp_0YSRGL4vGzbVkLUQ/en-us_image_0000002828550679.png?HW-CC-KV=V1&HW-CC-Date=20261205T130512Z&HW-CC-Expire=31536000000&HW-CC-Sign=3F095A1ACE226ED483181090162BB3E867270655E79B44BC368D2B89ABA996F5)

#### Comparison

In **Comparison**, you can compare the current snapshot with another snapshot to track the changes of object properties and memory usage. Key details include:

- **Constructor**: constructor of an object.
- **New**: number of new objects created under the object constructor.
- **Deleted**: number of new objects deleted under the object constructor.
- **Delta**: difference between new objects and deleted objects.
- **Alloc Size**: size of the memory allocated for two snapshots.
- **Freed Size**: size of the memory released for two snapshots.
- **Size Delta**: difference between **Alloc Size** and **Freed Size**.

You can analyze memory issues by comparing the differences between snapshots on the **Comparison** tab.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d8/v3/5V-pehL-RS6inUuqn3mnnA/en-us_image_0000002828670611.png?HW-CC-KV=V1&HW-CC-Date=20261205T130512Z&HW-CC-Expire=31536000000&HW-CC-Sign=BE3C870385853267FA5C89BD15E8A4519BB2BA37E9A7365D7C577A1B1174E132)

#### Containment

**Containment** provides a top-down tree view that allows you to browse and explore the contents of heap memory. You can use it to analyze the reference relationships of any variable.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/73/v3/9ctMy6fJS3CXjoOzLTbexw/en-us_image_0000002800270724.png?HW-CC-KV=V1&HW-CC-Date=20261205T130512Z&HW-CC-Expire=31536000000&HW-CC-Sign=4C053ACAFAD20CDAE092CAF1C53A0428159604ADE108C0048F8223F749BFC3E6)

#### Statistics

**Statistics** displays the memory usage ratio of different object types in a pie chart.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/af/v3/cF4WB9C_TPWhhy68mpGpGQ/en-us_image_0000002800110788.png?HW-CC-KV=V1&HW-CC-Date=20261205T130512Z&HW-CC-Expire=31536000000&HW-CC-Sign=D1AC63B88F238E461E790B27665362665CC3AA246364B895C31C73935AA5B6FB)

#### Memory Leak Analysis Process

1. Open a page where memory leaks may occur and enable DevTools. The following figure shows a page from the [memory-leak-simulation](https://github.com/Buchatech/JavaScript-Memory-Leak-Simulation) project on GitHub. This page simulates a memory leak scenario by setting a global array and continuously pushing the 'memory leak' string into it.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/fd/v3/LQyKRPN3R_G4MRoc3rdkwA/en-us_image_0000002828550681.png?HW-CC-KV=V1&HW-CC-Date=20261205T130512Z&HW-CC-Expire=31536000000&HW-CC-Sign=055814876006B9EF5A7F28450B7B1A5D707A87EF307F6D553DF64A043E25AE3F)
2. Record user operations that may cause memory leaks on the **Performance** tab to identify the specific operations or components triggering leaks. As shown in the following figure, the web page has been loaded, but the memory keeps increasing, indicating that a memory leak may occur. For web pages that contain a large number of dynamic components and frequently perform DOM operations, the memory curve may fluctuate. Observe the minimum memory value. If the minimum memory value increases gradually, the web page may have a memory leak.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/50/v3/airMM2xsTFSts1TfO8WZIg/en-us_image_0000002828670613.png?HW-CC-KV=V1&HW-CC-Date=20261205T130512Z&HW-CC-Expire=31536000000&HW-CC-Sign=6A01EA466E1D823ACF15DF2CA8964DF9DD7D3F5310223B3D2C4514C932DA31F0)
3. Take the first heap snapshot of the web page. It is found that the **Array** object occupies 24 MB memory, which is significantly higher than the normal value (usually within several MB). Therefore, a memory leak may occur on this object.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f9/v3/ckpa4JhxRdO67GyOi92gAw/en-us_image_0000002800270726.png?HW-CC-KV=V1&HW-CC-Date=20261205T130512Z&HW-CC-Expire=31536000000&HW-CC-Sign=283F703EC2FABFF8B9127608462E4A5C06194ADA1F22C46090BEF6A68AC3B43E)
4. Perform operations that may trigger memory leaks on the page. Take a second heap snapshot after completing the operations, then select "Objects allocated between Snapshot 2 and Snapshot 3". It shows the **Array** constructor newly occupies approximately 20 MB of memory.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/be/v3/cut_yWW9Qmqozy_Q-e2wNg/en-us_image_0000002800110790.png?HW-CC-KV=V1&HW-CC-Date=20261205T130512Z&HW-CC-Expire=31536000000&HW-CC-Sign=7107AFD3B3BDE80AC841356DC8BC25C6E72740EDAED12F3C8913BDB8307B332F)
5. Open the **Comparison** tab, select snapshot 3, and use snapshot 2 as the reference. The results show the **Array** constructor created 5,010 new objects, occupying 20.1 MB but releasing only 184 B. Therefore, the memory leak occurred in **Array**.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/24/v3/9wOiMxSFRoKMIRI0kMq7zQ/en-us_image_0000002828550683.png?HW-CC-KV=V1&HW-CC-Date=20261205T130512Z&HW-CC-Expire=31536000000&HW-CC-Sign=B0B7D9F126E73AD91B8F78BB0ACC4F45DE964D33DC69548F96E54E8C105B88EB)
6. Record a heap snapshot for 1 to 2 minutes to obtain a **Summary** view with a timeline, which is similar to the view on the **Performance** page. This helps identify which actions caused memory usage changes. Select **Allocations on timeline**, and click the recording button. After the test action is complete, stop the recording to generate the memory heap timeline view.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ac/v3/H6zsh24nRfCj4G0xzgZx1Q/en-us_image_0000002828670615.png?HW-CC-KV=V1&HW-CC-Date=20261205T130512Z&HW-CC-Expire=31536000000&HW-CC-Sign=7E9C419C76773501E20CEF93F26E0490C322CE05978ED65B8949615DDC1B8CAB)
7. On the result timeline, you can drag the left mouse button to select the target time range and view memory allocations during that period. The highlighted area in the image below shows the **Array** constructor created 2,000 new objects in the selected time frame. This feature clarifies the impact of different operations on memory.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8f/v3/662paxS6TRu32U3624ubqw/en-us_image_0000002800270728.png?HW-CC-KV=V1&HW-CC-Date=20261205T130512Z&HW-CC-Expire=31536000000&HW-CC-Sign=F9048DC67D5ED4E30FBF88BF4C6F61121C15370CA79512E4D3BEE0B39D2FFD28)
