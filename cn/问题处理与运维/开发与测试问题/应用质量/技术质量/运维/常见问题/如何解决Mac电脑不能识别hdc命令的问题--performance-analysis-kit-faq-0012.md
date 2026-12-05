---
title: "如何解决Mac电脑不能识别hdc命令的问题"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/performance-analysis-kit-faq-0012
fileName: performance-analysis-kit-faq-0012
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 应用质量 > 技术质量 > 运维 > 常见问题"
updated: "2026-10-27 03:20:13"
---
# 如何解决Mac电脑不能识别hdc命令的问题

**Q：如何解决Mac电脑不能识别hdc命令的问题？**

A

：解决方法如下：

1. 环境变量因素的解决方法参考如下：
  1. 点击屏幕左上角的苹果图标，转到系统设置中的“用户与群组”。
  2. 按住Ctrl键，点击左侧窗格中的用户账户名称，然后选择“高级选项”。
  3. 点击“Login Shell”下拉框，然后选择“/bin/bash”以将Bash作为默认shell。
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/28/v3/Btamwm3OStmtCavru4pNxQ/zh-cn_image_0000002801603103.png?HW-CC-KV=V1&HW-CC-Date=20261205T121408Z&HW-CC-Expire=31536000000&HW-CC-Sign=08700E37DDA34EE6588DBDC3F95A509F3A9E651E6E937046E583EC4279ABB9FE)
2. 非环境变量因素的解决方法参见：
  1. 打开终端，输入 cd ~。
  2. 使用 sudo vim .bash_profile 命令编辑文件。
  3. 在文档底部输入：
    export PATH=${PATH}:Sdk/default/base/toolchains
    按下Esc键退出，然后在下方输入:wq保存并退出。
  4. 运行 source .bash_profile 命令以加载环境变量。
  5. 输入 hdc -v，显示版本信息即表示可用。

参考链接：[常见问题](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/hdc#常见问题)。
