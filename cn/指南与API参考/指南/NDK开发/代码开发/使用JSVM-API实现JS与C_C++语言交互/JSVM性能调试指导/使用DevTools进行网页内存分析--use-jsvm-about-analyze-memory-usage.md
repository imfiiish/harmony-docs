---
title: "使用DevTools进行网页内存分析"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/use-jsvm-about-analyze-memory-usage
fileName: use-jsvm-about-analyze-memory-usage
lang: cn
section: "指南与API参考 > 指南 > NDK开发 > 代码开发 > 使用JSVM-API实现JS与C/C++语言交互 > JSVM性能调试指导"
updated: "2026-11-30 07:04:44"
---
# 使用DevTools进行网页内存分析

#### 开启DevTools

DevTools为Chrome浏览器自带工具，[下载](https://www.google.com.hk/intl/en_uk/chrome/)并启动Chrome浏览器后，在需要进行内存分析的页面按下F12或者Shift+Ctrl+I启动DevTools开发者工具。

#### 获取js堆内存快照

在内存界面下选择堆快照，点击获取快照即可对当前页面进行一次内存快照。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/92/v3/7E4sZTUaSSygL8nFGdoTFQ/zh-cn_image_0000002826633107.png?HW-CC-KV=V1&HW-CC-Date=20261205T121218Z&HW-CC-Expire=31536000000&HW-CC-Sign=F7CA7BA92279A7407BA6C48547C61BD12E8A051277B1E58D967844A0356BC2EB)

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8/v3/B-nC1oF_SkyZN6vYjz6Y-g/zh-cn_image_0000002826513167.png?HW-CC-KV=V1&HW-CC-Date=20261205T121218Z&HW-CC-Expire=31536000000&HW-CC-Sign=EDAD328E02D5348D78E1FE7580DED13A72BC919397A0BC0D2892E09F3CE1B25B)

#### 堆快照分析

#### 摘要(Summary)

摘要展示当前内存快照的概览。其中：

- 构造函数(Constructor)：表示对象的构造器。
- 距离(Distance)：与GCroot的引用链距离。当出现同一类对象距离不同的情况，要注意代码逻辑可能出现问题。
- 对象计数(Object Count)：跟在构造器后方的灰色数字，表示当前构造器所构造的对象总数。
- 浅层大小(Shallow Size)：对象自身占用的内存大小。
- 保留大小(Retained Size)：当一个对象被释放后，系统虚拟机可以释放的总内存。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7f/v3/WVl0mmktRP-0aVP8nIIvZg/zh-cn_image_0000002798153166.png?HW-CC-KV=V1&HW-CC-Date=20261205T121218Z&HW-CC-Expire=31536000000&HW-CC-Sign=E804CBE6741A2BCCD32ED4857B0DF8E16886085DE02B71671196ECB4DD3EA736)

在摘要界面的右侧有一个选择栏，用户可以选择查看特定的对象，例如下图中选择“在快照2和快照3之间分配的对象”，这样生成的摘要可以用于定位内存问题发生的位置。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/15/v3/8w8VORLLTP-uP8dfOpbrQg/zh-cn_image_0000002797993238.png?HW-CC-KV=V1&HW-CC-Date=20261205T121218Z&HW-CC-Expire=31536000000&HW-CC-Sign=AA412C2299B62AA546BA073633916A64E00E45BA22977407890575B9D71AAF32)

#### 比较(Comparison)

在比较(Comparison)中可以将当前快照与另一个快照比较，跟踪对象属性和内存占用的变化。其中：

- 构造函数：对象的构造器。
- 新对象数(New)：该对象构造器下有多少新的对象被创建。
- 已销毁(Deleted)：该对象构造器下有多少新对象被销毁。
- 增量(Delta)：新对象与被删除对象的差值。
- 分配大小(Alloc Size)：两份快照间分配的内存大小。
- 已释放大小(Freed Size)：两份快照间释放的内存大小。
- 大小增量(Size Delta)：分配大小和已释放大小的差值。

可以根据比较界面不同快照间的差异分析内存问题。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2b/v3/34mmgGbnQMa8_7ybOQN12w/zh-cn_image_0000002826633109.png?HW-CC-KV=V1&HW-CC-Date=20261205T121218Z&HW-CC-Expire=31536000000&HW-CC-Sign=AF19B3CAD4CCA942C9C7854AD7D2A6983BBC789577A3CB609D0BCBA8AEEA7241)

#### 控制(Containment)

控制(Containment)提供了一个自上而下的树形界面，该界面允许浏览和探索堆内存中的内容。我们可以用它来分析任意变量的引用情况。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1a/v3/TmYXOueeSuyUkDGxs2CGPA/zh-cn_image_0000002826513169.png?HW-CC-KV=V1&HW-CC-Date=20261205T121218Z&HW-CC-Expire=31536000000&HW-CC-Sign=BB839CD2E759CD71225D2302ABE11BFA6B9983D2D2F6D68F014EDDC09118F619)

#### 统计信息(Statistics)

统计信息(Statistics)用一个饼图展示各个类型对象的内存占用比例。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/98/v3/-lCBa-n-Sie-1idxYCSUng/zh-cn_image_0000002798153168.png?HW-CC-KV=V1&HW-CC-Date=20261205T121218Z&HW-CC-Expire=31536000000&HW-CC-Sign=930B22E8793934AE631B0FE53178E58B2C45A7B3CA897315705EE7724B02DF75)

#### 内存泄漏分析流程

1. 打开一个可能存在内存泄漏问题的页面并启用DevTools。下图展示的页面来自GitHub上的[memory-leak-simulation](https://github.com/Buchatech/JavaScript-Memory-Leak-Simulation)项目，该网页通过设置全局数组并不断向其推入'memory leak'字符串来模拟内存泄漏场景。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ed/v3/FpeIHn2YRyq42ArpvLbJtQ/zh-cn_image_0000002797993240.png?HW-CC-KV=V1&HW-CC-Date=20261205T121218Z&HW-CC-Expire=31536000000&HW-CC-Sign=F50ED182311A710D8DAEA2073076B6CFD5DB7907AEE49E775CB1F6606A044D65)
2. 在性能界面录制可能导致内存泄漏的用户操作，以识别引起内存泄漏的用户操作或组件。下图显示，网页已加载完毕，但内存仍在持续上升，表明可能存在内存泄漏问题。对于包含大量动态组件和频繁DOM操作的网页，内存曲线可能呈起伏状态。持续观察内存起伏的最低值变化，若最低值逐渐上升，怀疑网页存在内存泄漏问题。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/44/v3/FmtHhiFpTiy-xj-_QIaYvw/zh-cn_image_0000002826633111.png?HW-CC-KV=V1&HW-CC-Date=20261205T121218Z&HW-CC-Expire=31536000000&HW-CC-Sign=77698DE440CFD1ACB5EB6C656F04D160DF50569FB1FDFB5C5558EBC9B263E96F)
3. 我们对这个网页进行第一次堆快照，发现Array占用了28M内存，基于该对象的内存占用显著高于正常值(通常在几MB范围内)，可以判断该对象可能存在内存泄漏问题。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a8/v3/R4IhDQ5uRi29ISTsLeaKQA/zh-cn_image_0000002826513171.png?HW-CC-KV=V1&HW-CC-Date=20261205T121218Z&HW-CC-Expire=31536000000&HW-CC-Sign=2E22AA5BB48A10787F35B109A3225299F12E2DD0A65EC9AF530161192934E51E)
4. 对网页进行可能会造成内存泄漏的操作，操作完成后进行第二次堆快照，然后选择两个快照间分配的对象，观察到Array构造器新产生约16MB内存占用。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/68/v3/GYKO87xxSnCn4YJiwy1WFg/zh-cn_image_0000002798153170.png?HW-CC-KV=V1&HW-CC-Date=20261205T121218Z&HW-CC-Expire=31536000000&HW-CC-Sign=FA9AF8D0CA3237BD220BFDB119E9DCF1A53825124F23548B76A7E32CC52E6A8E)
5. 查看**比较(comparison)**，选择快照3并使用快照2作为比较对象，观察到Array构造器新产生了4030个对象，占用了16.1MB空间，但只释放了184B空间，根据此结果，确定内存泄漏发生在Array中。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c5/v3/Rtx0_QQASB6lnB55TZHPoQ/zh-cn_image_0000002797993242.png?HW-CC-KV=V1&HW-CC-Date=20261205T121218Z&HW-CC-Expire=31536000000&HW-CC-Sign=D7F90C8D1708D9F1E68ACD78E477CFC3BE45F28B6ED35F51B89DEDE553D5B3EF)
6. 录制1-2分钟的堆快照来获得包含时间轴的摘要视图，这与性能界面中的视图类似。使用此视图可以分析是哪个动作造成了内存占用的变化。录制快照时选择“时间轴上的分配情况”选项，点击录制。完成想要测试的动作后，停止录制即可生成内存堆时间轴视图。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/35/v3/M5AQJDNjRqCeO6MIISuyRg/zh-cn_image_0000002826633113.png?HW-CC-KV=V1&HW-CC-Date=20261205T121218Z&HW-CC-Expire=31536000000&HW-CC-Sign=A688ED4B68850947BD49D78FF2B7553D934BF86F646FFC4ABB18DD5A34590565)
7. 在结果的时间轴上，使用左键滑动选择想要查看的区域，即可查看选定时间段内的内存分配情况。从下图中框选部分可以看到，在选定时间内，Array构造器产生了两千个新对象。利用该功能，可以明确不同操作对内存的影响。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e4/v3/IyGHNYCjR6qHzqwsTyz2Aw/zh-cn_image_0000002826513173.png?HW-CC-KV=V1&HW-CC-Date=20261205T121218Z&HW-CC-Expire=31536000000&HW-CC-Sign=A74249DFD96D916D7F6E3800EAB1D9614AF2AC9B8E0C1803F63E4E22642E2775)
