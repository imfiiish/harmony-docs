---
title: "快速滑动列表时数据加载延迟"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-performance-46
fileName: faqs-performance-46
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 应用质量 > 技术质量 > 性能"
updated: "2026-10-27 03:20:05"
---
# 快速滑动列表时数据加载延迟

#### 问题现象

在快速滑动列表页时，数据需要等待一段时间才会显示。

#### 背景知识

- DevEco Profiler：集成在DevEco Studio中的性能调优工具，提供场景化的性能调优功能体验，可以检测应用的性能指标、录制Trace信息，通过分析Trace数据能够发现代码中的性能瓶颈，进而优化性能。
- @Reusable装饰器：@Reusable装饰器标记的自定义组件支持视图节点、组件实例和状态上下文的复用，避免重复创建和销毁，提升性能。
- 组件复用：在应用开发时，组件复用是优化UI性能，确保应用流畅的重要手段。合理使用可复用组件，一方面，可以避免频繁创建和销毁对象的过程，减少内存回收的频率；另一方面，复用缓存中的组件可以直接绑定数据进行显示，与创建新视图相比，降低了计算开销，提升了显示效率。

#### 问题定位

1. 使用DevEco Profiler的Frame模板抓取应用列表页快速滑动后加载内容的Trace。在应用包名主泳道的H:APP_LIST_FLING泳道找到抛滑过程结束的时间点。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/24/v3/_OZLxCeTTsuCzuR2MDcU0g/zh-cn_image_0000002658914517.png?HW-CC-KV=V1&HW-CC-Date=20261205T121408Z&HW-CC-Expire=31536000000&HW-CC-Sign=1CB96E790F1714F7F98BCA13B11400A2847707D2BD94A6C089011FC2B675BC36)
2. 查看应用包名主泳道发现在结束抛滑过程后存在耗时Trace点。可以明显看到Stack、Scroll、List组件的测量任务耗时较长。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/55/v3/qDA0krfNRPSh4TpAsF2BZw/zh-cn_image_0000002628395286.png?HW-CC-KV=V1&HW-CC-Date=20261205T121408Z&HW-CC-Expire=31536000000&HW-CC-Sign=E21D4EECC1E5AD94FD02B462B557F46F55311B35EDB0C84D48D3A97BE85DF2BA)
3. 结合ArkUI Inspector中看到的页面组件结构，可以发现列表中的每一项都是由相同类型的元素和布局构成，列表项组件名为XXXView。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f6/v3/6xuJxjk5QJ6qjgPxq9YqMw/zh-cn_image_0000002658794563.png?HW-CC-KV=V1&HW-CC-Date=20261205T121408Z&HW-CC-Expire=31536000000&HW-CC-Sign=49CF1AC6377434F66082A2F04417DFD86A100A36C40BE425CECC75A4DE9A5CD5)
4. 根据组件名搜索关键字H:CustomNode:BuildRecycle XXXView，可以看到组件复用13次，平均每次复用时耗时7.9ms，耗时较长。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/bd/v3/gkc1sB_tTZKjYbekrF_69A/zh-cn_image_0000002628555198.png?HW-CC-KV=V1&HW-CC-Date=20261205T121408Z&HW-CC-Expire=31536000000&HW-CC-Sign=934A1C1C3E7C0E7320AE6A22EC3353C8DA0F0E089BF924BB2FBCEC0FBF713F26)
5. 框选单次复用的Trace，在下方Slices中过滤关键字H:Create，可以看到在此过程中创建了27个子组件。结合ArkUI Inspector查看页面组件结构，组件嵌套层数为17层，且其中包含大量并未在当前页面中展示的节点。因此是页面整体组件嵌套层级复杂且复用组件中节点过多导致绘制耗时。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/29/v3/jzJ1BZqTTtCKWZ8sA04XcA/zh-cn_image_0000002658914519.png?HW-CC-KV=V1&HW-CC-Date=20261205T121408Z&HW-CC-Expire=31536000000&HW-CC-Sign=7A631EAD1F73E3E6B8D93DF2DD0644FDAD6838C947544ECD67D4A2AA84666008)![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/52/v3/ZG9G1AfYTmi9_aowE7-MHw/zh-cn_image_0000002628395288.png?HW-CC-KV=V1&HW-CC-Date=20261205T121408Z&HW-CC-Expire=31536000000&HW-CC-Sign=B19D7F418662EEFCBBA3E2AA03907EBE91579B140519E4D458A427E44E26C833)

#### 分析结论

页面整体组件嵌套层级复杂且复用组件中节点过多导致绘制耗时。

#### 修改建议

- 组件嵌套优化，避免冗余的嵌套或者使用扁平化布局来优化嵌套层次。
- 参考高负载场景分帧渲染中的滑动场景，在业务需要一次性加载大量数据时采用分帧渲染，减少卡顿。
