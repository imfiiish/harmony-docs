---
title: "申请全网态服务上线"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-operations/agc-help-apply-formalstate-service-launch-0000002410652629
fileName: agc-help-apply-formalstate-service-launch-0000002410652629
lang: cn
section: "上架分发与运营 > 运营 > 运营应用 > 产品运营 > 近场服务 > POI接入小艺建议场景 > 创建全网态服务"
updated: "2026-10-09 13:46:27"
---
# 申请全网态服务上线

在申请全网态服务上线之前，请确保真机测试已满足[小艺建议出卡的验收要求](https://developer.huawei.com/consumer/cn/doc/doccenter-operations/agc-help-xiaoyi-requirements-for-card-out-0000002430663182)，以避免申请后被审核驳回。

1. 服务配置完成后，点击页面顶端的“提交”。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/76/v3/6UWPdJz5QdCC5spz4rLlCg/zh-cn_image_0000002719089206.png?HW-CC-KV=V1&HW-CC-Date=20261205T121354Z&HW-CC-Expire=31536000000&HW-CC-Sign=FACC48C1734DC6D2E0FB243974548947B66ADCCBD5D135D40DCCDAD343ABD598)
2. 返回服务列表，全网态服务状态变更为“审核中”，华为运营人员会及时处理审核，并邮件通知您审核结果。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/af/v3/kn8FxJd7Ti-P5RPX7AAM1w/zh-cn_image_0000002748529111.png?HW-CC-KV=V1&HW-CC-Date=20261205T121354Z&HW-CC-Expire=31536000000&HW-CC-Sign=CB09E79CE4FF27D7587083D2EB19FC6D87C65473D28A4ED13C6E397137C8A64B)
3. （可选）如果全网态服务上线后，小艺建议不出卡，请按下述步骤进行排查。
  全网态服务审核通过后，需要隔天生效，生效后手机端才能接收到小艺建议推荐的卡片内容。
  1. 将手机的“意图框架调试”开关关闭。操作路径：设置 - 系统 - 开发者选项 - 意图框架调试，关闭“意图框架调试”开关。
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/42/v3/BeV-FVs_T1OPjBqrgBf7XA/zh-cn_image_0000002718929288.png?HW-CC-KV=V1&HW-CC-Date=20261205T121354Z&HW-CC-Expire=31536000000&HW-CC-Sign=A5236630841D647FADFC47A8CA01B2A5061623BD1C9B9F8B61FD6F05C01A8B66)
  2. 手机插入SIM卡。
  3. 手机登录华为账号。
  4. 打开系统位置权限。
  5. 打开小艺App的“个性化推荐”开关。
    操作路径：小艺App - 点击右上角头像 - 设置 - 个性化推荐 - “个性化推荐”开关。
  6. 打开小艺App的“基于位置信息提供服务”开关。
    操作路径：小艺App - 点击右上角头像 - 设置 - 其他 - “基于位置信息提供服务”开关。
  7. 手机进入POI的200米感应范围内。
  8. 小艺建议加桌卡片尺寸只能是2*2、4*4，不能是2*4。
  排除上述原因后，如果小艺建议仍未出卡或出卡内容不符合预期，请参考[小艺建议出卡问题的反馈方法](https://developer.huawei.com/consumer/cn/doc/doccenter-operations/agc-help-feedback-method-for-non-card-issue-0000002445351893)进行反馈。
