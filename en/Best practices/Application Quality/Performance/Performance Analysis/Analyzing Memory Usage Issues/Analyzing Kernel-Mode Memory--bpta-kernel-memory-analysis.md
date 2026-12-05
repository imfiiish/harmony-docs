---
title: "Analyzing Kernel-Mode Memory"
source: https://developer.huawei.com/consumer/en/doc/doccenter-app-quality/bpta-kernel-memory-analysis
fileName: bpta-kernel-memory-analysis
lang: en
section: "Best practices > Application Quality > Performance  > Performance Analysis > Analyzing Memory Usage Issues"
updated: "2026-11-23 13:53:06"
---
# Analyzing Kernel-Mode Memory

**Stack capturing of heap memory by DevEco**

The Allocation template of DevEco Studio Profiler helps you analyze the information about heap memory allocation and release, memory mapping, and call stacks.

#### Procedure

1. Open the IDE and choose Profiler.
2. Click Allocation.
3. Click Create Session to create a recording session.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/da/v3/Yl1LY-d2S-Wj88P6BwVRKQ/en-us_image_0000002795565162.png?HW-CC-KV=V1&HW-CC-Date=20261205T130729Z&HW-CC-Expire=31536000000&HW-CC-Sign=69AB3AC852F1752E6BFD7F98733730D34CCF2EDE359C6A149B3986761B20756D)
4. Select Memory from the filter.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a0/v3/ON_zO-I7SkyCkm8KjDiKzA/en-us_image_0000002824005195.png?HW-CC-KV=V1&HW-CC-Date=20261205T130729Z&HW-CC-Expire=31536000000&HW-CC-Sign=A49657922FC02D437EBDEA4DA14F964CC408D449E4EE6E3045081B16A3AE0445)
5. Click the button to start stack capturing.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/59/v3/w_upoH8RQvqc85SA3jkBDw/en-us_image_0000002795405224.png?HW-CC-KV=V1&HW-CC-Date=20261205T130729Z&HW-CC-Expire=31536000000&HW-CC-Sign=EFCAEABAC5BD9317D930F8E59B837048DDA81C468467F132452469F99EB47B3A)
6. After the recording is complete, click the recording result and analyze the growth trend of each memory in Memory.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/aa/v3/ZBvTtvsGTUaUDzgCnXdWWA/en-us_image_0000002824005199.png?HW-CC-KV=V1&HW-CC-Date=20261205T130729Z&HW-CC-Expire=31536000000&HW-CC-Sign=D32B5ED968F549D038C8AAB3F5752AFA93856F4B075CE76A9166135AE6B75A6E)

#### Memory Type Description

- FilePage Other: ashmem memory used by the app
- GL: GPU memory used by the app
- Graph: ION memory used by the app

When these types of memory increase, serious problems such as system suspension and artifacts may occur. In such cases, rectify the problems as soon as possible. For details, see the analysis methods for ashmem and ION memory leaks in [Analyzing Memory Leaks](https://developer.huawei.com/consumer/en/doc/doccenter-app-quality/bpta-stability-leak-way#section2825227501).
