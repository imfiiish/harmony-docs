---
title: "DevEco Profiler术语"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-profiler-glossary
fileName: ide-profiler-glossary
lang: cn
section: "工具 > 开发工具 > DevEco Studio（Windows/macOS版） > 优化应用性能 > 附录"
updated: "2026-11-28 01:33:08"
---
# DevEco Profiler术语

#### 异步栈缝合

在异步回栈时，可单击工具控制栏中的![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/90/v3/GQDVQhflRGu9qOKOwc6h9w/zh-cn_image_0000002792863540.png?HW-CC-KV=V1&HW-CC-Date=20261205T121129Z&HW-CC-Expire=31536000000&HW-CC-Sign=5A9F7F45F30032018834EE6799494E9F9E0AC0D60AFBF7C5289BC1153180CE3A)按钮，配置异步栈嵌套层数和异步回栈层数。

如下图中的start_malloc_xxx_work异步调用malloc_xxx_work，当开关未开启时，仅能回malloc_xxx_work栈帧；当开关开启后，支持回malloc_xxx_work栈帧和start_malloc_xxx_work栈帧。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9a/v3/-vtQQaKQRdyfn-yZhEDYJw/zh-cn_image_0000002821743447.png?HW-CC-KV=V1&HW-CC-Date=20261205T121129Z&HW-CC-Expire=31536000000&HW-CC-Sign=2923CDAF67A831748EECB8322437945FBA5C6625A83EE2FCC0A55143F5FE4FD0)
