---
title: "本地知识库配置"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-ocal-knowledge
fileName: ide-ocal-knowledge
lang: cn
section: "工具 > 开发工具 > DevEco Studio（Windows/macOS版） > 使用AI智能辅助编程（不推荐）"
updated: "2026-11-28 01:32:40"
---
# 本地知识库配置

从DevEco Studio 6.0.0 Beta5开始，CodeGenie允许用户导入设计文档和代码等文件形成文档集，多个文档集组合成本地知识库。智能问答时，根据用户输入内容检索本地知识库以提升AI生成的能力。

#### 操作步骤

1. 点击**File > Settings**（macOS为**DevEco Studio > Preferences/Settings**）**> CodeGenie****> Knowledge >****Docs**，或在DevEco Studio右侧边栏点击**CodeGenie**（或输入快捷键**Alt/Option+U**）**>****@****Add Context** **> Docs > Set Local Knowledge Base**，进入配置页面。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d1/v3/wvkI4CJxRUSkaP-XyGWxNA/zh-cn_image_0000002793023706.png?HW-CC-KV=V1&HW-CC-Date=20261205T121130Z&HW-CC-Expire=31536000000&HW-CC-Sign=71681E295E4AD0558E047A50009D0E0E89C9EF688FDA1A28213788AB2912C8D4)
2. 首次打开时，点击![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/27/v3/kBzyZdPeSZm8twMA4IOVTA/zh-cn_image_0000002792863738.png?HW-CC-KV=V1&HW-CC-Date=20261205T121130Z&HW-CC-Expire=31536000000&HW-CC-Sign=46CE8A9637139601373BDE056C9D40F1E1611ADE8B7C4ECB0D09F07AE1DBCF65)按钮，填写相关信息，创建文档集。
  - Knowledge Base Path：知识库保存路径。在同一个路径下保存的文档集，会形成一个知识库。
  - Document set name：文档集名称。
  - Description：可选，文档集描述。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8a/v3/KiuvX27GTJOTEe3o-JMTQw/zh-cn_image_0000002821823657.png?HW-CC-KV=V1&HW-CC-Date=20261205T121130Z&HW-CC-Expire=31536000000&HW-CC-Sign=3F0CE87E67A5B8F25499C065212611BB9091F2ED1855F4B44754A3ED5FDB839A)
3. 点击![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/35/v3/uiGsWTqHRA2uO_Lx9JFbKQ/zh-cn_image_0000002793023702.png?HW-CC-KV=V1&HW-CC-Date=20261205T121130Z&HW-CC-Expire=31536000000&HW-CC-Sign=322702AA82EABC8B4E356830E494A15572800BA236E4D1CD4C941DD351FCB89B)按钮，添加文档集中的文件，添加成功的文件在下方展示。
  1. 支持的文件格式：txt、md、json、html、cpp、ets、ts、js。
  2. 单个文档集中文件个数：不超过1000个。
  3. 单个文件大小：不超过10M。
  4. 单个知识库中文档集个数：不超过20个。
  5. 单个知识库大小：不超过50M。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/06/v3/EGSfO9AyThqVf9oVyDCxkg/zh-cn_image_0000002821743647.png?HW-CC-KV=V1&HW-CC-Date=20261205T121130Z&HW-CC-Expire=31536000000&HW-CC-Sign=A41742FF43A7AC9574B41546E9178B0AED1FF18BF59414E368A08BD71CE7A50B)
4. 点击“**OK**”，完成本地知识库配置和同步，在DevEco Studio页面下方**Storing document set**可查看同步进度。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/27/v3/lVuCw2WUTo2_PoHhHNqFMA/zh-cn_image_0000002821743651.png?HW-CC-KV=V1&HW-CC-Date=20261205T121130Z&HW-CC-Expire=31536000000&HW-CC-Sign=405EDEECC66EDB802383BF36976F84D6EE12867AAB4C46C44D82A8F030FC0483)
5. 同步完成后，在对话框中输入**@**符号选择**Docs**，或点击上方**@****Add Context****> Docs**，选择需要的文档集。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/73/v3/8sKZ1Cj-RTWUNqMms0cxxw/zh-cn_image_0000002821823653.png?HW-CC-KV=V1&HW-CC-Date=20261205T121130Z&HW-CC-Expire=31536000000&HW-CC-Sign=C2DAC955C4A364FEF5DA09FB0B60B1A3D5139904D123880B17E0A5CD300B6272)
6. 选择代码文件进行问答，具体请参考[智能问答](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-harmonyos-ask)。
