---
title: "ASCF多框架小程序转换元服务问题排查"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/atomic-faq-0005
fileName: atomic-faq-0005
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 元服务开发 > 常见问题"
updated: "2026-11-25 08:18:30"
---
# ASCF多框架小程序转换元服务问题排查

**Q：使用ASCF将小程序转换为元服务，具体实现步骤有哪些？**

**A**：通过ASCF插件可以将小程序快速转换为元服务，方法步骤如下：

1. 在开始前，确保已获取并安装ASCF插件，安装方法详见获取ASCF插件。
2. 使用ASCF插件导入小程序的资源来构建元服务，步骤方法详见导入小程序资源。

转换后，部分元服务的业务实现方式可能会与原小程序有所不同，需要对相关页面和接口进行适配调整，请参考[小程序转换后如何适配](https://developer.huawei.com/consumer/cn/doc/atomic-ascf/ascf-development-guide#小程序转换后如何适配)。

**Q：uniapp如何通过ASCF转换元服务？**

**A**：可参考官网[基于三方框架（uniapp等）编译为ASCF范式](https://developer.huawei.com/consumer/cn/doc/atomic-ascf/compile-ascf-paradigm)详情来进行转换。

**Q：uniapp转换元服务与小程序源码转换元服务哪个更加便捷？**

**A**：开发者使用uniapp等三方框架开发小程序时，建议直接使用uniapp转换元服务，这样只需要维护一套代码。

**Q：ASCF框架转换Taro框架小程序，运行白屏，无法正常展示页面内容，如何解决？**

**A**：可按照下面步骤排查问题：

1. 接口是否做了完全的适配，未完整适配，需要先修改编译后的rawfile/app.js文件，顶部增加相应的Mock方法来避免运行的问题。详情可参考：转换为ASCF框架后运行白屏或异常；
2. ASCF的异步化分包当前需要common=true标识，所以需要修改app.json的配置增加common=true；
  ```
  {
    "root": "scopeComponent",
    "pages": [],
    "common": true
  }
  ```
3. 修改项目的hvigorfile.ts内容如下：
  ```
  import { appTasks } from '@ohos/hvigor-ohos-plugin';
  import ascfPlugin, { signByBuildModePlugin } from '@atomicservice/ascf-toolkit-hvigor-plugin';
  
  export default {
      system: appTasks,  /* Built-in plugin of Hvigor. It cannot be modified. */
      plugins: [
          ascfPlugin({ skipAscfCompile: true }),
          signByBuildModePlugin('default', 'release')
      ]
  }
  ```
4. 上述步骤排查没问题，还是白屏，可以使用如下命令，查看下ASCF.HSP有没有预置进来，同时需要检查ASCF运行时版本是否匹配，可参考ASCF运行时版本对应关系，没有预置进来，需要按照ASCF开发流程，更新版本，重新编译。
  ```
  hdc shell bm dump-shared -a
  hdc shell bm dump-shared -n com.huawei.hms.ascfruntime
  ```

**Q：工程为分模块的Taro工程，只转换了单独模块的Taro工程，转换ASCF后运行，显示白屏也看不到报错信息。**

**A**：可按以下步骤处理：

1. 升级ASCF的运行时以及Toolkit版本，具体方法请参考升级已有项目的ASCF运行时版本以及升级已有项目的ASCF Toolkit版本。
2. 在ascf/ascf_src/ascf.config.json配置文件中添加以下编译配置："templateHoist": true，其他编译配置请参考ASCF的项目json配置。A：1.升级ASCF的运行时以及Toolkit版本，具体方法请参考升级已有项目的ASCF运行时版本以及升级已有项目的ASCF Toolkit版本。2.在ascf/ascf_src/ascf.config.json配置文件中添加以下编译配置："templateHoist": true，其他编译配置请参考ASCF的项目json配置。

```
{
  "swc": true,
  "miniprogramRoot": "./",
  "templateHoist": true // 添加该行配置
}
```
