---
title: "Preferences数据持久化报错15501002问题排查与解决"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/arkdata-kit-troubleshooting-0002
fileName: arkdata-kit-troubleshooting-0002
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 应用框架开发 > 本地数据和文件 > 本地数据库管理 > 故障排查"
updated: "2026-10-27 03:21:49"
---
# Preferences数据持久化报错15501002问题排查与解决

#### 问题现象

在UIAbility中onWindowStageCreate方法中调用如下代码初始化preferences实例：

```
  let options: dataPreferences.Options = {
    name: 'byStore', dataGroupId: '01'
  };
  let preferences = dataPreferences.getPreferencesSync(this.context, options);
```

运行后提示如下错误，错误码为15501002，错误信息为“The data group id is not valid”：

```
  Error message:The data group id is not valid
  Error code:15501002
  SourceCode:
  let preferences = dataPreferences.getPreferencesSync(this.context, options);
  ^
  Stacktrace:
  at onWindowStageCreate (entry/src/main/ets/entryability/EntryAbility.ets:25:27)
```

#### 定位过程

报错信息显示数据组Id无效，判断是getPreferences的传参Options里的dataGroupId不对，代码中的dataGroupId是自定义的，而不是通过应用市场申请，就会导致运行后报错。

#### 分析结论

dataGroupId必须向应用市场[申请](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/ime-kit-security#共享沙箱介绍)获取，自定义无效。上述代码中使用了自定义的dataGroupId，所以运行后代码报错。

#### 修改建议

如果业务场景中无需使用dataGroupId，可以选择不设置dataGroupId进行数据初始化，参考[用户首选项开发步骤](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/data-persistence-by-preferences#开发步骤)。
