---
title: "如何获取HarmonyOS手机系统版本信息"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faq-basics-service-kit-62
fileName: faq-basics-service-kit-62
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 系统开发 > 基础功能 > 基础服务（Basics Service）"
updated: "2026-10-27 03:22:28"
---
# 如何获取HarmonyOS手机系统版本信息

#### 问题现象

目前通过deviceInfo.displayVersion获取的手机系统版本是：ALN-AL00 6.0.0.110(SP97C00E110R4P8log)，如何获取软件版本号6.0.0.110，如何获取软件版本号中的"110"。

#### 解决方案

- 方案一：直接通过正则表达式直接匹配点分十进制格式的版本号（如6.0.0.110），并捕获第四位数值"110"。
- 方案二：先通过正则表达式直接匹配点分十进制格式的版本号（如6.0.0.110），再通过字符串分割取其中第四位数值"110"。

```
import { deviceInfo } from '@kit.BasicServicesKit';

@Entry
@Component
struct Index {
  aboutToAppear(): void {
    this.getSysVersion();
  }

  getSysVersion() {
    let displayVersionStr: string = deviceInfo.displayVersion;
    console.info(`displayVersionStr :${displayVersionStr}`);
    // 方案一：
    // 核心正则表达式为(\d+\.){3}(\d+)，其中(\d+)用于捕获第四位数值。
    // 匹配返回包含搜索结果的数组，其中索引为2的元素为您需要的字符串值。
    const versionMatch = displayVersionStr.match(/(\d+\.){3}(\d+)/);
    console.info(`versionMatch :${versionMatch?.toString()}`);
    if (versionMatch != null) {
      console.info(`extractFourthValue1 is :${versionMatch[0]}`);
      // 输出结果：extractFourthValue1 is:6.0.0.110
      console.info(`extractFourthValue2 is :${versionMatch[2]}`);
      // 输出结果：extractFourthValue2 is:110
    }

    // 方案二：
    // 先通过正则表达式直接匹配点分十进制格式的版本号（如 6.0.0.110），再通过字符串分割取其中第四位数值"110"。
    const version = displayVersionStr.match(/\b\d+\.\d+\.\d+\.\d+\b/);
    console.info(`versionMatch :${version?.toString()}`);
    if (version != null) {
      let result: Array<string> = version[0].split('.');
      console.info(`extractFourthValue1 is :${version}`);
      // 输出结果：extractFourthValue1 is:6.0.0.110
      console.info(`extractFourthValue2 is :${result[3]}`);
      // 输出结果：extractFourthValue2 is:110
    }
  }

  build() {
  }
}
```

可从日志中获取系统版本号信息：

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/62/v3/5C98-4vUR9aBeA6VoWqqDg/zh-cn_image_0000002628773844.png?HW-CC-KV=V1&HW-CC-Date=20261205T121441Z&HW-CC-Expire=31536000000&HW-CC-Sign=0164BD4CF43ED1895BD557A8A1A8372B3C42888DA9228887F7E074E4DA33D59F)
