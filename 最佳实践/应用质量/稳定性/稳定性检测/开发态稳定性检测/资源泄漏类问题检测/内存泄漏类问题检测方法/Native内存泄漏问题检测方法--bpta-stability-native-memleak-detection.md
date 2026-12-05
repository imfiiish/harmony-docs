---
title: "Native内存泄漏问题检测方法"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-app-quality/bpta-stability-native-memleak-detection
fileName: bpta-stability-native-memleak-detection
lang: cn
section: "最佳实践 > 应用质量 > 稳定性 > 稳定性检测 > 开发态稳定性检测 > 资源泄漏类问题检测 > 内存泄漏类问题检测方法"
updated: "2026-11-30 08:04:51"
---
# Native内存泄漏问题检测方法

#### 使用Allocation检测Native内存泄漏

应用在开发过程中，可能会因为API使用错误、变量未及时释放、异常频繁创建/释放内存等情况引发各种内存问题。

DevEco Profiler提供了基础的内存场景分析Allocation，您可以使用Allocation来分析应用或元服务在运行时的内存分配及使用情况，识别和定位内存泄漏、内存抖动以及内存溢出等问题，对应用或元服务的内存使用进行优化。

在设备连接完成后，可按照如下方法查看内存分析结果：

1. 请参考模块级build-profile.json5文件，增加strip字段并赋值为false（false值表示附带调试和符号信息，待发布上线版本建议恢复为true）。采集函数栈解析符号需要附带符号表信息，无符号表信息可能采集不到函数名称，因此请录制模板前按照下图进行配置。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/31/v3/oce7TYHHT62TjbZmbnaodA/zh-cn_image_0000002404125133.png?HW-CC-KV=V1&HW-CC-Date=20261205T121456Z&HW-CC-Expire=31536000000&HW-CC-Sign=96587488F8DCC065828101C7D1A819A3442D7ACE82A24EC71C7150DC83510520)
2. 创建Allocation分析任务并录制相关数据，操作方法可参考性能问题定位：深度录制，或在会话区选择Open File，导入历史数据。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/81/v3/1v64ZlZWSCOY4GoQ0L-Q7w/zh-cn_image_0000002370405580.png?HW-CC-KV=V1&HW-CC-Date=20261205T121456Z&HW-CC-Expire=31536000000&HW-CC-Sign=0A84FB5BDF1A2611A0EE657D77993B7A6996BEE6CB34F0416EC3F62B678A82E8)
  - 在任务分析窗口，可以通过“Ctrl+鼠标滚轮”缩放时间轴，通过“Shift+鼠标滚轮”左右移动时间轴。或使用快捷键W/S放大或缩小时间轴，使用A键/D键可以左右移动时间轴。
  - 将鼠标悬停在泳道任意位置，可以通过M键添加单点时间标签。
  - 鼠标框选要关注的时间段，可以通过“Shift+M”添加时间段时间标签。
  - 在任务分析窗口，可以通过“Ctrl+,”向前选中单点时间标签，通过“Ctrl+.”向后选中单点时间标签。
  - 在任务分析窗口，可以通过“Ctrl+[”向前选中时间段时间标签，通过“Ctrl+]”向后选中时间段时间标签。
  - Allocation分析支持离线符号解析能力，请参见离线符号解析。
  Allocation分析任务支持在录制前单击![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/96/v3/a4cJrajWSLqQKSeKeWS63w/zh-cn_image_0000002404045293.png?HW-CC-KV=V1&HW-CC-Date=20261205T121456Z&HW-CC-Expire=31536000000&HW-CC-Sign=9F13B11A6953029E96B0678ABD2CB23E1185017EA4C7ED8EF3C3FD38837762A6)指定要录制的泳道：
  - Memory泳道：显示当前进程的物理内存使用情况，其度量方式包含：
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/be/v3/MYHyahhgT2uHHEZXfZirOA/zh-cn_image_0000002370565464.png?HW-CC-KV=V1&HW-CC-Date=20261205T121456Z&HW-CC-Expire=31536000000&HW-CC-Sign=40DBC7A9AFB2F745710E769A757ADD78E04BAC93C50747E475A7DC18D1BF2E3D)PSS：进程独占内存和按比例分配共享库占用内存之和。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/04/v3/4K8zFTR7STOUxllJpPiT-A/zh-cn_image_0000002404125137.png?HW-CC-KV=V1&HW-CC-Date=20261205T121456Z&HW-CC-Expire=31536000000&HW-CC-Sign=FDEF328D7ABE2BE3F795058516022CEC2A48A477A07660E4C31C7C79EDB54CFF)RSS：进程独占内存和相关共享库占用内存之和。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/93/v3/iuxw9ERaRfGAXSxO-yEvAQ/zh-cn_image_0000002370405584.png?HW-CC-KV=V1&HW-CC-Date=20261205T121456Z&HW-CC-Expire=31536000000&HW-CC-Sign=ECB44C47C35CF4F28EFBE39C1E859A967452CA4522A647B6B263467A6A5DFB14)USS：进程独占内存。
  默认只显示PSS的统计图，如需要查看USS或RSS，需要在Memory泳道的右上角点选相关数据类型。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/62/v3/DnwcRm7JQRqrSDNrQ1ZE5Q/zh-cn_image_0000002404045297.png?HW-CC-KV=V1&HW-CC-Date=20261205T121456Z&HW-CC-Expire=31536000000&HW-CC-Sign=400AD11DFA3EB6C0C2C1E6C4BDB77DBDF46BA7EE545F1253CFF19C8C216E83F2)展开Memory泳道，子泳道展示的是按照内存类型将进程PSS值拆分开的各个维度的内存信息，类型包含ArkTS Heap/Native Heap/GL/Graph/Guard/AnonPage Other/FilePage Other/Dev/Stack/.hap/.so/.ttf。默认展示其中的五个子泳道，如要显示其他子泳道，可以点击主泳道的options标签并勾选其他泳道来查看。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/db/v3/P6h3GTWHTrOJhtu3d-DUHw/zh-cn_image_0000002370565468.png?HW-CC-KV=V1&HW-CC-Date=20261205T121456Z&HW-CC-Expire=31536000000&HW-CC-Sign=70DDC2E53FB9FA87C58BE74B03657411E4C9C24546FE95D74B07496A06B2B6AE)
  - ArkTS Heap：ArkTS堆的内存占用。
  - Native Heap：Native层（主要是应用依赖的so库的C/C++代码）使用new/malloc分配的堆内存。
  - GL：应用纹理内存，RS：纹理+图形渲染内存。
  - Graph：该进程按去重规则统计的dma内存占用，包括直接通过接口申请的dma buffer和通过allocator_host申请的dma buffer。
  - Guard：保护段所占内存。
  - AnonPage Other：其他所有匿名页所占内存（非heap、anon:native_heap、anon:ArkTS heap开头的匿名页）。
  - FilePage Other：其它映射到文件页但不能被归类到.so/.db/.ttf类型的内存占用，比如ashmem内存。
  - Dev：进程加载的以/dev开头的文件所占内存。
  - Stack：栈内存。
  - .hap：进程加载的.hap文件所占内存。
  - .so：进程加载的.so动态库所占内存。
  - .ttf：进程加载的.ttf字体文件所占内存。
  - ArkTS Allocation泳道：显示方舟虚拟机上的内存分配信息。该泳道默认不展示，如需录制该泳道数据，在录制前单击左上角菜单栏![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4c/v3/Rd7h024mTN6HBA-tOr2TPg/zh-cn_image_0000002404125141.png?HW-CC-KV=V1&HW-CC-Date=20261205T121456Z&HW-CC-Expire=31536000000&HW-CC-Sign=F240349157A05F3765F57677BFDC9B046E26A2EF5A3A532476B9329CCDBF7A46)图标，勾选ArkTS Allocation泳道。由于隐私安全政策，已上架应用市场的应用不支持录制此泳道。
  由于较大的性能开销可能导致卡顿/卡死问题，当前版本仅支持分开录制ArkTS Allocation和Native Allocation两条泳道。
  - Native Allocation泳道：显示具体的Native内存分配情况，包括静态统计数据、分配栈、每层函数栈消耗的Native内存等信息。由于隐私安全政策，已上架应用市场的应用不支持录制此泳道。
  单击工具控制栏中的![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/0/v3/tb9x_vP7QrmhjPEDCE7vtg/zh-cn_image_0000002370405588.png?HW-CC-KV=V1&HW-CC-Date=20261205T121456Z&HW-CC-Expire=31536000000&HW-CC-Sign=E51DF9B1859AEDD55189E3A83FBB9BE50B986F699ED159B8C8424E1745DD3D1A)按钮，可以设置是否为统计模式、统计间隔、最小跟踪内存、回栈模式、JS回栈、JS回栈深度和Native回栈深度。默认采用统计模式，统计间隔只在统计模式下才需要设置，可设置范围为1s~3600s，默认为10s，默认最小跟踪内存为1024Bytes。FP回栈模式下需要设置JS回栈深度和Native回栈深度，DWARF回栈模式下仅需要设置回栈深度。默认Native回栈深度为10层，JS回栈深度可配置范围为0-128，默认10层。设置完成后，在录制期间小于此大小的内存分配将被忽略，最大回栈深度将达到设置的值。
  - 设置的最小跟踪内存数值越小、回栈深度越大，对应用造成的影响就越大，可能会导致DevEco Profiler卡顿。请根据应用实际的调测情况进行合理设置。
  - 统计模式用于不关注单次分配、关注应用较长时间的内存变化情况的场景，将指定的采样间隔内的数据做合并统计，以达到降低处理数据量，提高录制效率和时长的目的。设置的Sampling Interval为近似值，即尽可能地在接近这个时间内做统计汇总，存在一定的偏差，偏差不超过1s，这个偏差不会对内存分配的正确性产生影响。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b2/v3/RjTr0WM9RyCAoN76C0LAcg/zh-cn_image_0000002404045301.png?HW-CC-KV=V1&HW-CC-Date=20261205T121456Z&HW-CC-Expire=31536000000&HW-CC-Sign=CBC9AF4DD7A8672C25E0D9FCEB8A65C8CEE50B33718CB61C775A45E2D4516A1B)
  - 在任务录制过程中，单击分析窗口左上角的![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/fc/v3/Sah_yjYBQw6oFYHM123Gfw/zh-cn_image_0000002370565472.png?HW-CC-KV=V1&HW-CC-Date=20261205T121456Z&HW-CC-Expire=31536000000&HW-CC-Sign=0502D97F231E542CB3E84622EA6D370EBBB171CD6A92CB0C4C840ABBCFA9FB74)可启动内存回收机制。
  - 当方舟虚拟机的调优对象的某个程序/进程占用的部分内存空间在后续的操作中不再被该对象访问时，内存回收机制会自动将这部分空间归还给系统，降低程序错误概率，减少不必要的内存损耗。
3. 在目标泳道上长按鼠标左键并拖拽，框选要展示分析的时间段。
  Details区域中显示此时间段内指定类型的内存分析统计信息：
  Memory泳道：
  - 主泳道的详情区域显示当前框选时间段内各采样点的应用内存PSS总和以及各种内存页面状态的内存占用总和。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5c/v3/nGXGW9vuRLWgmeLnt0ek4A/zh-cn_image_0000002404125145.png?HW-CC-KV=V1&HW-CC-Date=20261205T121456Z&HW-CC-Expire=31536000000&HW-CC-Sign=1F3527194DE3810095F8E441FEA7B1BAB62E7B260A4B278936D27E94C76080EA)
  - 子泳道的详情区域显示该泳道所代表的内存类型的框选时间段内各采样点的PSS总和以及各种内存页面状态的实际占用情况。
  Graph字段统计方式为：计算/proc/process_dmabuf_info节点下该进程使用的内存大小。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2f/v3/7RDR3bqwSreU7IJbH4vYxA/zh-cn_image_0000002370405592.png?HW-CC-KV=V1&HW-CC-Date=20261205T121456Z&HW-CC-Expire=31536000000&HW-CC-Sign=A9348B2BBC44F0C8ABC98A17F480D0602B645254F576C6A981F4CEFE8DE315AB)
  ArkTS Allocation泳道：显示被选择进程所使用的所有ArkTS内存总和，框选后展示此时段内录制到的所有方舟实例的对象分配信息。框选子泳道后显示当前框选时段内运行对象的内存使用情况，包括层级、对象自身内存大小、对象关联内存大小等。
  - “Details”区域中带![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/44/v3/Iq5dOTxaQA27wWC8uuSzyg/zh-cn_image_0000002404045305.png?HW-CC-KV=V1&HW-CC-Date=20261205T121456Z&HW-CC-Expire=31536000000&HW-CC-Sign=56840C0692A0E18D1E10E12D7AC348590ED766599E37BFDD89D1B4AC7064D06C)标识的对象，表示其可以通过窗口访问。每个时段内已释放的内存大小在柱子上置灰，未释放的内存保持绿色。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/eb/v3/SprVTJQJSiel5Nioyvfw0A/zh-cn_image_0000002370565476.png?HW-CC-KV=V1&HW-CC-Date=20261205T121456Z&HW-CC-Expire=31536000000&HW-CC-Sign=D0DAF5817FAA76FFBDBFD2C009275AAC204A5139394769D39143A024B2F794C9)Native Allocation泳道：框选子泳道后显示具体的内存分配，包括静态统计数据、分配栈等。
  - Statistics页签中显示该段时间内的静态分配情况，包括分配方式（Malloc或Mmap）、总分配内存大小、总分配次数、尚未释放的内存大小、尚未释放次数、已释放的内存大小、已释放次数。
    点击任意对象上的跳转按钮，可跳转至此类对象的详细占用/分配信息。当前统计模式下不支持跳转。
  - Call Trees页签显示线程的内存分配栈情况，包括函数地址或符号、分配大小、占比以及函数栈帧的类别等。单击任一行栈帧，“More”区域将显示经过该栈帧的分配内存最大的调用栈。
  - Allocations List显示内存分配的详细信息，包括内存块起始地址、时间戳、当前活动状态、大小、调用的库、调用库的具体函数、事件类型（与Statistics页签的分配方式对应）等。
  统计模式（Statistics Mode）下不存在Allocations List信息。
  选择任一对象，右侧会展示与该对象相关的所有库和调用者
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c3/v3/ipPEYfPKRIqXM2YvkwBJFQ/zh-cn_image_0000002404125149.png?HW-CC-KV=V1&HW-CC-Date=20261205T121456Z&HW-CC-Expire=31536000000&HW-CC-Sign=B1730B58A38636006349C706F5E1B62FB5F836DA163E10C97267298E1D5463E1)
4. （可选）根据分析结果，双击可能存在问题的调用栈，跳转至相关代码。开发者可根据实际需要进行优化。
  当前版本仅支持Debug版本应用跳转到用户侧Native代码。

#### 分析数据筛选

Allocation分析过程中提供多种数据筛选方式，方便开发者缩小分析范围，更精确地定位问题所在。

#### 通过内存状态筛选

在Allocation分析过程中，对“Native Allocation”泳道的内存状态信息进行过滤，便于开发者定位内存问题。

在“Native Allocation”泳道的“Details”区域左下方的下拉框中，可以选择过滤内存状态：

- All Allocations：详情区域展示当前框选时间段内的所有内存分配信息。
- Created & Existing：详情区域展示当前框选时间段内分配未释放的内存。
- Created & Released：详情区域展示当前框选时间段内分配已释放的内存。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/bf/v3/4nnkZIf8RVKgfgIRMGzIcw/zh-cn_image_0000002370405596.png?HW-CC-KV=V1&HW-CC-Date=20261205T121456Z&HW-CC-Expire=31536000000&HW-CC-Sign=7B4ADDFBD14B50CBA215A3404A1DB4B0AE30A7CC5FBF391887FB13501A6B67B2)

#### 通过统计方式筛选

在“Native Allocation”泳道的“Statistics”页签中，可以打开“Native Size”选择统计方式以过滤统计数据：

- Native Size：详情区域按照对象的Native内存进行展示。
- Native Library：详情区域按照对象的so库进行展示。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5c/v3/Ko4qXBZZQQmCSYme_JO4Zg/zh-cn_image_0000002404045309.png?HW-CC-KV=V1&HW-CC-Date=20261205T121456Z&HW-CC-Expire=31536000000&HW-CC-Sign=29283F5B3EBBAAE6920791D230B458E03D91D7B817FF7296D0CA951D33BB4CE9)

#### 通过so库名筛选

在“Native Allocation”泳道的“Allocations List”页签中，可以单击“Click to choose”选择要筛选的so库以过滤出与目标so库相关的数据：

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7b/v3/Ns79PG3OR8CU0oBVO_k9Og/zh-cn_image_0000002370565480.png?HW-CC-KV=V1&HW-CC-Date=20261205T121456Z&HW-CC-Expire=31536000000&HW-CC-Sign=0838176763BE760E42AB4D78133E8B80E717A0BA201BA396C3F0CF5079942567)

#### 通过搜索筛选

在**Native Allocation**泳道的页签中， 根据界面提示信息输入需要搜索的项目，可定位到相关内容位置，使用搜索框的<、>按键可依次显示搜索结果的详细内容。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1f/v3/ugBwsyTlRaave4af1N8maQ/zh-cn_image_0000002404125153.png?HW-CC-KV=V1&HW-CC-Date=20261205T121456Z&HW-CC-Expire=31536000000&HW-CC-Sign=B3663B368D2C67260A3FBE3B94F94B113ED4BB89247537BEE49B06FC8634C478)

#### 筛选内存分配堆栈

在Native Allocation泳道的Call Trees页签中，可以通过底部的“Call Trees”和“Constraints”选择框来过筛选和过滤内存分配栈。

Call Trees选择框包含两种过滤条件：

- Separate by Allocated Size：在内存分配栈完全相同的情况下，会按照每次分配栈申请的内存大小将栈分开；
- Hide System Libraries：隐藏内存分配栈中的系统堆栈。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/18/v3/J2ONeM8FQ7asPq5Qupu3zg/zh-cn_image_0000002370405600.png?HW-CC-KV=V1&HW-CC-Date=20261205T121456Z&HW-CC-Expire=31536000000&HW-CC-Sign=5EAEBB33BD32D93BA4D47FC48DC550AE03C1260B33E7157149E7753417D5E038)

Constraints选择框也包含了两种过滤条件：

- Count：根据指定的内存申请次数过滤内存分配栈信息；
- Bytes：根据指定的内存申请大小过滤内存分配栈信息。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2f/v3/EPungirhSpiy81MNIHYYjw/zh-cn_image_0000002404045313.png?HW-CC-KV=V1&HW-CC-Date=20261205T121456Z&HW-CC-Expire=31536000000&HW-CC-Sign=00AC67C5C7DAC4FAADE1337B392E88BDCC0D65524867EE2C1E03DE0F30274B1B)

在Call Trees页签的More区域，单击“Heaviest Stack”旁的隐藏按钮可以单独控制是否显示More区域最大内存分配栈中的系统堆栈。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/da/v3/A5W4DahhR_-q5U-EFXqJiA/zh-cn_image_0000002370565484.png?HW-CC-KV=V1&HW-CC-Date=20261205T121456Z&HW-CC-Expire=31536000000&HW-CC-Sign=7A7FF6E31A0E18D29AF8620C7BC6C4B21CA819D011131F7CAF563593C48ADE84)

在Call Trees页签，可以通过底部的“Flame Chart”切换到火焰图视图。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4a/v3/gATV75PASaa0cKSJEFXkhw/zh-cn_image_0000002404125157.png?HW-CC-KV=V1&HW-CC-Date=20261205T121456Z&HW-CC-Expire=31536000000&HW-CC-Sign=B76F673B3A5325652FC3156347C0F3B15C2CACF7A041BE15C8655D4122F2A2DD)

#### 分析启动内存

应用/元服务在启动过程中对内存资源的占用情况，是开发者较为关心的问题。DevEco Profiler的Allocation分析任务，提供了启动内存分析能力，协助开发者优化启动过程的内存占用。

针对调测应用的当前运行情况，DevEco Profiler对其做如下处理：

- 如选择的是已安装但未启动的应用，在启动该分析任务时，会自动拉起应用，进行数据录制，结束录制后可正常进入解析阶段。
- 如选择的是正在运行的应用，在启动该分析任务时，会先将应用关停，再自动拉起应用，进行数据录制，结束录制后可正常进入解析阶段。

具体操作方法为：在任务列表中单击Allocation任务后的![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/35/v3/0UTSGfgDQKSmDxhWCh20vQ/zh-cn_image_0000002370405604.png?HW-CC-KV=V1&HW-CC-Date=20261205T121456Z&HW-CC-Expire=31536000000&HW-CC-Sign=B8205F68431EDF6BD501E074A9FDA8141C5129CD5656A4C34FEAAEB99428AB4B)按钮

在分析结束后，呈现出的数据类型以及相应的处理方法，与非启动过程的分析相同。
