---
title: "位置模拟"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-mock-location
fileName: ide-mock-location
lang: cn
section: "工具 > 开发工具 > DevEco Studio（Windows/macOS版） > 编写与调试应用 > 应用调试"
updated: "2026-11-28 01:33:28"
---
# 位置模拟

从26.0.0版本开始，新增位置模拟能力，帮助开发者调试和测试与地理位置相关的应用功能。

#### 使用场景

- 功能测试：验证地图应用、基于位置的推荐服务、签到打卡、天气应用等功能的正确性，确保应用能准确获取和处理位置信息。
- 覆盖边界场景：无需实地前往，即可模拟应用在全球不同城市或地标的表现。例如，测试应用在东京、伦敦等地的本地化内容是否正确。
- 调试问题：复现仅在特定地理位置出现的Bug，便于快速定位和修复问题。

#### 使用约束

- 已通过USB或Wi-Fi连接设备，设备系统要求：API 26.0.0及以上版本。
- 设备需要开启开发者选项。
- 仅支持debug签名的应用，不支持应用市场上架的release签名应用。

#### 操作步骤

1. 点击菜单栏View > Tool Windows > Device File Browser，打开Device File Browser。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a6/v3/H6eoy5o1TaC5Zfpvb3UkYQ/zh-cn_image_0000002792863358.png?HW-CC-KV=V1&HW-CC-Date=20261205T121127Z&HW-CC-Expire=31536000000&HW-CC-Sign=639717EC8D4256E1B5B00227B4398CF5B668D2D6634CEC10D31C5859929A51C1)
2. 点击图示按钮，打开位置模拟窗口。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/74/v3/jDo875bkSFqNvHtOrNHNfQ/zh-cn_image_0000002792863356.png?HW-CC-KV=V1&HW-CC-Date=20261205T121127Z&HW-CC-Expire=31536000000&HW-CC-Sign=7FF43C374DC6F518A2128A0CEB9A0788699076C7FBBBF2C3A87FF8975DC69E61)
3. 设置位置信息，提供两种模式。
  - Manual：适用于模拟静态位置。手动输入此时所处位置的经度、纬度、海拔以及方位角。
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/19/v3/V-SvuxtJQ6eosObbPiSEAQ/zh-cn_image_0000002821823263.png?HW-CC-KV=V1&HW-CC-Date=20261205T121127Z&HW-CC-Expire=31536000000&HW-CC-Sign=75E25382E98BE0EE08848B8E659A806944C21FE40A4E7BDB072D1A7517453711)
  - Replay：适用于模拟移动轨迹或连续位置变化。点击Open导入本地的GPX文件，设置时间间隔后，点击Apply即可按设定的时间间隔上报GPX文件中的轨迹信息。
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3c/v3/L7rh_0BrQESPLQOOoz20VQ/zh-cn_image_0000002821743263.png?HW-CC-KV=V1&HW-CC-Date=20261205T121127Z&HW-CC-Expire=31536000000&HW-CC-Sign=8D96BF4D871B351FB962B026A2B5BB638BAD772ECF29658CADCBF043DF8025F2)
4. 如需取消位置模拟能力，将Virtual location去勾选，即可恢复使用设备的真实地理位置。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/0c/v3/cSQTFriDSe6GAOkwNtmk0A/zh-cn_image_0000002793023318.png?HW-CC-KV=V1&HW-CC-Date=20261205T121127Z&HW-CC-Expire=31536000000&HW-CC-Sign=D7776932EF8BAD1F2B5B1933D72A8A0229F6C49AE4990CCCA4EE23E98438B02A)
