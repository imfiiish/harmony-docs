---
title: "代码生成"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide--code-generation
fileName: ide--code-generation
lang: cn
section: "工具 > 开发工具 > DevEco Studio（Windows/macOS版） > 使用AI智能辅助编程（不推荐） > 智能执行"
updated: "2026-11-28 01:32:55"
---
# 代码生成

CodeGenie具备自然语言代码生成能力，在**对话框内**输入代码需求描述，点击![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e9/v3/93QQyI_NSmW9CiuFNqk-9Q/zh-cn_image_0000002821822941.png?HW-CC-KV=V1&HW-CC-Date=20261205T121130Z&HW-CC-Expire=31536000000&HW-CC-Sign=6F4B8EBDFEF301CCB9DA7B17ECFC40C6DA375825D743A1811C176477B7458709)发送，将自动生成符合要求的代码段。

DevEco Studio 6.0.2 Beta1之前版本，生成的代码一键复制![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/43/v3/yAa9TvzeQIO6oNOMblVbCg/zh-cn_image_0000002793022988.png?HW-CC-KV=V1&HW-CC-Date=20261205T121130Z&HW-CC-Expire=31536000000&HW-CC-Sign=76C0BA73DA22D1239598379C8D34EF0C9215D6845D678C0F4DBF3AD9991F4DC0)或一键插入![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9c/v3/huKeKq_lShK-V-wijjeKuQ/zh-cn_image_0000002821742935.png?HW-CC-KV=V1&HW-CC-Date=20261205T121130Z&HW-CC-Expire=31536000000&HW-CC-Sign=9D945FC4B0AFA7547F33A37F328E8F6FA1953B3857EFC92586C0A90CA04F11EF)至编辑区当前光标位置。

在DevEco Studio 6.0.2 Beta1版本，生成的代码直接应用到代码文件中；在**Changed Files**中可查看被修改的文件，修改前后内容对比，逐项接受或拒绝；代码还原，以及支持在问答区编译验证功能。

从DevEco Studio 6.0.2 Release版本开始，使用HarmonyOS Act智能体时，生成的代码直接应用到代码文件中；在**Changed Files**中可查看被修改的文件，修改前后内容对比，逐项接受或拒绝；代码还原，以及支持在问答区编译验证。

**操作步骤**

1. 选择HarmonyOS Act智能体，在对话框输入功能描述，点击![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/34/v3/hLUgVVKgS72VgDfRywH06A/zh-cn_image_0000002793022994.png?HW-CC-KV=V1&HW-CC-Date=20261205T121130Z&HW-CC-Expire=31536000000&HW-CC-Sign=82D197B7134A2088CC082C915BA111AC0AD2B0EF0DBA1C9547D2CB374F3C9401)发送，等待生成。
2. 在问答区域的Changed Files可以查看被修改的文件，点击文件对比修改前后差异；将鼠标悬浮在文件路径上，点击![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/58/v3/p9FMUlCARuKe_8t2ne4S8A/zh-cn_image_0000002792863022.png?HW-CC-KV=V1&HW-CC-Date=20261205T121130Z&HW-CC-Expire=31536000000&HW-CC-Sign=361DA150584CFF6A2E6705FEC5B8836582B063279A5927E8A8524247DFC56484)可接受或拒绝该文件的修改；点击Accept All/Reject All按钮，接受或拒绝所有文件的修改；在编辑器右键Local History > Show History，查看历史修改文件还原代码。
3. 点击问答区中Run，可以编译验证；开启Auto Run开关，可以开启自动编译验证。Auto Run更多描述可参考Agent配置。

**示例**

在index页面中添加一个可以跳转至另外页面的按钮。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/20/v3/NkmBHkcGRUOaEypGeFdvmA/zh-cn_image_0000002821742947.gif?HW-CC-KV=V1&HW-CC-Date=20261205T121130Z&HW-CC-Expire=31536000000&HW-CC-Sign=C464EA9C51F1DE2A7D542655BCA92BB356E554898CF85B1428BC667CEBD4D4E5)
