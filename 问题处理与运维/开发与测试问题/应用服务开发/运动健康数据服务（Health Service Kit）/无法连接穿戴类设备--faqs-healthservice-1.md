---
title: "无法连接穿戴类设备"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-healthservice-1
fileName: faqs-healthservice-1
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 应用服务开发 > 运动健康数据服务（Health Service Kit）"
updated: "2026-10-27 03:02:20"
---
# 无法连接穿戴类设备

#### 问题现象

用户在使用应用时，无法正常连接智能手表/手环等穿戴设备。

#### 背景知识

穿戴服务错误码：[1008500006](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/errorcode-wearengine#section1008500006-用户未同意隐私授权)用户未同意隐私授权。

用户在设备上首次使用运动健康服务时，需要用户同意运动健康服务隐私协议，当前隐私授权依赖运动健康App，需引导用户打开运动健康App并完成隐私授权。

#### 问题定位

复现问题后，在日志中查找关键字CheckOrRequestPermission fail。

```
E  CheckOrRequestPermission fail, error code:1608580086, message:User privacy is not agreed.
```

#### 分析结论

错误信息“User privacy is not agreed”说明用户未同意运动健康隐私授权，导致无法连接到穿戴设备。

#### 修改建议

1. 在module.json5文件中增加querySchemes字段，并在列表中配置"huaweischeme"。
  "huaweischeme"为需要跳转到的运动健康App首页的scheme。
  具体写法参考module.json5[配置文件标签](https://developer.huawei.com/consumer/cn/doc/doccenter-getting-started/module-configuration-file#配置文件标签)中querySchemes属性介绍。
2. 调用bundleManager.canOpenLink判断运动健康App是否安装。
  - 已安装则调用openLink接口拉起运动健康App；
  - 未安装则拉起应用详情页展示接口，引导用户下载运动健康App。
    ```
    import { bundleManager } from '@kit.AbilityKit';
    import { common } from '@kit.AbilityKit';
    import { hilog } from '@kit.PerformanceAnalysisKit';
    
    @Entry
    @Component
    struct Demo {
      build() {
        Button('拉起运动健康')
          .onClick(async () => {
            try {
              const result = bundleManager.canOpenLink('huaweischeme://healthapp/home/main');
              const ctx = this.getUIContext().getHostContext() as common.UIAbilityContext;
              if (result) {
                await ctx.openLink('huaweischeme://healthapp/home/main');
              } else {
                await ctx.startAbility({
                  bundleName: 'com.huawei.appmarket',
                  abilityName: 'com.huawei.appmarket.detail',
                  parameters: { 'appId': 'com.huawei.hmos.health' }
                });
              }
            } catch (err) {
              hilog.error(0x0000, 'testTag', JSON.stringify(err));
            }
          });
      }
    }
    ```
