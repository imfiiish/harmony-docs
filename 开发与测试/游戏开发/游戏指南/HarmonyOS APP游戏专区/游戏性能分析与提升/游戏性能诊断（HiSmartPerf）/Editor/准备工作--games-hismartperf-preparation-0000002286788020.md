---
title: "准备工作"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-games/games-hismartperf-preparation-0000002286788020
fileName: games-hismartperf-preparation-0000002286788020
lang: cn
section: "开发与测试 > 游戏开发 > 游戏指南 > HarmonyOS APP游戏专区 > 游戏性能分析与提升 > 游戏性能诊断（HiSmartPerf） > Editor"
updated: "2026-11-12 01:26:17"
---
# 准备工作

#### 注册开发者账号

若您还没有实名认证的华为开发者账号，请前往华为开发者联盟网站注册开发者账号并完成实名认证，详细操作请参见[账号注册认证](https://developer.huawei.com/consumer/cn/doc/doccenter-getting-started/hdc-registration-0000002723008096)。

#### （可选）创建项目和应用

若仅在本地查看测试报告，您无需创建项目和应用。若将本地报告上传至HarmonyOS 开发者中心，您需[创建项目](https://developer.huawei.com/consumer/cn/doc/app/agc-help-createproject-0000001100334664)并[在项目下添加应用](https://developer.huawei.com/consumer/cn/doc/doccenter-getting-started/agc-help-create-app-0000002247955506)。

若仅使用“游戏性能调优”服务，创建项目时请关闭“分析服务”开关。

#### 安装工具

#### Windows版

1. 下载工具至电脑后，解压缩并双击HiSmartPerf-Editor.exe文件。
2. 点击“下一步”正式进入安装过程。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/98/v3/QwJFkc4OQeWGM56ym_EKkg/zh-cn_image_0000002348453824.png?HW-CC-KV=V1&HW-CC-Date=20261205T121336Z&HW-CC-Expire=31536000000&HW-CC-Sign=D3E1CED035FADD02E1CFE4245FBE05014475AA1B1F446088CB9346ACEBCCCA97)
3. 选择HiSmartPerf-Editor工具的安装目录后，点击“下一步”。
  安装路径不能有**中文**和**空格**。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/04/v3/iWBUZU3vSTOzD6i4V_t0pg/zh-cn_image_0000002382174241.png?HW-CC-KV=V1&HW-CC-Date=20261205T121336Z&HW-CC-Expire=31536000000&HW-CC-Sign=883659D7BEED44F06F6144E9008662EDFB79F2D53560A86256CB3AA37894656C)
4. 选择用户数据的存储目录后，点击“安装”。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e0/v3/0UOKAZ_5RLiMfakX19h9vg/zh-cn_image_0000002348294044.png?HW-CC-KV=V1&HW-CC-Date=20261205T121336Z&HW-CC-Expire=31536000000&HW-CC-Sign=2AE8E00182ABB178F59497FAB1DBE1703DCB14F1C99CFBF8F5528E2268C889CA)
5. 请耐心等待安装过程，完成后点击“完成”。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7f/v3/ZUqhu3ASQqeNv65w_bFqcg/zh-cn_image_0000002382174261.png?HW-CC-KV=V1&HW-CC-Date=20261205T121336Z&HW-CC-Expire=31536000000&HW-CC-Sign=F0055323561689A5F01FF7E5E8A5165589508818DD2D0F488BF4E6B8D504D4D5)
  安装成功后会在电脑桌面出现快捷图标。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6c/v3/9BvVxRGwTnWPC_y_QJGYHA/zh-cn_image_0000002348453816.png?HW-CC-KV=V1&HW-CC-Date=20261205T121336Z&HW-CC-Expire=31536000000&HW-CC-Sign=56B737697FD5C16D0A2C8440AEAC48FAD4EC325A06F238EF9EFD75A927330711)

#### Mac版

1. 下载工具至电脑后，双击HiSmartPerf-Editor.dmg文件。
2. 将HiSmartPerf-Editor拖动到右边文件夹处。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/af/v3/w2Twu6URSaOoxhd--BYj1w/zh-cn_image_0000002348294052.png?HW-CC-KV=V1&HW-CC-Date=20261205T121336Z&HW-CC-Expire=31536000000&HW-CC-Sign=AB51D668A03F477221A0B2BE854DDA972B507B84B4290E4F1A9BC3CF1B7F3494)
3. 安装成功后会在电脑桌面出现快捷图标。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c6/v3/T6oD43Y8Q5CleRjh7u-ibA/zh-cn_image_0000002348453808.png?HW-CC-KV=V1&HW-CC-Date=20261205T121336Z&HW-CC-Expire=31536000000&HW-CC-Sign=59F08D5807C22942A1BA19F0D17E035681F8DE40D9306D46D1731757067D6FF4)
4. 首次打开会弹出如下弹框，提示无法打开，需点击“取消”后进行如下操作。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9c/v3/hHnclpP6SdimwGfxfftfMA/zh-cn_image_0000002348294068.png?HW-CC-KV=V1&HW-CC-Date=20261205T121336Z&HW-CC-Expire=31536000000&HW-CC-Sign=9C2E5916324B7DCE312776DA04AFA4A30395BD705249DB542073DA010C1B09BA)
  1. 选择“系统设置 -> 隐私与安全性”，“安全性”设置项处出现“已阻止使用HiSmartPerf-Editor，因为来自身份不明的开发者。”提示，点击“仍要打开”。
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c1/v3/W4TSLtpZT02uGsgIJYzzZQ/zh-cn_image_0000002348453836.png?HW-CC-KV=V1&HW-CC-Date=20261205T121336Z&HW-CC-Expire=31536000000&HW-CC-Sign=0A4C891FD44BF9D4547CD7DB72DB3E231E3B7603A0AD5D4EE33AE8ABBC9802B9)
  2. 输入密码，解锁。
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3/v3/iVCOnov2R_emvYehd0Xzcg/zh-cn_image_0000002348453840.png?HW-CC-KV=V1&HW-CC-Date=20261205T121336Z&HW-CC-Expire=31536000000&HW-CC-Sign=6D02B0D56C21C23C2D6FCAD09AF5C1B0AC45B637D8AA6636E4E53CA19990C5DD)
  3. 点击“打开”运行工具。
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ac/v3/IDapwJQXTt-TZ3iJ9e7-lQ/zh-cn_image_0000002348453848.png?HW-CC-KV=V1&HW-CC-Date=20261205T121336Z&HW-CC-Expire=31536000000&HW-CC-Sign=1783765986917ECBE76C5778E8FED9ED9A1707B9FD56D53957B93357118C6C8C)

#### 登录工具

1. 双击图标进入工具介绍页。点击“开始体验”前往登录页面。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/10/v3/jwqGChxERweNQWQUJ_PK4g/zh-cn_image_0000002382054525.png?HW-CC-KV=V1&HW-CC-Date=20261205T121336Z&HW-CC-Expire=31536000000&HW-CC-Sign=B2AC0A08A933895653BA6BF8C7E52CAF593D86070899F00727BEF7C32814E3A9)
2. 若工具有新版本会有升级提示，请根据提示升级版本即可。若没有版本更新提示，本步骤可跳过。
  若弹窗出现如下告警信息，建议立即升级工具版本，否则可能影响工具的使用。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/fd/v3/0lxZPSqNTiC_45g6gvVsug/zh-cn_image_0000002795488227.png?HW-CC-KV=V1&HW-CC-Date=20261205T121336Z&HW-CC-Expire=31536000000&HW-CC-Sign=81E1D73EC92FBFCCF1988A23D0B48F41E39A17FA7025A379C7D2B5AC338BCC48)
3. 使用实名认证的华为开发者账号登录。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/67/v3/856SackGRc-U3p_T_FDA7w/zh-cn_image_0000002348294040.png?HW-CC-KV=V1&HW-CC-Date=20261205T121336Z&HW-CC-Expire=31536000000&HW-CC-Sign=2C078A4825FC5AD77856FC4B43736FCE90D6FEDF090DE615270009A1AF7AF471)
4. 由于游戏性能调优工具需要联网并收集设备的性能数据，首次使用时需要在弹出的隐私声明窗口，点击“同意”才可继续使用工具。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/aa/v3/9XpY6C3hQuS9RAIErD-yjw/zh-cn_image_0000002348294064.png?HW-CC-KV=V1&HW-CC-Date=20261205T121336Z&HW-CC-Expire=31536000000&HW-CC-Sign=ED5599E117029192B22C9990AF1CD728793C97B85E90BEC1A0176495E7A906D9)

#### 连接手机设备

Kirin系列芯片手机上的采集程序若长时间连接不上测试工具，可能是GPU Counter初始化异常导致的，建议重启手机后再尝试连接。

1. 打开HiSmartPerf-Editor，并准备合适的手机设备，优先推荐适配机型。
2. 参考手机设备如何成功连接电脑连接工具和手机。
3. 工具和手机成功连接后，手机设备将会自动安装HiSmartPerf应用，且工具将会默认使用 ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f8/v3/C5oWfoJtT0SM_v6TghvAmA/zh-cn_image_0000002348453844.png?HW-CC-KV=V1&HW-CC-Date=20261205T121336Z&HW-CC-Expire=31536000000&HW-CC-Sign=FAA2B9BD4C1A389B55EACF431FCBBE19985E19E97DAD1A430B2C7325BB944822)（USB）连接方式。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ef/v3/_TVRwpUqSAyeTZvx0iNKFw/zh-cn_image_0000002780808210.png?HW-CC-KV=V1&HW-CC-Date=20261205T121336Z&HW-CC-Expire=31536000000&HW-CC-Sign=65A11ADC0012F0791D30A5D46FA1291F1801656853F74CB95ACE4ED0FD0EC4D0)
4. 若需要检测游戏功耗，工具也可以下拉切换成 ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/35/v3/2SFd0KKHRv6F0RHIAt6l9w/zh-cn_image_0000002348294060.png?HW-CC-KV=V1&HW-CC-Date=20261205T121336Z&HW-CC-Expire=31536000000&HW-CC-Sign=5F36DA982E63DDE44830BB3ED723547C7C1BF552AD97E1D648AA462D1BEDF1A9)（Wi-Fi）连接方式，且手机与电脑必须处于同一个Wi-Fi下。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d8/v3/nyYoRlnWQtSz8QO4nVNnsw/zh-cn_image_0000002810007761.png?HW-CC-KV=V1&HW-CC-Date=20261205T121336Z&HW-CC-Expire=31536000000&HW-CC-Sign=F271DCB5F6BD9D453E8BFE0BFB99A53C2AB4CE55DF2E2B9314F6FD90D62C003B)

#### 授权读取已安装应用

HarmonyOS 5.0及以上游戏需要在手机上授权允许读取已安装应用列表。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/64/v3/wY5JEM0uR5iguhoZhxX20g/zh-cn_image_0000002382174225.png?HW-CC-KV=V1&HW-CC-Date=20261205T121336Z&HW-CC-Expire=31536000000&HW-CC-Sign=0E59E0314E37A3340CFCEA0B76637BD81B4F1D958B061CFC072A297B677B323B)
