---
title: "编辑区对话"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-edit-area-code-generation
fileName: ide-edit-area-code-generation
lang: cn
section: "工具 > 开发工具 > DevEco Studio（Windows/macOS版） > 使用AI智能辅助编程（不推荐） > 编辑区代码生成"
updated: "2026-11-28 01:32:56"
---
# 编辑区对话

CodeGenie提供Inline Edit能力，支持在ArkTS文件的编辑窗口中通过自然语言进行问答，基于上下文智能生成代码片段，提升代码可读性。

从DevEco Studio 6.0.2 Beta1开始，Inline Edit支持选择三方模型，根据指定的模型生成代码。

从DevEco Studio 6.1.0 Beta1开始，Inline Edit入口名称变更为Inline Chat。

1. 当前有以下两种方式唤醒Inline Chat对话框：
  - 若未选中代码片段，在代码编辑区域右键选择CodeGenie > Inline Chat（或使用快捷键Alt+I，macOS中为Command+I）。
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/91/v3/wkCExM_PTPif_Vpu6JTq2A/zh-cn_image_0000002821743187.png?HW-CC-KV=V1&HW-CC-Date=20261205T121130Z&HW-CC-Expire=31536000000&HW-CC-Sign=B03B33AE6D89DCF1C819FB4E1011D24A5F943317C41F1B75EFB6018C314E5709)
  - 若选中一段代码，点击Inline Chat（或使用快捷键Alt+I，macOS中为Command+I）浮框，如未出现浮框，请参考如下操作启用。
    - 从26.0.0 Beta1版本开始，如未出现浮框，可在File > Settings > CodeGenie >Inline Chat（macOS中为DevEco Studio > Preferences/Settings > CodeGenie > Inline Chat）中勾选Show inline chat floating hints启用浮窗。
    - 从DevEco Studio 6.1.0 Release版本开始，如未出现浮框，可在File > Settings > CodeGenie > Code Suggestion & Inline Chat（macOS中为DevEco Studio > Preferences/Settings > CodeGenie > Code Suggestion & Inline Chat）中勾选Show inline chat floating hints启用浮窗。
    - 从DevEco Studio 6.1.0 Beta2版本开始，如未出现浮框，可在File > Settings > CodeGenie > Code Completion & Inline Chat（macOS中为DevEco Studio > Preferences/Settings > CodeGenie > Code Completion & Inline Chat）中勾选Show Inline Chat tips启用浮窗。
    - 在DevEco Studio 6.1.0 Beta2之前版本，如未出现浮框，可在File > Settings > CodeGenie > Code Generation（macOS中为DevEco Studio > Preferences/Settings > CodeGenie > Code Generation）中取消勾选Hide Inline Chat Overlay选项。
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7a/v3/KeN8_UhZTVaGRXf7kJvwRA/zh-cn_image_0000002821743189.png?HW-CC-KV=V1&HW-CC-Date=20261205T121130Z&HW-CC-Expire=31536000000&HW-CC-Sign=281AC742DB21C18D0D140DD69A27DAEF1056109F07B7D853BBDBB7FF6C5F927C)
2. 选择在CodeGenie中已配置的三方模型，或者使用内置模型。三方模型配置具体请参考[模型（Model）配置](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-agent-model)。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f7/v3/CfJVMZfeSH2yhSLkvs96eA/zh-cn_image_0000002792863280.png?HW-CC-KV=V1&HW-CC-Date=20261205T121130Z&HW-CC-Expire=31536000000&HW-CC-Sign=CF6E01E857E19CC7344AA5B452964300663E9CCAD604ADD7A6E4EC4726931415)
3. 在对话框中输入代码功能描述，点击发送或在键盘输入回车，等待代码生成；或在对话框中输入"/"，选择不同的快捷指令，进行代码文件分析或生成分析报告等。内置模型从26.0.0 Beta1版本开始，支持使用快捷指令。
  快捷指令的具体操作如下：
  - 未选中代码片段，在对话框中输入"/"，在键盘输入回车或点击发送，对当前代码文件开始分析。点击Stop Generation，中断本轮代码生成过程。
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d0/v3/QnS1LDzZRYmJDJZY6hR7Jg/zh-cn_image_0000002792863278.png?HW-CC-KV=V1&HW-CC-Date=20261205T121130Z&HW-CC-Expire=31536000000&HW-CC-Sign=91A95CC67047E2F5D8221EB0E37B5CB5B4776E9987B772CD54F5F60A9B965FE9)
  - 选中一段代码，在对话框中输入"/"，选择Parameter Validation（参数校验）、Code Explanation（代码注释）、Code Optimization（代码优化），可输入或不输入功能描述，在键盘输入回车或点击发送后等待生成，分析报告和参数校验等结果跟模型有关。点击Stop Generation，中断本轮代码生成过程。
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6c/v3/uIY3ZFc3Q6WYOd9Y713aig/zh-cn_image_0000002821823187.png?HW-CC-KV=V1&HW-CC-Date=20261205T121130Z&HW-CC-Expire=31536000000&HW-CC-Sign=0E450886B6AB7DEE424E140537F0FA74BE26E15CE016FC4E59A0FC4F729A9E30)
4. 生成完毕将在编辑区展示本轮生成的代码内容，并通过不同颜色体现与当前代码的对比差异。
  - 绿色区域：新生成的代码内容。
  - 蓝色区域：对现有代码进行修改的内容。
  - 红色区域：删除的代码内容。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e0/v3/Yf3gzzEmSzeQvVhqiQ1q4g/zh-cn_image_0000002821823191.png?HW-CC-KV=V1&HW-CC-Date=20261205T121130Z&HW-CC-Expire=31536000000&HW-CC-Sign=B83855244F4A98E436EB3082D378321E86BA394E5647300F35FB42437C553B34)
  - 点击Inline Chat对话框中Accept All（或使用快捷键Alt+Enter），接受当前生成的全部内容；
  - 点击Inline Chat对话框中![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/fb/v3/F2iPC_jHTgS_AoykDUOlvw/zh-cn_image_0000002821743191.png?HW-CC-KV=V1&HW-CC-Date=20261205T121130Z&HW-CC-Expire=31536000000&HW-CC-Sign=38FFCA2EBEB0E8422842EE22036CBA0A93FD09855E6B3773EAF9BE7A2256B5FD)刷新按钮/Regenerate，将根据当前描述重新生成代码片段；
  - 点击编辑区中Accept（或使用快捷键Shift+Ctrl+Y，macOS上为Shift+Command+Y），分段逐一接受并保留生成内容；
  - 点击编辑区中Reject（或使用快捷键Shift+Ctrl+N，macOS上为Shift+Command+N），分段逐一拒绝并删除当前生成内容；
  - 点击Further Edit（或使用快捷键Ctrl+K，macOS上为Command+K），重新进行输入，开始新一轮问答。
