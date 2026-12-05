---
title: "开通推送服务与接入准备"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/push-config-setting
fileName: push-config-setting
lang: cn
section: "指南与API参考 > 指南 > 应用服务 > Push Kit（推送服务） > 开发准备"
updated: "2026-11-30 07:07:41"
---
# 开通推送服务与接入准备

在开通和接入推送服务前，请先参考“[应用开发准备](https://developer.huawei.com/consumer/cn/doc/harmonyos-guides/application-dev-overview)”创建项目和应用工程。

从HarmonyOS NEXT Developer Beta2起，开发者接入推送服务无需配置公钥指纹和Client ID。

#### 开通步骤

在开发调试或发布使用推送服务能力的应用前，需在[AppGallery Connect](https://developer.huawei.com/consumer/cn/service/josp/agc/index.html)为项目开通推送服务。

1. 登录[AppGallery Connect](https://developer.huawei.com/consumer/cn/service/josp/agc/index.html)网站，选择“开发与服务”。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b8/v3/eGlEncmhTXeAkh6gRsB9ZA/zh-cn_image_0000002798152870.png?HW-CC-KV=V1&HW-CC-Date=20261205T121212Z&HW-CC-Expire=31536000000&HW-CC-Sign=40FA42976C1563C9E9058E7E625778BF04DD01965DE00823D4EFDAFB56420759)
2. 在项目列表中找到目标项目，在项目下的应用列表中选择需要配置推送服务参数的应用。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f/v3/w2iq0P9DR-e0Ui77SwJOSQ/zh-cn_image_0000002797992942.png?HW-CC-KV=V1&HW-CC-Date=20261205T121212Z&HW-CC-Expire=31536000000&HW-CC-Sign=2BCF6D1BF3C37C2E12A9533F9F1FDD4BDFEEED07FB6D396309FB50221E1DB3C0)
3. 在左侧导航栏选择“增长 > 推送服务”，点击“立即开通”，在弹出的提示框中点击“确定”。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/81/v3/J6WZfHRuTLWj86C1XeN8BA/zh-cn_image_0000002826632809.png?HW-CC-KV=V1&HW-CC-Date=20261205T121212Z&HW-CC-Expire=31536000000&HW-CC-Sign=9191680CA038B328D1379EE37478C4F84D27599DE35923D8FD96610879846FCF)
  推送服务权益为项目级。如果项目中已有其他应用开通过推送服务，则添加新应用时无需再次开通。
4. 若项目当前未配置数据处理位置，系统会弹出提示，在提示框中点击“确定”，然后在弹出的窗口中完成数据处理位置的设置，最后点击“确定”。
  后续需要重新设置或更新，可以参见[设置数据处理位置](#可选设置数据处理位置)。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e2/v3/cZ1bDiL_Sge7AktGomTlxA/zh-cn_image_0000002826512867.png?HW-CC-KV=V1&HW-CC-Date=20261205T121212Z&HW-CC-Expire=31536000000&HW-CC-Sign=89FA1DE4BA73236E92B1AAF888FFE3DCDCB687140F2EC5ABD40308A26B6EAB8F)
  - 对于Wearable设备，推送服务支持的国家/地区请参见支持的国家/地区，可根据应用的服务范围设定数据处理位置。
  - 对于其他设备，推送服务仅支持中国境内（香港特别行政区、澳门特别行政区、中国台湾除外），数据处理位置固定为中国。

完成以上步骤后，即为项目开通了推送服务。后续可在“项目设置 > 开放能力管理”查看**推送服务**，通过“增长 > 推送服务”设置通知、查阅报告或修改配置。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4b/v3/-9BVCnD5SDeET8XejsukYg/zh-cn_image_0000002798152872.png?HW-CC-KV=V1&HW-CC-Date=20261205T121212Z&HW-CC-Expire=31536000000&HW-CC-Sign=7D263498A75B1BB43ABC61029C3D66ADD9E919481EBFEF0D45223A324D8880E9)

#### 开发调试

开发调试前，需完成密钥和证书请求文件生成、调试证书和Profile申请、设备注册及签名配置。从DevEco Studio 6.0.0 Beta5起，可通过更高效的[自动签名](#自动签名推荐)方案完成以上配置，而之前版本还是需要通过使用[手动签名](#手动签名)方式完成。

#### 自动签名（推荐）

[自动签名](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-signing#section18815157237)仅用于开发调试阶段，为开发者提供快速上手的调试测试方案，适用于绝大多数场景。复杂调试场景或应用发布请使用[手动签名](#手动签名)。

1. 在DevEco Studio中打开项目，点击右上角**项目结构**，在“签名配置”页签中登录已注册待开发项目的[AppGallery Connect](https://developer.huawei.com/consumer/cn/service/josp/agc/index.html)账号。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/64/v3/RYzcIQRrToaldZEQ6UW-xg/zh-cn_image_0000002797992944.png?HW-CC-KV=V1&HW-CC-Date=20261205T121212Z&HW-CC-Expire=31536000000&HW-CC-Sign=BFF26A49C12ED5530CDD099EBC3330E29BD6D7304FE0765A7FF5FF56C11E915E)
  登录成功后界面如下。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/15/v3/bpfzf3HXQ62CAlngfpkEyQ/zh-cn_image_0000002826632811.png?HW-CC-KV=V1&HW-CC-Date=20261205T121212Z&HW-CC-Expire=31536000000&HW-CC-Sign=7DB38CDA1AD0E1E47C5805ABF606C7BA7720586B5B0B55113F3E9C083B03EBF4)
2. 勾选**自动生成签名文件**和**关联已注册应用**（确保包名与项目中的应用包名一致）。
3. 滚动至页面底部，点击**开通开放能力**。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/30/v3/U4JOg-dBTeaFnPGOzC3AVg/zh-cn_image_0000002826512869.png?HW-CC-KV=V1&HW-CC-Date=20261205T121212Z&HW-CC-Expire=31536000000&HW-CC-Sign=60AEE14260ED7DFA6D19F3765C01DD6C2F73BB7FB36099F5502238FD069CE551)
  在**能力管理**页面勾选**Push Kit**并确认。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/20/v3/jyrISXP4Q4mQJlQu4uGDqw/zh-cn_image_0000002798152874.png?HW-CC-KV=V1&HW-CC-Date=20261205T121212Z&HW-CC-Expire=31536000000&HW-CC-Sign=06207F5A2696B0283BC2948B7494B3502FD531BA45F46FCEC359F1D04B954D83)

至此，即可在DevEco Studio中开始调试客户端代码。

#### 手动签名

在[自动签名适用限制](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-signing#section54361623194519)场景下或涉及[应用发布](#应用发布)时，请使用[手动签名](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-signing#section297715173233)。

1. 在AppGallery Connect官网上申请调试证书。
2. 在AppGallery Connect官网上注册调试设备。
3. 确保已按开通步骤开通推送服务。
4. 在AppGallery Connect官网上申请调试Profile文件。
5. 在DevEco Studio中配置签名信息。

详细步骤请参见[手动签名](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-signing#section297715173233)。

#### 应用发布

应用发布前，需完成发布签名的配置。先确保已按[开通步骤](#开通步骤)开通推送服务，然后重新[申请发布Profile文件](https://developer.huawei.com/consumer/cn/doc/doccenter-getting-started/agc-help-release-profile-0000002248341090)并完成[手动签名](#手动签名)。详情请参见[配置签名信息](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-publish-app#section945904791115)。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/34/v3/17UFBnDySfSWiqKw0_kx2g/zh-cn_image_0000002798152872.png?HW-CC-KV=V1&HW-CC-Date=20261205T121212Z&HW-CC-Expire=31536000000&HW-CC-Sign=E8F5992932FC532CB59A86FA4471D1EEF8C1AB08AFC0A13D499BCE0FCDDF7B2D)

#### 申请推送场景化消息权益

推送服务支持多种场景化消息类型，其中部分场景化消息类型需要申请特殊权益才能正常发送，具体包括：通知消息自分类权益、推送语音播报消息权益和推送应用内通话消息权益。各权益申请方法详见[申请推送场景化消息权益](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/push-apply-right)。

未申请通知消息自分类权益时，**Push Kit默认将通知消息分类为资讯营销类消息**。资讯营销类消息每天可发送消息数量根据应用类型分为**2条**或**5条**。若发送通知消息被频控，请尝试发送测试消息或申请自分类权益。

#### （可选）配置消息回执

开发者可借助[消息回执](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/push-msg-receipt)获取消息下达端侧后的状态，定位问题等。通过“增长 > 推送服务 > 配置”，在“配置”页签开通或关闭项目级和应用级的[消息回执](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/push-msg-receipt)。

- 若项目级的消息回执权益开通，应用级的消息回执权益未开通，则该应用消息回执权益取项目级的。
- 若项目级的消息回执权益开通，应用级的消息回执权益开通，则该应用消息回执权益取应用级的。

#### （可选）设置数据处理位置

在[开通推送服务](#开通步骤)时会第一次设置数据处理位置，后续开发者可以在“项目设置 > 数据处理位置”页面重新设置或更新数据处理位置。

如果设置的数据处理位置与服务器位置不一致，或者与应用所服务的用户所在地不一致，都可能导致推送消息无法下发。

1. 登录[AppGallery Connect](https://developer.huawei.com/consumer/cn/service/josp/agc/index.html)，选择“开发与服务”，在项目列表中选择对应的项目，左侧导航栏选择“项目设置”。
2. 在项目列表中点击需要设置数据处理位置的项目。
3. 进入“项目设置 > 数据处理位置”页面，点击“管理”。
4. 按需设置数据处理位置。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a0/v3/FpcUp90CQsqaoBqBIF_UXw/zh-cn_image_0000002797992946.png?HW-CC-KV=V1&HW-CC-Date=20261205T121212Z&HW-CC-Expire=31536000000&HW-CC-Sign=E64F0976D3629A01E5123277A5A850D3AD3A6A9CE5895E90428CF57876ABD4D9)
5. 设置完成后，点击“保存”。
