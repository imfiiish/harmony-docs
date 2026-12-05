---
title: "内存分析介绍"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-insight-session-allocations-memory
fileName: ide-insight-session-allocations-memory
lang: cn
section: "工具 > 开发工具 > DevEco Studio（Windows/macOS版） > 优化应用性能 > 基础内存：Allocation分析"
updated: "2026-11-28 01:32:54"
---
# 内存分析介绍

#### 操作步骤

#### DevEco Studio 6.1.0 Beta1及以上版本

在设备连接完成后，可按照如下方法查看内存分析结果：

1. 构建应用前请参考[模块级build-profile.json5文件](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-hvigor-build-profile)，增加strip字段并赋值为false，不移除当前模块.so文件中的符号表、调试信息。采集函数栈解析符号需要附带符号表信息，无符号表信息可能采集不到函数名称。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c8/v3/9EBonpflS0aBfvNMaydCNQ/zh-cn_image_0000002793022976.png?HW-CC-KV=V1&HW-CC-Date=20261205T121129Z&HW-CC-Expire=31536000000&HW-CC-Sign=66E361CEE2A073A9798F366133C55F1DF0F992E9A7B33EEF9C332DD24835E2EE)
2. 创建Allocation分析任务并录制相关数据，操作方法可参考[性能问题定位：深度录制](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/deep-recording)，在录制前单击![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4d/v3/R626p3MuTBSZOA583iCznQ/zh-cn_image_0000002821742903.png?HW-CC-KV=V1&HW-CC-Date=20261205T121129Z&HW-CC-Expire=31536000000&HW-CC-Sign=A07C0F8D3987D31DF0D5B5203A5E24003DECF138F861C637BD609A003963D612)指定要录制的泳道，或在会话区选择**Open File**，导入历史数据。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e8/v3/ell76AVVQYOzKKyUIDpCsA/zh-cn_image_0000002821742925.png?HW-CC-KV=V1&HW-CC-Date=20261205T121129Z&HW-CC-Expire=31536000000&HW-CC-Sign=CF37544A095B53CAA6FE0768C10CCA4867ED943D97F5A997FDADDCFC69356919)
  - 在任务录制过程中，单击分析窗口左上角的![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/22/v3/ecezY8RWSc6eCmJGMFRPyg/zh-cn_image_0000002793022942.png?HW-CC-KV=V1&HW-CC-Date=20261205T121129Z&HW-CC-Expire=31536000000&HW-CC-Sign=28EDFB610012FAFFC7744BA32BE93FB59985056EC753874D05A1A20EB06E0EBF)可启动内存回收机制。
  - 当方舟虚拟机的调优对象的某个程序/进程占用的部分内存空间在后续的操作中不再被该对象访问时，内存回收机制会自动将这部分空间归还给系统，降低程序错误概率，减少不必要的内存损耗。
  - Memory泳道：显示当前进程的物理内存使用情况，计算方式为PSS+GL+Graph。PSS表示进程独占内存和按比例分配共享库占用内存之和。
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ec/v3/k8vMMv-NQaSOdBFkdfb-Uw/zh-cn_image_0000002821822917.png?HW-CC-KV=V1&HW-CC-Date=20261205T121129Z&HW-CC-Expire=31536000000&HW-CC-Sign=0CBAC5774E7EB1AE5436FED985B584FF43147C3D8C5E9CF8AF4697AD2DDF879D)
    展开Memory泳道，子泳道展示的是按照内存类型将进程PSS值拆分开的各个维度的内存信息，包含ArkTS Heap、Native Heap、GL、Graph、Guard、AnonPage Other、FilePage Other、Dev、Stack、ArkWeb PA、JS Heap、.hap、.so、.ttf。默认展示其中的五个子泳道，可以点击主泳道的options标签并勾选其他子泳道查看其他子泳道。
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/0e/v3/lZDixwlyS_qJDuknCbu_TA/zh-cn_image_0000002821822947.png?HW-CC-KV=V1&HW-CC-Date=20261205T121129Z&HW-CC-Expire=31536000000&HW-CC-Sign=09194F0E9AAE4738391FE21A4F61D2970DEF21ED040C0650AC5F7F76E2A3D32E)
    | 子泳道 | 说明 |
    | --- | --- |
    | ArkTS Heap | ArkTS堆的内存占用。 |
    | Native Heap | Native层（主要是应用依赖的so库的C/C++代码）使用new/malloc分配的堆内存。 |
    | GL | 包括应用和RS，应用为纹理内存，RS为纹理和图形渲染内存。 |
    | Graph | 该进程按去重规则统计的dma内存占用，包括直接通过接口申请的dma buffer和通过allocator_host申请的dma buffer。 |
    | Guard | 保护段所占内存。 |
    | AnonPage Other | 其他所有匿名页所占内存（非heap、anon:native_heap、anon:ArkTS heap开头的匿名页）。 |
    | FilePage Other | 其它映射到文件页但不能被归类到.so/.db/.ttf类型的内存占用。 |
    | Dev | 进程加载的以/dev开头的文件所占内存。 |
    | Stack | 栈内存。 |
    | ArkWeb PA | 26.0.0版本新增。 Malloc内存分配。 |
    | JS Heap | 26.0.0版本新增。 ArkWeb Render进程JS堆内存占用。 |
    | .hap | 进程加载的.hap文件所占内存。 |
    | .so | 进程加载的.so动态库所占内存。 |
    | .ttf | 进程加载的.ttf字体文件所占内存。 |
  - ArkTS Allocation泳道：用于显示方舟虚拟机上的内存分配信息。该泳道默认不展示，如需录制该泳道数据，在录制前单击左上角菜单栏![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6f/v3/uZaoX7R8Tc-pBGwbO068oA/zh-cn_image_0000002821742907.png?HW-CC-KV=V1&HW-CC-Date=20261205T121129Z&HW-CC-Expire=31536000000&HW-CC-Sign=996618094498ACA065CC054D5CB9C81DADBCDB93AD22AFD249073308F7BAB6DA)图标，勾选ArkTS Allocation泳道。由于隐私安全政策，已上架应用市场的应用不支持录制此泳道。
    - 该泳道即将下线，推荐使用Snapshot模板分析ArkTS内存泄漏。
    - 由于较大的性能开销可能导致卡顿/卡死问题，ArkTS Allocation暂不支持和如下泳道同时录制：
      - ArkTS Snapshot泳道
      - All Heap & Anonymous VM泳道
      - All Heap泳道
      - All Anonymous VM泳道
      - System Resources泳道
      - Graphic Memory泳道
      - Native Leaks泳道
  - ArkTS Snapshot泳道：DevEco Studio 6.1.0 Release版本新增，用于抓取ArkTS堆内存快照，结束录制时会自动录制一次快照，默认不支持录制该泳道。由于隐私安全政策，已上架应用市场的应用不支持录制此泳道。
    从26.0.0版本开始，ArkTS Snapshot泳道支持解析内存对象，具体操作请参考[解析内存对象](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-snapshot-basic-operations#section12167134834913)。
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ff/v3/Hf_ntOEuSraDhJm6xuw5bA/zh-cn_image_0000002793022932.png?HW-CC-KV=V1&HW-CC-Date=20261205T121129Z&HW-CC-Expire=31536000000&HW-CC-Sign=E2B1C3469395FC7B2232538B6A8B862DF92ED6B4BFB22041B9361F81575DA467)
  - All Heap & Anonymous VM泳道：用于显示具体的Native内存分配情况，包括静态统计数据、分配栈、每层函数栈消耗的Native内存等信息。由于隐私安全政策，已上架应用市场的应用不支持录制此泳道。
    单击工具控制栏中的![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/67/v3/prmn7Yd4T162pkaV1vpmZA/zh-cn_image_0000002821822883.png?HW-CC-KV=V1&HW-CC-Date=20261205T121129Z&HW-CC-Expire=31536000000&HW-CC-Sign=B790F7B9A4BE32BDF4FD1A56730579D9B98975DF6BD99E4096608160B98A5999)按钮，可以设置是否为统计模式、回栈模式、JS回栈、JS回栈深度、Native回栈深度、开启异步栈缝合等，设置项的具体说明请参考下表。
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c0/v3/4KnvvxTiRnmrL6GQ4o9mag/zh-cn_image_0000002824577291.png?HW-CC-KV=V1&HW-CC-Date=20261205T121129Z&HW-CC-Expire=31536000000&HW-CC-Sign=E947877CCE6570ECBE089A0A6C315F1CE58184670ABF574CD7CCC94CAF982BCE)
    | 设置项名称 | 说明 |
    | --- | --- |
    | Statistics Mode | 该项配置代表是否开启统计模式采集数据，默认开启。开启后，数据会每隔Sampling Interval中设置的时间从设备端汇总并返回。关闭后，处于非统计模式，每次内存分配后数据会实时从设备端返回。 |
    | Sampling Interval | 统计时间间隔。仅在统计模式下需要设置，可设置范围为1s~3600s，默认为10s。 |
    | Collect Only Unreleased Memory Events | 26.0.0版本新增。 在录制阶段，控制是否保留已释放内存的调用栈数据，默认开启。 开启时，尽量丢弃已释放的调用栈数据，保留未释放的调用栈数据，关注内存泄漏问题定位，减少对被调优应用的性能影响。 关闭时，保留全部申请和释放内存调用栈数据，需要分析内存分配和释放的完整生命周期，如排查内存抖动等问题。 |
    | All Heap & Anonymous VM Filter Size | 最小跟踪内存，该参数表示最小抓取的内存大小。 可配置范围为0-65535Bytes，默认为1024Bytes。 |
    | Sampling Size | DevEco Studio 6.1.1 Release版本新增。 内存数据采样大小，可配置范围为1-1048576Bytes，默认为4096Bytes。 配置后，仅对Native Heap和All Anonymous VM泳道中的mmap类型数据生效。 |
    | Backtrace Mode | 内存分配栈回栈模式。当前提供FP和DWARF两种回栈模式。FP回栈是通过帧指针（FP寄存器）链接栈帧，直接遍历调用链。DWARF回栈是基于编译器生成的DWARF调试信息进行栈回溯。默认FP回栈。 若选择FP回栈模式，支持配置JS Backtrace Depth（JS回栈深度）和Native Backtrace Depth（Native回栈深度）设置项；若选择DWARF回栈模式，支持配置Backtrace Depth（回栈深度）。 FP回栈性能更好，但在某些特定场景下（例如so的编译参数控制），FP回栈可能失效，此时可选择DWARF回栈尝试。 |
    | Record JS Stack | 是否开启JS回栈。开启后，系统回栈时会自动从Native向JS层回栈，完成Native到JS的栈缝合，适合ArkTS/JS代码调用Native的场景。 在DevEco Studio 6.1.0 Beta2之前版本，默认关闭。 从DevEco Studio 6.1.0 Beta2版本开始，默认开启。 |
    | JS Backtrace Depth | JS回栈深度。可配置范围为1-128，默认10层。 |
    | Native Backtrace Depth | Native回栈深度。可配置范围为5-100，默认10层。 |
    | Backtrace Depth | 回栈深度。仅当Backtrace Mode选择为DWARF模式的情况下存在，其层数代表着JS与Native的共同回栈深度。可配置范围为5-100，默认20层。 |
    | Sync Backtrace Depth | DevEco Studio 6.1.1 Beta1版本新增。 同步回栈深度。仅当Record Async Stack开启的情况下存在，其层数代表着JS与Native的共同同步回栈深度。可配置范围为5-100，默认20层。 |
    | Record Async Stack | DevEco Studio 6.1.1 Beta1版本新增。 用于开启[异步栈缝合](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-profiler-glossary#section58492173810)，默认关闭。仅当Backtrace Mode选择为FP模式时，支持开启。 26.0.0以下版本，开启后，异步回栈时支持多回一层异步栈帧，最大异步回栈层数为16层。 26.0.0及以上版本，支持通过Async Nesting Depth和Async Backtrace Depth设置异步栈嵌套层数和回栈层数。 |
    | Async Nesting Depth | 26.0.0版本新增。 异步栈嵌套层数，可配置范围为[1,16]，推荐范围为[3,10]，默认为3。 仅当Record Async Stack开启时，支持设置。 |
    | Async Backtrace Depth | 26.0.0版本新增。 异步回栈层数，指每个异步栈中显示的最大层数，可配置范围为[1,256]，推荐范围为[16,32]，默认16层。 仅当Record Async Stack开启时，支持设置。 |
    | Record Data Range Options | DevEco Studio 6.1.0 Release版本新增。 从26.0.1版本开始，新增ArkTS Heap设置项，勾选该设置项后才可录制ArkTS Heap泳道数据。 用于设置采样数据范围，包含Malloc、Local Handle和Global Handle，默认勾选Malloc。 Malloc记录malloc系列函数的内存分配。Local Handle用于管理JS对象生命周期的引用句柄（napi_value），仅支持Phone和PC设备。Global Handle允许用户管理ArkTS/JS值的生命周期的引用句柄（napi_ref）。 |
    - 若勾选Local Handle，在应用生命周期内首次录制时会重启应用。若应用在生命周期内被强制终止后重启，再次录制时仍会重启应用。
    - 最小跟踪内存设置的数值越小，回栈深度越大，这可能会导致DevEco Profiler卡顿，请根据应用实际的调测情况进行合理设置。
    - 最小跟踪内存设置的数值大小不影响Local Handle和Global Handle。
    - 统计模式适用于不关注单次分配，但关注应用较长时间的内存变化，将指定的采样间隔内的数据做合并统计，以达到降低处理数据量，提高录制效率和时长。Sampling Interval设置为近似值，将尽可能在接近这个时间内做统计汇总，会有不超过1s偏差，不影响内存分配的正确性。
    - 使用统计模式时，录制的结束时间需要是Sampling Interval即采样周期的整数倍，例如当采样周期是10s时，停止录制时间建议在11s+/21s+，以此类推，留出余量给系统做数据处理与传输。
  - All Heap泳道：用于显示Heap类型数据之和。展开主泳道，包括Native Heap、ArkTS Heap、JS Heap、JS Heap(ArkWeb-PA)四条子泳道。由于隐私安全政策，已上架应用市场的应用不支持录制此泳道。
    - Native Heap子泳道：用于显示Malloc、ArkLocalHandle和ArkGlobalHandle内存分配。
    - ArkTS Heap子泳道：用于显示ArkTS对象内存分配。
    - JS Heap子泳道：用于显示JS对象内存分配。
    - JS Heap(ArkWeb-PA)子泳道：26.0.0版本新增，用于显示ArkWeb中Malloc内存分配。
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/74/v3/hNV8_STsSgaQNnxrZRllnQ/zh-cn_image_0000002792862964.png?HW-CC-KV=V1&HW-CC-Date=20261205T121129Z&HW-CC-Expire=31536000000&HW-CC-Sign=CBFFCC9C0B4505698AD55502DB21A57CCD2B5D87968A112B2DFC8B72FAFEADB4)
  - All Anonymous VM泳道：用于显示匿名内存使用分布。展开主泳道，包括VM:ION、VM:ASHMem、VM:.so、VM:others四条子泳道。由于隐私安全政策，已上架应用市场的应用不支持录制此泳道。
    - VM:ION子泳道：用于显示DMA内存分配数据。
    - VM:ASHMem子泳道：用于显示匿名共享内存。
    - VM:.so子泳道：用于显示.so文件内存消耗。
    - VM:others子泳道：用于显示除ION、ASHMem、.so外的mmap类型数据。
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/13/v3/d2XLNl3jRc-D5VjXaZa5og/zh-cn_image_0000002821822875.png?HW-CC-KV=V1&HW-CC-Date=20261205T121129Z&HW-CC-Expire=31536000000&HW-CC-Sign=27EB93E873D7BE053BFB872F86A56B44DF6709B2D4FD5B8B59C1C7F943E3DA40)
  - System Resources泳道：DevEco Studio 6.1.0 Beta2版本新增，用于显示进程的系统资源使用情况。展开主泳道，包括File Descriptors、Threads两条子泳道。由于隐私安全政策，已上架应用市场的应用不支持录制此泳道。
    - File Descriptors子泳道：用于显示进程的文件句柄使用情况。
    - Threads子泳道：用于显示进程的线程使用情况。
    泳道录制时可选的设置项具体请参考[All Heap & Anonymous VM泳...](#li1060214731415)。
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ea/v3/_Js1sF1pQeGsJtjA9RFmIw/zh-cn_image_0000002821822877.png?HW-CC-KV=V1&HW-CC-Date=20261205T121129Z&HW-CC-Expire=31536000000&HW-CC-Sign=700476A367EB7BBA3A05AD94ECFFE5AC73330F8E07FC10667634D3D992AF5D8B)
  - Graphic Memory泳道：用于显示图形渲染相关的内存分配情况。该泳道默认不展示，如需录制该泳道数据，在录制前单击左上角菜单栏![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/28/v3/116kABOITn2vo3GU5CYI7A/zh-cn_image_0000002793022936.png?HW-CC-KV=V1&HW-CC-Date=20261205T121129Z&HW-CC-Expire=31536000000&HW-CC-Sign=A5481BEB90B46721138CD83CC2E0D48E344AAA586551440B16EB8A02386CC240)图标，勾选Graphic Memory泳道。展开主泳道，包括Vulkan、OpenGL ES、OpenCL三条子泳道。由于隐私安全政策，已上架应用市场的应用不支持录制此泳道。
    - Vulkan子泳道：用于显示GPU_VK类型的内存分配数据。
    - OpenGL ES子泳道：用于显示GPU_GLES类型的内存分配数据。
    - OpenCL子泳道：用于显示GPU_CL类型的内存分配数据。
    泳道录制时可选的设置项具体请参考[All Heap & Anonymous VM泳...](#li1060214731415)。
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/fe/v3/H-P8OMpdSAyQg_2yohgluQ/zh-cn_image_0000002792863020.png?HW-CC-KV=V1&HW-CC-Date=20261205T121129Z&HW-CC-Expire=31536000000&HW-CC-Sign=D2F2B1A46F8F4A210FB73474F57C28E9474C9453261DD66828ED4FB40255EB0C)
  - Native Leaks泳道：26.0.0版本新增，用于标记内存泄漏点，不包括纯系统栈泄漏点和无调用栈泄漏点。默认不展示该泳道，如需录制，在录制前单击左上角菜单栏![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7f/v3/McBANzm7Tr-OBiLzaT01VA/zh-cn_image_0000002821742893.png?HW-CC-KV=V1&HW-CC-Date=20261205T121129Z&HW-CC-Expire=31536000000&HW-CC-Sign=FF16C382C46217E96D7F9C47F25C96D05984AB80625B8F41DDA3361419675828)图标，勾选Native Leaks泳道。由于隐私安全政策，已上架应用市场的应用不支持录制此泳道。
    - 泳道录制时可选的设置项具体请参考All Heap & Anonymous VM泳...。
    - 设备系统要求：API 26.0.0及以上版本。
    - 26.0.0版本，Native Leaks泳道录制时，不支持开启设置中的Statistics Mode（统计模式）和Local Handle。在录制该泳道前，需要单击工具控制栏中的![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/fa/v3/cfo10KAaQxmCo8PS-j6yfw/zh-cn_image_0000002793022958.png?HW-CC-KV=V1&HW-CC-Date=20261205T121129Z&HW-CC-Expire=31536000000&HW-CC-Sign=DB5A94D6718DD09D0B66AD2C01FD244BC910CA63A95A57137196B03ACB3E4C9A)按钮关闭Statistics Mode和Local Handle，否则影响正常录制。从26.0.1版本开始，Native Leaks泳道录制时，支持开启设置中的Statistics Mode（统计模式）。
    - 26.0.1版本开始，支持将Native Leaks泳道会话数据的导入导出。
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c9/v3/q30HM2gFR82GX_p2aa7OHw/zh-cn_image_0000002821822889.png?HW-CC-KV=V1&HW-CC-Date=20261205T121129Z&HW-CC-Expire=31536000000&HW-CC-Sign=AA2E4740E14559227FB13978D5ADDA82B88CFA3B5A599B582E0C6A657F24020B)
3. 在目标泳道上长按鼠标左键并拖拽，框选要展示分析的时间段，查看此时间段内指定类型的内存分析统计信息。
  - Memory泳道：
    - Statistics区域：26.0.0版本新增，用于显示当前框选时间段内的虚拟内存区域数量的最小值（VMA Count Min）、虚拟内存区域数量的最大值（VMA Count Max）、虚拟内存区域数量的平均值（VMA Count Avg）、PSS内存最小值（PSS Min）、PSS内存最大值（PSS Max）、PSS内存平均值（PSS Avg），以及共享脏内存平均值（Shared Dirty Avg）、共享干净内存平均值（Shared Clean Avg）、私有脏内存平均值（Private Dirty Avg）、私有干净内存平均值（Private Clean Avg）、Swap内存平均值（Swap Avg）等。
    - Details区域：显示当前框选时间段内各采样点的应用内存PSS总和，以及各种内存页面状态的内存占用总和。包括时间戳、PSS内存大小、共享脏内存大小、共享干净内存大小、私有脏内存大小、私有干净内存大小、Swap内存大小、Swap PSS内存大小、VMA数量等。
      ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/82/v3/jHiM7RS_RT-Ciik_i-IjIQ/zh-cn_image_0000002793022934.png?HW-CC-KV=V1&HW-CC-Date=20261205T121129Z&HW-CC-Expire=31536000000&HW-CC-Sign=CDBA83D1B1320DF4C1EB0694EED8CF0490FDD6606CF7E56D4B626A021AF8A027)
  - Memory子泳道：Details区域中显示该泳道所代表的内存类型的框选时间段内各采样点的PSS总和以及各种内存页面状态的实际占用情况。
    从26.0.1版本开始，FilePage Other、.so、.ttf、.hap类型子泳道的**Details**区域中新增Path列，用于显示各采样点PSS占比最大的文件路径。选中采样点，右侧**Path List**列表按PSS占比降序显示文件路径，最多显示10条，占比为0的文件路径不显示。
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/89/v3/jYOcHPWdQ6O4JjCTbF7zXg/zh-cn_image_0000002793022966.png?HW-CC-KV=V1&HW-CC-Date=20261205T121129Z&HW-CC-Expire=31536000000&HW-CC-Sign=CF48F67CC513D95A9CE6864654E1E7D5DA6D325C3F534D1E860FC5C770561F7F)
  - ArkTS Allocation泳道：
    主泳道：显示被选择进程所使用的所有ArkTS内存总和，框选后展示此时段内录制到的所有方舟实例的对象分配信息。
    子泳道：显示当前框选时段内运行对象的内存使用情况，包括层级、对象自身内存大小、对象关联内存大小等。
    Details区域中带![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c/v3/S-ghcuhuR5SdaEomj2u1og/zh-cn_image_0000002793022954.png?HW-CC-KV=V1&HW-CC-Date=20261205T121129Z&HW-CC-Expire=31536000000&HW-CC-Sign=586838EDB19539FD5CB92E7ED19D91740C137AE76685364283CB80D5FF89700B)标识的对象，表示其可以通过窗口访问。每个时段内已经释放的内存标记为灰色，未释放的内存标记为绿色。
    该泳道即将下线，推荐使用[Snapshot模板](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-snapshot-basic-operations)分析ArkTS内存泄漏。
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4f/v3/WGPMiFVyQ6yjXvuu1aW9uQ/zh-cn_image_0000002793022972.png?HW-CC-KV=V1&HW-CC-Date=20261205T121129Z&HW-CC-Expire=31536000000&HW-CC-Sign=E21A6E5454B24B41246E608D07DA48135DEF14EDD7AA9DACB30B20AD96DCC7D3)
  - ArkTS Snapshot泳道：在Statistics区域中点击任一对象后，右侧More区域Native List区域将展示引用该实例对象的Native堆栈信息。
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/49/v3/jq1oE_mPQJGk3maDvQJxMQ/zh-cn_image_0000002792863028.png?HW-CC-KV=V1&HW-CC-Date=20261205T121129Z&HW-CC-Expire=31536000000&HW-CC-Sign=1928AAC8B2109BDEC765D7F6D73095FDBB8B6DB2AAC161EA1DAC7D65351F7305)
  - All Heap & Anonymous VM或All Heap或All Anonymous VM或System Resources或Graphic Memory泳道：框选子泳道后显示具体的内存分配，包括静态统计数据、分配栈等。
    - Statistics区域：显示该段时间内的静态分配情况，包括分配方式、总分配内存大小、总分配次数、尚未释放的内存大小、尚未释放次数、已释放的内存大小、已释放次数。点击任意对象上的跳转按钮，可跳转至此类对象的详细占用/分配信息。统计模式下不支持跳转。
      - 在System Resources子泳道的Statistics区域中不提供内存大小数据。
    - Call Trees区域：显示线程的内存分配栈情况，包括函数地址或符号、分配大小、占比以及函数栈帧的类别、so库的构建ID（Build ID）等。
      - System Resources子泳道的Call Trees区域中不提供分配大小数据。
      - 从26.0.0版本开始，支持展示so库的构建ID（Build ID）。
      - 26.0.0以下版本，当未开启统计模式（Statistics Mode），且录制ArkTS Snapshot泳道时，框选All Heap & Anonymous VM/All Heap/Native Heap子泳道，单击任一行栈帧，More区域显示经过该栈帧的分配内存最大的调用栈和ArkTS对象列表（ArkTS Object List）。否则，单击任一行栈帧，More区域显示经过该栈帧的分配内存最大的调用栈。
        26.0.0及以上版本，无论是否开启统计模式，录制ArkTS Snapshot泳道，框选All Heap & Anonymous VM/All Heap/Native Heap子泳道，单击任一行栈帧，More区域都会显示经过该栈帧的分配内存最大的调用栈和ArkTS对象列表（ArkTS Object List）。
      点击**ArkTS Object List**列表中的跳转按钮，跳转到ArkTS Snapshot泳道中的目标对象节点。
      从26.0.0版本开始，点击右侧More区域中**Heaviest Stack**列表左侧的![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/23/v3/vsv_KRDHQyqdW5AHb3JV2g/zh-cn_image_0000002792862992.png?HW-CC-KV=V1&HW-CC-Date=20261205T121129Z&HW-CC-Expire=31536000000&HW-CC-Sign=53203DD8B03E111600640B4D6EC25FBA3047C32F680055C197BD445B85B7659B)按钮，将Heaviest Stack列表中的数据导出到本地进行保存。
      ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/33/v3/hAUXcqo-SfKRCsBS4esjow/zh-cn_image_0000002793022944.png?HW-CC-KV=V1&HW-CC-Date=20261205T121129Z&HW-CC-Expire=31536000000&HW-CC-Sign=61FA9D2626DABE2016084680FA018FE82DDD09BD42BD4335E1CF03EF0FDA40D8)
    - Allocations List区域：显示内存分配的详细信息，包括内存块起始地址、时间戳、当前活动状态、大小、调用的库、调用库的具体函数、事件类型（与Statistics区域的分配方式对应）等。选择任一对象，右侧会展示与该对象相关的所有库和调用者。
      - System Resources子泳道的Allocations List区域中不提供内存块起始地址、大小。
      - 统计模式（Statistics Mode）开启后，不存在Allocations List信息。
      ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4a/v3/43v4USWJTaq4MlUs6cNxYQ/zh-cn_image_0000002821822919.png?HW-CC-KV=V1&HW-CC-Date=20261205T121129Z&HW-CC-Expire=31536000000&HW-CC-Sign=5E6D23F00143DBA589123DB98A15D470F2DA00ED2EF40D4CAF2A5A0FCD01E836)
  - Native Leaks泳道：框选或点选泄漏点后展示泄漏点的数据，包括Native泄漏对象名称、聚类后的总数、聚类后的总内存大小、单行栈帧的类型、内存分配栈等。
    - 统计模式（Statistics Mode）开启后，Symbol Name不提供线程名信息。
    从26.0.1版本开始，点击Detail区域左侧的![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c/v3/AQvKNZzIR0mjApsvQObe9w/zh-cn_image_0000002793023002.png?HW-CC-KV=V1&HW-CC-Date=20261205T121129Z&HW-CC-Expire=31536000000&HW-CC-Sign=BCB146B44BA78C6661BC69ECF7C84D281751C70C4539E27A82559DB9D62D45FB)按钮，可将Native Leaks详细数据导出到本地进行保存。
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/11/v3/bEEia1H_SmKBQ0pl_EWKjg/zh-cn_image_0000002821822937.png?HW-CC-KV=V1&HW-CC-Date=20261205T121129Z&HW-CC-Expire=31536000000&HW-CC-Sign=00145E90942EA2FC95AF11A40356998F79BD428DF71B5FA1CF40EA922E5DFC42)
4. （可选）根据分析结果，双击可能存在问题的调用栈，跳转至相关代码。开发者可根据实际需要进行优化。
  Release应用暂不支持跳转到用户侧Native代码。

#### DevEco Studio 6.1.0 Beta1以下版本

在设备连接完成后，可按照如下方法查看内存分析结果：

1. 构建应用前请参考[模块级build-profile.json5文件](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-hvigor-build-profile)，增加strip字段并赋值为false（strip：是否移除当前模块.so文件中的符号表、调试信息，配置为false代表不移除）。采集函数栈解析符号需要附带符号表信息，无符号表信息可能采集不到函数名称，因此请按照下图进行配置。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/40/v3/xHGb3GtqQi6A6mUKKkM3Yg/zh-cn_image_0000002793022938.png?HW-CC-KV=V1&HW-CC-Date=20261205T121129Z&HW-CC-Expire=31536000000&HW-CC-Sign=835B1B6F9459892B2C810B63E21F3D784DE25DF295004377EC0997F7A729507D)
2. 创建Allocation分析任务并录制相关数据，操作方法可参考[性能问题定位：深度录制](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/deep-recording)，或在会话区选择**Open File**，导入历史数据。在录制前单击![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/66/v3/uSS_NTRDQx-JH2apf4g1bQ/zh-cn_image_0000002821822933.png?HW-CC-KV=V1&HW-CC-Date=20261205T121129Z&HW-CC-Expire=31536000000&HW-CC-Sign=89FC2A6092E67592E71C629E2F3508F4CD38214E39CE843DB9DD868F4487A200)指定要录制的泳道。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/13/v3/w9eh_yq5TEaBApgSQYz9uQ/zh-cn_image_0000002793022982.png?HW-CC-KV=V1&HW-CC-Date=20261205T121129Z&HW-CC-Expire=31536000000&HW-CC-Sign=ABE913F63C762AE0B861105A2F2131B767A53A107524DB97EEFD9C4554DB0931)
  - 在任务分析窗口，可以通过“Ctrl+鼠标滚轮”缩放时间轴，通过“Shift+鼠标滚轮”左右移动时间轴。或使用快捷键W/S放大或缩小时间轴，使用A键/D键可以左右移动时间轴。
  - 将鼠标悬停在泳道任意位置，可以通过M键添加单点时间标签。
  - 鼠标框选要关注的时间段，可以通过“Shift+M”添加时间段时间标签。
  - 在任务分析窗口，可以通过“Ctrl+, ”向前选中单点时间标签，通过“Ctrl+. ”向后选中单点时间标签。
  - 在任务分析窗口，可以通过“Ctrl+[ ”向前选中时间段时间标签，通过“Ctrl+]”向后选中时间段时间标签。
  - Allocation分析支持离线符号解析能力，请参见离线符号解析。
  - 在任务录制过程中，单击分析窗口左上角的![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/76/v3/bq1QgHTvTg2VMTW15Supdw/zh-cn_image_0000002821822913.png?HW-CC-KV=V1&HW-CC-Date=20261205T121129Z&HW-CC-Expire=31536000000&HW-CC-Sign=3B308BBDFDFC77FCEA4555B63A3ED4B43B966D502D509476E6D3E7D1CD2E57D1)可启动内存回收机制。
  - 当方舟虚拟机的调优对象的某个程序/进程占用的部分内存空间在后续的操作中不再被该对象访问时，内存回收机制会自动将这部分空间归还给系统，降低程序错误概率，减少不必要的内存损耗。
  - Memory泳道：显示当前进程的物理内存使用情况，其度量方式包含：
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8b/v3/xIuCV0SwRXa-moMpWqIxIw/zh-cn_image_0000002821742887.png?HW-CC-KV=V1&HW-CC-Date=20261205T121129Z&HW-CC-Expire=31536000000&HW-CC-Sign=8873DDE0E46A6807D8A8E0B6AFB2B26864D81FD9961C4A48C5ABC34A0AF13011) PSS：进程独占内存和按比例分配共享库占用内存之和。
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1e/v3/c9_yV2nySGSbTVsK0OMZ3Q/zh-cn_image_0000002821822927.png?HW-CC-KV=V1&HW-CC-Date=20261205T121129Z&HW-CC-Expire=31536000000&HW-CC-Sign=7E8334C4137AE8AEC6739B50FFEA678F5A279E4BCDBE620A5F359D4109727074) RSS：进程独占内存和相关共享库占用内存之和。
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8d/v3/s3eDNjbOSh659675QBRdnA/zh-cn_image_0000002821742931.png?HW-CC-KV=V1&HW-CC-Date=20261205T121129Z&HW-CC-Expire=31536000000&HW-CC-Sign=7BA3471645FA4666FE4985EAB33EDFDD229932EFEE571664EF5C032ADA260D3F) USS：进程独占内存。
    默认只显示PSS的统计图，如需要查看USS或RSS，需要在Memory泳道的右上角点选相关数据类型。
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a1/v3/IpdZg1SvRtSAEPlmOqM6QA/zh-cn_image_0000002793022968.png?HW-CC-KV=V1&HW-CC-Date=20261205T121129Z&HW-CC-Expire=31536000000&HW-CC-Sign=B2EB553DBA0046BCDE59413709C351546EB035B0110A8C490728E0BF4D569E8E)
    展开Memory泳道，子泳道展示的是按照内存类型将进程PSS值拆分开的各个维度的内存信息，类型包含ArkTS Heap/Native Heap/GL/Graph/Guard/AnonPage Other/FilePage Other/Dev/Stack/.hap/.so/.ttf。默认展示其中的五个子泳道，如要显示其他子泳道，可以点击主泳道的options标签并勾选其他泳道来查看。
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/db/v3/EIoTTL2VRFqguCPqI3SkFA/zh-cn_image_0000002793022950.png?HW-CC-KV=V1&HW-CC-Date=20261205T121129Z&HW-CC-Expire=31536000000&HW-CC-Sign=3E5E151F4AB18182A0EDBED75FE3813450F3037F6C27B56E0DAFFF6396DAF144)
    | 子泳道 | 说明 |
    | --- | --- |
    | ArkTS Heap | ArkTS堆的内存占用。 |
    | Native Heap | Native层（主要是应用依赖的so库的C/C++代码）使用new/malloc分配的堆内存。 |
    | GL | 包括应用和RS，应用为纹理内存，RS为纹理和图形渲染内存。 |
    | Graph | 该进程按去重规则统计的dma内存占用，包括直接通过接口申请的dma buffer和通过allocator_host申请的dma buffer。 |
    | Guard | 保护段所占内存。 |
    | AnonPage Other | 其他所有匿名页所占内存（非heap、anon:native_heap、anon:ArkTS heap开头的匿名页）。 |
    | FilePage Other | 其它映射到文件页但不能被归类到.so/.db/.ttf类型的内存占用。 |
    | Dev | 进程加载的以/dev开头的文件所占内存。 |
    | Stack | 栈内存。 |
    | .hap | 进程加载的.hap文件所占内存。 |
    | .so | 进程加载的.so动态库所占内存。 |
    | .ttf | 进程加载的.ttf字体文件所占内存。 |
  - ArkTS Allocation泳道：显示方舟虚拟机上的内存分配信息。该泳道默认不展示，如需录制该泳道数据，在录制前单击左上角菜单栏![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ac/v3/i3NaXsjYRe6SEuNT2w4ViA/zh-cn_image_0000002793022978.png?HW-CC-KV=V1&HW-CC-Date=20261205T121129Z&HW-CC-Expire=31536000000&HW-CC-Sign=7EAE8AF02AE4EECAB4FBF2800CFEA09886571D8A698D64D952787DE66F323D49)图标，勾选ArkTS Allocation泳道。由于隐私安全政策，已上架应用市场的应用不支持录制此泳道。该泳道即将下线，推荐使用Snapshot模板分析ArkTS内存泄漏。
    由于较大的性能开销可能导致卡顿/卡死问题，暂不支持同时录制ArkTS Allocation和Native Allocation两条泳道，以及ArkTS Allocation和Graphic Memory两条泳道。
  - Native Allocation泳道：显示具体的Native内存分配情况，包括静态统计数据、分配栈、每层函数栈消耗的Native内存等信息。由于隐私安全政策，已上架应用市场的应用不支持录制此泳道。
    单击工具控制栏中的
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a1/v3/GtObA6YcQ3uKdYF6IRlaZA/zh-cn_image_0000002792863026.png?HW-CC-KV=V1&HW-CC-Date=20261205T121129Z&HW-CC-Expire=31536000000&HW-CC-Sign=78D201074CD0423D5B86079C1EC8C92A1D6A037BC1E9BEF2DA3897560CCA5C5C)
    按钮，可以设置是否为统计模式、统计间隔、最小跟踪内存、回栈模式、JS回栈、JS回栈深度和Native回栈深度。
    | 配置项 | 说明 |
    | --- | --- |
    | Statistics Mode | 该项配置代表是否开启统计模式采集数据，默认开启。开启后，数据会每隔Sampling Interval中设置的时间从设备端汇总并返回。关闭后，处于非统计模式，每次内存分配后数据会实时从设备端返回。 |
    | Sampling Interval | 统计时间间隔。仅在统计模式下需要设置，可设置范围为1s~3600s，默认为10s。 |
    | Native Allocation Filter Size | 最小跟踪内存，该参数表示最小抓取的内存大小。可配置范围为0-65535Bytes，默认为1024Bytes。 |
    | Backtrace Mode | 内存分配栈回栈模式。当前提供FP和DWARF两种回栈模式。FP回栈是通过帧指针（FP寄存器）链接栈帧，直接遍历调用链。DWARF回栈是基于编译器生成的DWARF调试信息进行栈回溯。默认FP回栈。FP回栈性能更好，但在某些特定场景下（例如so的编译参数控制），FP回栈可能失效，此时可选择DWARF回栈尝试。 |
    | Record JS Stack | 是否开启JS回栈。开启后，系统回栈时会自动从Native向JS层回栈，完成Native到JS的栈缝合，适合ArkTS/JS代码调用Native的场景。 |
    | JS Backtrace Depth | JS回栈深度。可配置范围为1-128，默认10层。 |
    | Native Backtrace Depth | Native回栈深度。可配置范围为5-100，默认10层。 |
    | Backtrace Stack | 回栈深度。仅当Backtrace Mode选择为DWARF模式的情况下存在，其层数代表着JS与Native的共同回栈深度。可配置范围为5-100，默认20层。 |
    - 设置的最小跟踪内存数值越小、回栈深度越大，可能会导致DevEco Profiler卡顿。请根据应用实际的调测情况进行合理设置。
    - 统计模式用于不关注单次分配、关注应用较长时间的内存变化情况的场景，将指定的采样间隔内的数据做合并统计，以达到降低处理数据量，提高录制效率和时长的目的。设置的Sampling Interval为近似值，即尽可能地在接近这个时间内做统计汇总，存在一定的偏差，偏差不超过1s，偏差不会对内存分配的正确性产生影响。
    - 使用统计模式时，录制的结束时间需要是Sampling Interval即采样周期的整数倍，例如当采样周期是10s时，停止录制时间建议在11s+/21s+，以此类推，留出余量给系统做数据处理与传输。
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/38/v3/3rQXJSjmREKnbuB-ZRYUCA/zh-cn_image_0000002821822887.png?HW-CC-KV=V1&HW-CC-Date=20261205T121129Z&HW-CC-Expire=31536000000&HW-CC-Sign=800E90CE97B34A5F9BD1D2747A8B309EEBF167FEE11077272D7C89ABDDD2BAFF)
  - Graphic Memory泳道：DevEco Studio 6.0.2 Beta1版本新增，显示图形渲染相关的内存分配情况。由于隐私安全政策，已上架应用市场的应用不支持录制此泳道。
    展开主泳道，包括Vulkan、OpenGL ES、OpenCL三条子泳道。其中Vulkan子泳道对应GPU_VK类型的内存分配数据，OpenGL ES子泳道对应GPU_GLES类型的内存分配数据，OpenCL子泳道对应GPU_CL类型的内存分配数据。
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/01/v3/uzVs5GAAQ0SDUEtPxH-1DA/zh-cn_image_0000002792862988.png?HW-CC-KV=V1&HW-CC-Date=20261205T121129Z&HW-CC-Expire=31536000000&HW-CC-Sign=5CA26AA5FA5FF737CBD249F00B3F8D2B0B73E41E928578A918A88DA46245C559)
3. 在目标泳道上长按鼠标左键并拖拽，框选要展示分析的时间段，Details区域中显示此时间段内指定类型的内存分析统计信息。
  - Memory泳道：
    - 主泳道的详情区域显示当前框选时间段内各采样点的应用内存PSS总和，以及各种内存页面状态的内存占用总和。
      ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8d/v3/RTHsjX2gQTCm_M2FfrSb4g/zh-cn_image_0000002821742937.png?HW-CC-KV=V1&HW-CC-Date=20261205T121129Z&HW-CC-Expire=31536000000&HW-CC-Sign=C7D7ECD85D5E9E9DD2E0E0B0A4811BF0E73450EC29AD9EF7594754FA6460B6D0)
    - 子泳道的详情区域显示该泳道所代表的内存类型的框选时间段内各采样点的PSS总和以及各种内存页面状态的实际占用情况。
      Graph字段统计方式为：计算/proc/process_dmabuf_info节点下该进程使用的内存大小。
      ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a6/v3/tBocqtejSFSfvbhsVZER9g/zh-cn_image_0000002792863032.png?HW-CC-KV=V1&HW-CC-Date=20261205T121129Z&HW-CC-Expire=31536000000&HW-CC-Sign=C33E96EEA4564A42EAB029F95102CB4D59C1E92E0CB32C5FF90C332E71675CA6)
  - ArkTS Allocation泳道：显示被选择进程所使用的所有ArkTS内存总和，框选后展示此时段内录制到的所有方舟实例的对象分配信息。框选子泳道后显示当前框选时段内运行对象的内存使用情况，包括层级、对象自身内存大小、对象关联内存大小等。该泳道即将下线，推荐使用Snapshot模板分析ArkTS内存泄漏。
    “Details”区域中带![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6e/v3/6iDhEo-_S_yjzGqzM-btaw/zh-cn_image_0000002792862984.png?HW-CC-KV=V1&HW-CC-Date=20261205T121129Z&HW-CC-Expire=31536000000&HW-CC-Sign=E9698E431BB6EE616C99540B513E90FAE3E8557786D14253FF6E0952273A5487)标识的对象，表示其可以通过窗口访问。每个时段内已经释放的内存标记为灰色，未释放的内存标记为绿色。
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/bf/v3/7QrhU5KmT1K6OmLj94LVsw/zh-cn_image_0000002792863010.png?HW-CC-KV=V1&HW-CC-Date=20261205T121129Z&HW-CC-Expire=31536000000&HW-CC-Sign=BAE1E9BD6F7C32094803E766AAD454C3A2B7D3F5F6AABCBAC0158342FC130009)
  - Native Allocation或Graphic Memory泳道：框选子泳道后显示具体的内存分配，包括静态统计数据、分配栈等。
    - Statistics区域中显示该段时间内的静态分配情况，包括分配方式（Malloc或Mmap）、总分配内存大小、总分配次数、尚未释放的内存大小、尚未释放次数、已释放的内存大小、已释放次数。
      点击任意对象上的跳转按钮，可跳转至此类对象的详细占用/分配信息。当前统计模式下不支持跳转。
    - Call Trees区域显示线程的内存分配栈情况，包括函数地址或符号、分配大小、占比以及函数栈帧的类别等。单击任一行栈帧，“More”区域将显示经过该栈帧的分配内存最大的调用栈。
    - Allocations List显示内存分配的详细信息，包括内存块起始地址、时间戳、当前活动状态、大小、调用的库、调用库的具体函数、事件类型（与Statistics区域的分配方式对应）等。
      统计模式（Statistics Mode）开启后，不存在Allocations List信息。
      选择任一对象，右侧会展示与该对象相关的所有库和调用者。
      ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/91/v3/bl1ByK1uTbSWuXmUW-Xhjg/zh-cn_image_0000002821822929.png?HW-CC-KV=V1&HW-CC-Date=20261205T121129Z&HW-CC-Expire=31536000000&HW-CC-Sign=314844D6AE12F70B5605C8D6D44AFF0F8F91F172EEB0DFFDBD3E43BC12DB73AF)
4. （可选）根据分析结果，双击可能存在问题的调用栈，跳转至相关代码。开发者可根据实际需要进行优化。
  Release应用暂不支持跳转到用户侧Native代码。
