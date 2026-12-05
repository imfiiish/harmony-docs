---
title: "Windows电脑上启动模拟器，提示可申请内存不足"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-tools-faq/faqs-app-running-39
fileName: faqs-app-running-39
lang: cn
section: "问题处理与运维 > 工具问题 > DevEco Studio > 应用运行"
updated: "2026-10-27 03:15:00"
---
# Windows电脑上启动模拟器，提示可申请内存不足

**问题现象**

启动模拟器时，如果系统提示“当前可申请的内存不足”，表示Windows电脑内存不足。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/68/v3/si4EzdmyRc6_d8ToVVLW0g/zh-cn_image_0000002624638676.png?HW-CC-KV=V1&HW-CC-Date=20261205T121404Z&HW-CC-Expire=31536000000&HW-CC-Sign=F19E4B3A2FB8D7AF0DFCEB27C2829A41F406BFE909AA0243673EB1178A139965)

**解决措施**

1. 打开任务管理器的详细信息页面，在列表表头右键选择列，勾选“提交大小”，然后点击“提交大小”列进行排序，关闭提交大小占用高的进程。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/fb/v3/Y9eiXx8wRRK4bemRzLK1rA/zh-cn_image_0000002624478768.png?HW-CC-KV=V1&HW-CC-Date=20261205T121404Z&HW-CC-Expire=31536000000&HW-CC-Sign=21D29394CAB500BE38E6F32F8F688A2DC59EB2FFF04F749596C9AF81374BF469)
2. 打开任务管理器的性能和内存页面，确保已提交内存的剩余量大于模拟器设置的RAM大小。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/36/v3/bdWZ_TqURq21kT4bKyy_hw/zh-cn_image_0000002624638678.png?HW-CC-KV=V1&HW-CC-Date=20261205T121404Z&HW-CC-Expire=31536000000&HW-CC-Sign=13A7D63BE457CF9494CBC567650597F39323E39542C96F2B0287DB339EF4E849)
