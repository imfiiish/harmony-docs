---
title: "华为账号登录页面中，匿名手机号下方未展示'华为账号绑定号码'文本"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-common-account-26
fileName: faqs-common-account-26
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 元服务开发 > 产品 > 常见账号问题"
updated: "2026-10-27 03:14:32"
---
# 华为账号登录页面中，匿名手机号下方未展示"华为账号绑定号码"文本

#### 问题现象

在华为账号登录页面中使用华为账号登录时，匿名手机号下方理应展示"华为账号绑定号码"，但是未展示"华为账号绑定号码"，与预期不符。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5e/v3/QpUYbJVoTzy2-ntkyHQ6RA/zh-cn_image_0000002658797705.png?HW-CC-KV=V1&HW-CC-Date=20261205T121451Z&HW-CC-Expire=31536000000&HW-CC-Sign=1AF99347D45BF481CE420D42B40F9CA087FE37F7349F9DA8C6349F859D923C28)

#### 背景知识

根据[使用规范](https://developer.huawei.com/consumer/cn/doc/doccenter-ux-design/id-0000001880001344#section149881932316)，调用【华为账号一键登录】按钮时，页面必须包含以下【必选】项。

- 用户匿名手机号：由开发者传入，从华为账号中获取的匿名化手机号。
- “华为账号绑定号码”：由开发者传入，字串固定，不可更改。
- 隐私与用户协议：必须展示《华为账号用户认证协议》，可选择展示其他协议，需支持用户查看详情。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/39/v3/75s6vKW4Q36OYuLcTKnyaw/zh-cn_image_0000002628558340.png?HW-CC-KV=V1&HW-CC-Date=20261205T121451Z&HW-CC-Expire=31536000000&HW-CC-Sign=69E32E3A4CD0D5D7E9BAECD8B19958A4EDB12C707C9BE3825A38A33DD039005D)

#### 问题定位

查看【华为账号登录】页面的布局设置，发现匿名手机号下方未配置"华为账号绑定号码"文本显示。

```
Column() {
  // 展示用户匿名手机号
  Text(this.quickLoginAnonymousPhone)
    .fontSize(36)
    .fontColor($r('sys.color.ohos_id_color_text_primary'))
    .fontFamily($r('sys.string.ohos_id_text_font_family_medium'))
    .fontWeight(FontWeight.Bold)
    .lineHeight(48)
    .textAlign(TextAlign.Center)
    .maxLines(1)
    .constraintSize({ maxWidth: '100%', minHeight: 48 })
}
.margin({
  top: 64
})

// 未展示【华为账号登录】按钮
```

#### 分析结论

在【华为账号登录】页面中，匿名手机号下方缺少"华为账号绑定号码"文本展示配置。

#### 修改建议

匿名手机号下方设置展示"华为账号绑定号码"文本，详细请参考[华为账号一键登录（获取手机号和UnionID/OpenID）](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/account-phone-unionid-login)。
