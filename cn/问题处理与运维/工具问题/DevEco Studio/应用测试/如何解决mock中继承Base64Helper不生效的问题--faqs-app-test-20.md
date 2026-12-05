---
title: "如何解决mock中继承Base64Helper不生效的问题"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-tools-faq/faqs-app-test-20
fileName: faqs-app-test-20
lang: cn
section: "问题处理与运维 > 工具问题 > DevEco Studio > 应用测试"
updated: "2026-10-27 03:14:51"
---
# 如何解决mock中继承Base64Helper不生效的问题

#### 问题现象

mock中继承Base64Helper不生效。

问题代码示例参考如下：

```
// Base64HelperMock.mock.ets
import { util } from '@kit.ArkTS'

export class Base64HelperMock extends util.Base64Helper {
  decodeSync(src: string | Uint8Array, options?: util.Type | undefined): Uint8Array {
    return new Uint8Array([99,97,10]);
  }
  encodeSync(src: Uint8Array, options?: util.Type | undefined) {
    return new Uint8Array([99,97,10]);
  }
  encodeToStringSync(src: Uint8Array, options?: util.Type | undefined): string {
    return '';
  }
}
```

```
// mock-config.json5
{
  "@ohos.util": {
    "source": "src/mock/Base64HelperMock.mock.ets"
  }
}
```

```
// 测试文件
import { util } from '@kit.ArkTS'
import { describe, it } from '@ohos/hypium';

export default function localUnitTest() {
  describe('localUnitTest', () => {
    it('assertContain', 0, () => {
      const array = new util.Base64Helper().decodeSync('')
    });
  });
}
```

运行报错如下：

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ef/v3/ZMqVk2n6QdOuQx48g4hKSg/zh-cn_image_0000002658808815.png?HW-CC-KV=V1&HW-CC-Date=20261205T121405Z&HW-CC-Expire=31536000000&HW-CC-Sign=1BCF2EDC070735EFC56A5D0A6FB6DCF942BEA97342D615B3120EDEE5B75B16C8)

#### 背景知识

[Mock能力](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-test-mock)：在实际开发中，一些接口或者对象依赖于外部资源或复杂的逻辑，这些依赖在测试环境中难以复现，导致这些接口或者对象难以测试，此时，可以使用mock能力，对这些接口或对象进行模拟。

#### 问题定位

请按以下方案进行排查：

1. 确认mock文件的导出方式和被mock接口的导出方式一致。
  查看被mock接口的导出方式，可以用Ctrl+鼠标左键点击被mock的接口。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8f/v3/jL3Zamw2SAiM1ZrOAxM7Qw/zh-cn_image_0000002628409548.png?HW-CC-KV=V1&HW-CC-Date=20261205T121405Z&HW-CC-Expire=31536000000&HW-CC-Sign=82A45978FD67A9ED3B742BE001335DE3DB42FF957D8A3461D960659BDC1D4BA3)
  查看mock文件的导出方式。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/52/v3/zJpZTZNxREGJIJxOsu3PVQ/zh-cn_image_0000002628569446.png?HW-CC-KV=V1&HW-CC-Date=20261205T121405Z&HW-CC-Expire=31536000000&HW-CC-Sign=1AC670A8FF23CDF65DB406B572822A7B891F38044DDEE347F8FB89B783BC8647)

#### 分析结论

mock文件的导出方式和被mock接口的导出方式不一致。

#### 修改建议

mock文件的导出方式要与mock的接口（util接口）的导出方式一致，[util](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-util)接口的导出方式为export default util，所以这边mock文件的导出方式要为export default mockUtil。

1. 在“src/mock”目录下新建一个ArkTS文件，例如Base64HelperMock.mock.ets，在这个文件内定义目标模块的mock实现。
  ```
  import { util } from '@kit.ArkTS'
  type MockUtil = Record<string, Object>;
  
  export class Base64HelperMock {
    decodeSync(src: string | Uint8Array, options?: util.Type | undefined): Uint8Array {
      console.info('run mock')
      return new Uint8Array([99,97,10]);
    }
    encodeSync(src: Uint8Array, options?: util.Type | undefined) {
      return new Uint8Array([99,97,10]);
    }
    encodeToStringSync(src: Uint8Array, options?: util.Type | undefined): string {
      return '';
    }
  }
  
  const mockUtil: MockUtil = {
    'Base64Helper': Base64HelperMock,
  }
  
  export default mockUtil
  ```
2. 在mock配置文件“src/mock/mock-config.json5”中定义目标模块与mock实现的映射关系。
  ```
  {
    "@ohos.util": {
      "source": "src/mock/Base64HelperMock.mock.ets"
    }
  }
  ```
3. 在测试文件中编写如下代码。
  ```
  import { util } from '@kit.ArkTS'
  import { describe, it } from '@ohos/hypium';
  
  export default function localUnitTest() {
    describe('localUnitTest', () => {
      it('assertContain', 0, () => {
        const array = new util.Base64Helper().decodeSync('')
      });
    });
  }
  ```
