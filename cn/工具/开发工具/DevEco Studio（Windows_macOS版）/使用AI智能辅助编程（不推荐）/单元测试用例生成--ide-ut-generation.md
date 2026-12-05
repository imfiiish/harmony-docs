---
title: "单元测试用例生成"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-ut-generation
fileName: ide-ut-generation
lang: cn
section: "工具 > 开发工具 > DevEco Studio（Windows/macOS版） > 使用AI智能辅助编程（不推荐）"
updated: "2026-11-28 01:32:32"
---
# 单元测试用例生成

根据选中的ArkTS方法名称，CodeGenie支持自动生成对应单元测试用例，提升测试覆盖率。

#### 使用约束

- 该功能最多支持解读30000字符以内的代码片段。
- ArkUI代码、生命周期函数、@Extend/@Styles/@Builder修饰的函数、private修饰的私有函数不支持生成单元测试用例。
- 单元测试用例生成时使用HarmonyOS Ask智能体。

#### 操作步骤

1. 点击页面右侧菜单栏CodeGenie图标，完成登录后，在ArkTS文档中，光标放置于方法名称上或框选完整的待测试方法代码块，右键选择**CodeGenie > Generate UT**，开始生成单元测试用例。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3a/v3/Z7CcoDkbRTeR4g7P16EWxw/zh-cn_image_0000002821822553.png?HW-CC-KV=V1&HW-CC-Date=20261205T121130Z&HW-CC-Expire=31536000000&HW-CC-Sign=AB52BDF64021EF8EA7C460E6D217B2A7DE85991C7320BDB5394150C9CB0D34CA)
2. 在问答对话区生成单元测试用例后，点击Code Genie问答区中![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a6/v3/17rzNU41TDSJ0z-hf38qEg/zh-cn_image_0000002793022622.png?HW-CC-KV=V1&HW-CC-Date=20261205T121130Z&HW-CC-Expire=31536000000&HW-CC-Sign=FA61BCCB124AA946F908D5905B835D804A2DE0343B148C55BD0DB7958727F0AB)可复制生成的代码，点击![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/87/v3/hFJRDVBvSIuIYdfX2zf8mg/zh-cn_image_0000002792862650.png?HW-CC-KV=V1&HW-CC-Date=20261205T121130Z&HW-CC-Expire=31536000000&HW-CC-Sign=EB1FB3B3E245E7C9A7BFF40DB0E2AF66D68358C57B1334A77597DFBB39352773)将生成的代码插入到代码文件，点击![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/af/v3/B08lqwv9RDee0ZhfMnMOzA/zh-cn_image_0000002792862654.png?HW-CC-KV=V1&HW-CC-Date=20261205T121130Z&HW-CC-Expire=31536000000&HW-CC-Sign=8ACDA9C44C0F2E3D996FD5F4C98F4DA4915B97CF0040C0A52D27E25A3757120A)弹出文件另存为框，填写文件名称后点击**OK**按钮保存。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a9/v3/LVULSLGdRHmXpGdpetd8FQ/zh-cn_image_0000002792862646.png?HW-CC-KV=V1&HW-CC-Date=20261205T121130Z&HW-CC-Expire=31536000000&HW-CC-Sign=B88FB0E027123585FDAD4CC4E7F92ABCB48036CAA4F0D1DBE5053029F8ABC468)
3. 生成的单元测试用例文件被保存在待测函数所在模块下的**ohosTest/ets/test**目录，目录结构和待测函数保持一致。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b0/v3/s7qq-en_TaCaUhHSVgD8Rg/zh-cn_image_0000002821742561.png?HW-CC-KV=V1&HW-CC-Date=20261205T121130Z&HW-CC-Expire=31536000000&HW-CC-Sign=752BAB9FB26A04D227C3074269E049D573F61190A40FE613777501C6FDE13D9C)
4. 运行单元测试用例，具体请参考[运行测试用例](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-instrument-test#section14415226122419)。
