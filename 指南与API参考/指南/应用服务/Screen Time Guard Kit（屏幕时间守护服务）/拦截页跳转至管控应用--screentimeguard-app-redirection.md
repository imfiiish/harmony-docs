---
title: "拦截页跳转至管控应用"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/screentimeguard-app-redirection
fileName: screentimeguard-app-redirection
lang: cn
section: "指南与API参考 > 指南 > 应用服务 > Screen Time Guard Kit（屏幕时间守护服务）"
updated: "2026-11-30 07:06:47"
---
# 拦截页跳转至管控应用

#### 场景介绍

Screen Time Guard Kit支持用户通过被管控应用拦截页跳转至当前管控应用，管理当前的管控策略。从26.0.0版本开始，Screen Time Guard Kit新增支持跳转时want参数携带当前管控策略相关信息。

#### 用户体验设计

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/84/v3/IfG5Xi6oSsOEGr20riURuQ/zh-cn_image_0000002826632879.png?HW-CC-KV=V1&HW-CC-Date=20261205T121214Z&HW-CC-Expire=31536000000&HW-CC-Sign=02269910BB69A53916C0E3C7761DECF046C4CFE3982B3959A864C039A95CC1C3)

#### 业务流程

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/94/v3/3FK0yTSmSDGVX0w98nsBiQ/zh-cn_image_0000002797993016.png?HW-CC-KV=V1&HW-CC-Date=20261205T121214Z&HW-CC-Expire=31536000000&HW-CC-Sign=45F0C6B0DEA4561056A5E6F099848D4464F037F24B8417819C1932D3BE75003C)

流程说明：

1. 应用的某一管控规则生效，导致被管控应用不可用时，用户点击被管控应用，健康使用设备会拉起该应用的拦截页面。
2. 用户点击拦截页面下方跳转按钮，健康使用设备查询被管控应用的token和对被管控应用生效的规则，将规则相关信息写入want自定义参数中。
3. 健康使用设备调用[startAbility](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-inner-application-uiabilitycontext#startability)接口拉起管控应用，传递的want参数携带当前管控规则相关信息。
4. 应用可以在入口Ability的[onCreate](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-app-ability-uiability#oncreate)和[onNewWant](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-app-ability-uiability#onnewwant)回调中接收并解析want参数，获取被管控应用的token、正在生效的管控规则名称等信息。

#### 参数说明

want自定义参数如下表所示：

| 参数名 | 类型 | 描述 |
| --- | --- | --- |
| token | string | 被管控应用的token。 |
| strategyNames | string[] | 当前对被管控应用生效的策略名称。 若有多个时间守护策略对该应用进行管控，则返回对应的策略名称数组。 |
| isSetAppsRestriction | boolean | 正在生效的规则是否包含[应用访问限制](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/screentimeguard-set-apps-restriction)。 true: 正在生效的规则包含应用访问限制，应用访问限制规则名称不会体现在strategyNames参数中。 false: 正在生效的规则不包含应用访问限制。 |

#### 开发前提

拦截页跳转至管控应用并携带管控规则相关信息需要申请用户授权，请先参考[请求用户授权](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/screentimeguard-request-user-auth)章节完成用户授权。

#### 拦截页跳转至管控应用并携带管控规则相关信息

1. 导入相关模块。
  ```
  import { UIAbility, Want } from '@kit.AbilityKit';
  import { hilog } from '@kit.PerformanceAnalysisKit';
  ```
2. 在onCreate和onNewWant回调中接收并解析want参数，获取当前管控规则相关信息。
  ```
  export default class EntryAbility extends UIAbility {
  
    // 当UIAbility实例创建完成时，系统会触发该回调
    onCreate(want: Want): void {
      hilog.info(0x0000, 'GuardService', 'onCreate');
      let token: string = want.parameters?.['token'] as string;
      if (token !== undefined) {
        hilog.info(0x0000, 'GuardService', `Token: ${token}`);
      }
      let strategyNames: string[] = want.parameters?.['strategyNames'] as string[];
      if (strategyNames !== undefined) {
        hilog.info(0x0000, 'GuardService', `StrategyNames: ${strategyNames}`);
      }
      let isSetAppsRestriction: boolean = want.parameters?.['isSetAppsRestriction'] as boolean;
      if (isSetAppsRestriction !== undefined) {
        hilog.info(0x0000, 'GuardService', `IsSetAppsRestriction: ${isSetAppsRestriction}`);
      }
    }
  
    // ...
  
    // 当已经启动的UIAbility实例再次被拉起时，系统会触发该回调
    onNewWant(want: Want): void {
      hilog.info(0x0000, 'GuardService', 'onNewWant');
      let token: string = want.parameters?.['token'] as string;
      if (token !== undefined) {
        hilog.info(0x0000, 'GuardService', `Token: ${token}`);
      }
      let strategyNames: string[] = want.parameters?.['strategyNames'] as string[];
      if (strategyNames !== undefined) {
        hilog.info(0x0000, 'GuardService', `StrategyNames: ${strategyNames}`);
      }
      let isSetAppsRestriction: boolean = want.parameters?.['isSetAppsRestriction'] as boolean;
      if (isSetAppsRestriction !== undefined) {
        hilog.info(0x0000, 'GuardService', `IsSetAppsRestriction: ${isSetAppsRestriction}`);
      }
    }
  
    // ...
  }
  ```
