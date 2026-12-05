---
title: "如何解决日志内容过大时控制台打印被截断的问题"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faq-stability-49
fileName: faq-stability-49
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 应用质量 > 技术质量 > 稳定性"
updated: "2026-10-27 03:20:05"
---
# 如何解决日志内容过大时控制台打印被截断的问题

#### 问题现象

控制台日志输出内容被截断，后半部分无法打印。以下文日志为例（单个文本16个字符，一共拼接500次，累计8000字符），使用hilog进行打印时截断（只打印到第233次）。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/95/v3/0hS4vdh_RCS_ldDluHVq5A/zh-cn_image_0000002689423443.png?HW-CC-KV=V1&HW-CC-Date=20261205T121407Z&HW-CC-Expire=31536000000&HW-CC-Sign=9DC22226A62698FEFC114C5EE791954F92709BC93F0BB8FC58900F13D7137DD5)

#### 背景知识

日志打印最多打印4096字节，超出限制文本将被截断，详见[约束与限制](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/hilog-guidelines-arkts#约束与限制)。

#### 解决方案

利用hilog封装log工具类检查日志长度，超出特定长度（比如：1024字节）就分段打印。

示例代码参考如下：

```
import hilog from '@ohos.hilog';
import { util } from '@kit.ArkTS';

class LogUtil {
  private static instance: LogUtil;
  private static DOMAIN: number = 0x0000;

  private constructor() {
    // 私有构造函数，防止外部实例化
  }

  public static getInstance(): LogUtil {
    if (!LogUtil.instance) {
      LogUtil.instance = new LogUtil();
    }
    return LogUtil.instance;
  }

  // error、debug参照info即可
  public info(logTag: string, content: string) {
    const maxSize = 1024;
    let textEncoder = new util.TextEncoder('utf-8');
    let result = textEncoder.encodeInto(content);
    if (result.byteLength <= maxSize) {
      // 长度小于等于限制直接打印
    } else {
      while (result.byteLength > maxSize) {
        // 循环分段打印
        let logContent = content.substring(0, maxSize);
        content = content.replace(logContent, '');
        result = textEncoder.encodeInto(content);
        hilog.info(LogUtil.DOMAIN, logTag, '%{public}s', logContent);
        // 打印剩余日志
      }
    }
    hilog.info(LogUtil.DOMAIN, logTag, '%{public}s', content);
  }
}

export default LogUtil;

@Entry
@Component
struct LongLogPrint {
  private oneContent: string = 'LongLogPrint';
  private logContent: string = '';

  aboutToAppear(): void {
    for (let i = 0; i < 500; i++) {
      this.logContent += this.oneContent + '[' + i + '],';
    }
  }

  build() {
    Row() {
      Column() {
        Button('Log Test')
          .fontSize(50)
          .fontWeight(FontWeight.Bold)
          .onClick(() => {
            LogUtil.getInstance().info('Long Log', this.logContent);
          });
      }
      .width('100%');
    }
    .height('100%');
  }
}
```

修改后日志能打印完整：

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e3/v3/FFAPgResQAqAvIHyVBMhaQ/zh-cn_image_0000002659467164.png?HW-CC-KV=V1&HW-CC-Date=20261205T121407Z&HW-CC-Expire=31536000000&HW-CC-Sign=0566DC21B7AA6CFD22ABDF7EC23FABA99AE738369C154B7A46257BE3E4D3CCB1)
