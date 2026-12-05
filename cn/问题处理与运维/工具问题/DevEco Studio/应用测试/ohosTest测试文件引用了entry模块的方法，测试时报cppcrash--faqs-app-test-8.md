---
title: "ohosTest测试文件引用了entry模块的方法，测试时报cppcrash"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-tools-faq/faqs-app-test-8
fileName: faqs-app-test-8
lang: cn
section: "问题处理与运维 > 工具问题 > DevEco Studio > 应用测试"
updated: "2026-10-27 03:14:41"
---
# ohosTest测试文件引用了entry模块的方法，测试时报cppcrash

**问题现象**

如果ohosTest测试文件引用了entry的方法，并且entry中存在以普通形式（例如"entry/ets/workers/Worker.ets"）加载worker时，测试执行期间会报cppcrash。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b5/v3/pQE3iOy1QJaJ974ujUbFIA/zh-cn_image_0000002654798189.png?HW-CC-KV=V1&HW-CC-Date=20261205T121404Z&HW-CC-Expire=31536000000&HW-CC-Sign=67B78273F831EF1EB8603B9A8660DCF40CC7AFC5D7981F380515F09ABE90817B)

**解决措施**

修改entry中实例化worker的路径形式为带@标识的路径加载形式或相对路径加载形式，再次执行测试以确保可以正常通过。

- @标识路径加载形式("@entry/ets/workers/Worker.ets")：
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/58/v3/UKLBSEGZTj6J6qktszcMiQ/zh-cn_image_0000002624638728.png?HW-CC-KV=V1&HW-CC-Date=20261205T121404Z&HW-CC-Expire=31536000000&HW-CC-Sign=5B65698B5A1BCF18B3290AC5B3E5670EFA24DD028B6813CB374F741869E4C711)
- 相对路径加载形式("../workers/Worker.ets")：
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e1/v3/4CbAPdgUQ2-qzJQKLxha4Q/zh-cn_image_0000002654838145.png?HW-CC-KV=V1&HW-CC-Date=20261205T121404Z&HW-CC-Expire=31536000000&HW-CC-Sign=EFB02700EA2D4113B13A9F7A6A91FC06E5AB07CFB71EC5E434224A42934B0B5A)
