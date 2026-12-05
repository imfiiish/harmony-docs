---
title: "导入上架检测报告进行诊断"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-release-check-report
fileName: ide-release-check-report
lang: cn
section: "工具 > 开发工具 > DevEco Studio（Windows/macOS版） > 编写与调试应用 > 开发自测试 > 应用与元服务体检"
updated: "2026-11-28 01:34:00"
---
# 导入上架检测报告进行诊断

应用在AppGallery申请上架会对UX、稳定性、功耗、性能和兼容性等专项进行审核。从26.0.0版本开始，AppAnalyzer支持导入上架审核不通过的报告并进行诊断分析，帮助定位可能的故障原因并生成体检报告。

#### 使用约束

- AppAnalyzer支持导入UX、功耗、性能专项报告进行诊断分析。
- AppAnalyzer仅支持对手机的报告进行诊断分析。

#### 操作步骤

1. 点击菜单栏Tools > AppAnalyzer，打开AppAnalyzer页面，点击底部History打开历史报告页面，点击右上角的Import > Release Check Report。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a0/v3/SbQh9xXiSZCAoSn_atASVA/zh-cn_image_0000002793022900.png?HW-CC-KV=V1&HW-CC-Date=20261205T121128Z&HW-CC-Expire=31536000000&HW-CC-Sign=54879CF20788A5FF46FEB654568D16E9FDEA28664D07D884FB5951B70FA5EE66)
2. 确认需要导入的上架检测报告，点击Import。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f2/v3/K_pl54DiS5mX1uIysw09aQ/zh-cn_image_0000002821822839.png?HW-CC-KV=V1&HW-CC-Date=20261205T121128Z&HW-CC-Expire=31536000000&HW-CC-Sign=A673F89F26DDBD6F4D7758ED8BC60FB2B72DDBE43FF3965C96FD901DA1C7C241)
3. 根据界面提示，确保即将导入的上架报告满足相关要求。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a6/v3/oHo_T8-KTz2JDdtC_mPEfQ/zh-cn_image_0000002821822845.png?HW-CC-KV=V1&HW-CC-Date=20261205T121128Z&HW-CC-Expire=31536000000&HW-CC-Sign=32EEE98F42E3DC02AB77111DC35BB1725B7D97ED02556752984BDB671715DE2D)
  选择是否授权AppAnalyzer获取应用上架驳回问题关联的hiperf数据，用于诊断问题的可能故障原因。在**AppAnalyzer**首页，点击底部**Settings**也支持进行堆栈授权**。**
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/17/v3/UajVHQkEQ_qyfbDAAubY5w/zh-cn_image_0000002821822849.png?HW-CC-KV=V1&HW-CC-Date=20261205T121128Z&HW-CC-Expire=31536000000&HW-CC-Sign=8E422204B8F561667C0F7C9449F9A79D8D1EFA7552CDF5E96658F556BD5A8B3E)
4. 诊断完成后，会提示生成的体检报告的数量，请在当前的历史报告页面中查看对应的报告。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d9/v3/_aA8rJC5SLyg3Aj4oKpr8Q/zh-cn_image_0000002792862932.png?HW-CC-KV=V1&HW-CC-Date=20261205T121128Z&HW-CC-Expire=31536000000&HW-CC-Sign=CC33B0FDF6F89426F77559C2884F62F6E5899A77FF559E478729A57143606214)
5. 查看体检报告。
  - 源文件、调优文件（包含trace文件和调用栈文件）或snapshot文件、时间戳等：点击源文件可跳转到问题源码，点击调优文件或snapshot文件支持直接拉起性能分析工具Profiler并导入性能检测的问题数据进行调优分析，点击时间戳可以打开Profiler并定位到问题发生的时间范围。
  - 分析文档：点击链接可跳转至官网文档，参考文档对检测出来的问题进行分析。
  - 优化建议：针对可能的故障原因，给出对应的最佳实践，点击链接可跳转至官网文档。
  如果在体检中遇到问题，可点击报告右上角的**User Feedback**向我们反馈。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c1/v3/mACCReZQRNuvEvaU01sjHQ/zh-cn_image_0000002821742837.png?HW-CC-KV=V1&HW-CC-Date=20261205T121128Z&HW-CC-Expire=31536000000&HW-CC-Sign=0AFC40FBDE36AF352C3D8153EA061435A706D67B9164C3BF0CD5B8B9330DD80C)
