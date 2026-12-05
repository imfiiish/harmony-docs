---
title: "技能（Skills）配置"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-skills
fileName: ide-skills
lang: cn
section: "工具 > 开发工具 > DevEco Studio（Windows/macOS版） > 使用AI智能辅助编程（不推荐） > 自定义智能体配置"
updated: "2026-11-28 01:33:25"
---
# 技能（Skills）配置

#### 功能介绍

在日常工作中，我们经常需要处理重复性任务，如调整文档结构、撰写周报告等，每次都需要输入格式要求、偏好、操作流程，这种模式不仅耗时，也容易遗漏关键细节。Skills是一份标准化的教程，会指导CodeGenie面对任务时如何思考、遵循什么步骤、输出什么格式、注意事项是什么。开发者只需要定义一次，CodeGenie便能在后续的每次对话中自动识别并应用，实现“一次定义，长期稳定复用”效果。

Skills实际是一个包含SKILL.md文件（区分大小写）的文件夹，在SKILL.md文件中以自然语言描述技能的名称、触发条件和执行步骤，让开发者能快速定义自动化工作流。SKILL.md文件写作时，严格遵循业界YAML Frontmatter（元数据） + Markdown Body（正文） 的统一规范，以及要确保内容结构清晰、触发词准确、没有错误处理，提升Skills可维护性和可复用性，使Agent能够稳定执行。

从DevEco Studio 6.1.0 Release（6.1.0.830）版本开始，CodeGenie支持导入Global Skills（全局技能）和Project Skills（项目技能）两种。其中，Global Skills支持当前用户在本地所有项目中使用，不可跨设备同步；Project Skills适用于当前项目。开发者根据业务需要导入对应的Skills。

#### 使用约束

- 当前自定义Agent和HarmonyOS Act智能体支持使用Skills。
- SKILL.md中name的要求：长度不超过64个字符，由小写字母，数字、中划线组成，不能以-开头或结尾，不能包含连续的-，与所在文件夹命名一致。
- SKILL.md中description的要求：长度不超过1024个字符。
- SKILL.md中正文指令的要求：长度不超过32768个字符。
- SKILL.md所在文件夹的要求：大小不超过100MB。

#### 操作步骤

1. 点击界面右上方![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2e/v3/F-mICe5hR4KizqY_xsoaEQ/zh-cn_image_0000002792863570.png?HW-CC-KV=V1&HW-CC-Date=20261205T121130Z&HW-CC-Expire=31536000000&HW-CC-Sign=0CB342E72D5D2C307E5B8C073B693C8BDA39104E0DFD69F27E4463A9672BFA96)按钮，或者点击界面右上方**Settings**![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/13/v3/_8LV5NdkQN2FfN7GW03PVg/zh-cn_image_0000002821743467.png?HW-CC-KV=V1&HW-CC-Date=20261205T121130Z&HW-CC-Expire=31536000000&HW-CC-Sign=D23325C188FAF49B78660366C59A218E00311ECECD894224077843B0F357928A)按钮，选择**Skills**，进入配置页面。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/40/v3/0SYy5lz1ScW4-q8ozjPJtQ/zh-cn_image_0000002821823483.png?HW-CC-KV=V1&HW-CC-Date=20261205T121130Z&HW-CC-Expire=31536000000&HW-CC-Sign=07CDC3265E12EF8EDC97528D3ACCC00866A002170331DC6B0CC8C13BEA0D0BFA)
2. 在**Global Skills**或**Project Skills**下，首次导入时，点击**Import**导入技能文件；若已存在技能文件，点击![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f5/v3/vEFfJsSCTY-7hDAogYVCrg/zh-cn_image_0000002792863562.png?HW-CC-KV=V1&HW-CC-Date=20261205T121130Z&HW-CC-Expire=31536000000&HW-CC-Sign=67A0023D844CE18C4EB534E7B8B1EFB1EC833FE65E2C52A8BE21AB3E9E0C493E)按钮进行导入。
  - 若选择的文件夹中存在SKILL.md，则作为单个skill导入。
  - 若选择的文件夹中不存在SKILL.md，则遍历下一级文件夹，检查下一级文件夹中是否包含SKILL.md，遍历到的SKILL.md将作为skill导入。若下一级文件夹遍历出多个SKILL.md，将批量导入。仅支持遍历所选择文件夹的下一级，不支持更深层级的遍历。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/be/v3/FwmcvDBCR0e6SFtxVre2HA/zh-cn_image_0000002821743479.png?HW-CC-KV=V1&HW-CC-Date=20261205T121130Z&HW-CC-Expire=31536000000&HW-CC-Sign=79345A39B10C348F85643A4B7BD17F62811FF7BC6D99BBF6D716BFCD40F57EE1)
3. 在**Global Skills**和**Project Skills**列表中，显示已导入的技能信息，包括技能名称（如openharmony-build）、描述信息、启用状态。同时，将鼠标悬浮在技能信息上会显示编辑和删除的操作按钮，点击![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d3/v3/qd_RZfmGRnysW9WvpGAI6g/zh-cn_image_0000002821823477.png?HW-CC-KV=V1&HW-CC-Date=20261205T121130Z&HW-CC-Expire=31536000000&HW-CC-Sign=2467F8FF16DB81925261F776D9E7FF0B5EDCFDA5680318B3F9ED6D4118CFEF4B)可在代码编辑区打开SKILL.md文件。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2/v3/oE6Uop4TS0ul80OfvRLECw/zh-cn_image_0000002793023528.png?HW-CC-KV=V1&HW-CC-Date=20261205T121130Z&HW-CC-Expire=31536000000&HW-CC-Sign=38649BB18A523DABBA7162A34D98221292D246A7DCE06E1385CA1CA4F7F43F45)
4. 返回CodeGenie对话框调用Skills，在对话框输入时需要带有技能的name（如openharmony-build）。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/35/v3/r0EPSmu_TFu6XFuhNU8NPg/zh-cn_image_0000002821743471.png?HW-CC-KV=V1&HW-CC-Date=20261205T121130Z&HW-CC-Expire=31536000000&HW-CC-Sign=5B10FB42473955D9D8B6354AD95DE60F97C5B3935E07C46A3A40BDD6606217FE)
