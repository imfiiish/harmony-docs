---
title: "自定义Hvigor插件是否能进行断点调试"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-tools-faq/faqs-compiling-and-building-228
fileName: faqs-compiling-and-building-228
lang: cn
section: "问题处理与运维 > 工具问题 > DevEco Studio > 编译构建"
updated: "2026-10-27 03:15:17"
---
# 自定义Hvigor插件是否能进行断点调试

#### 问题现象

自定义Hvigor插件如何调试？

#### 背景知识

- Hvigor允许开发者实现自己的插件，开发者可以定义自己的构建逻辑，并与他人共享，参考开发Hvigor插件。
- Node.js的Inspector模块是用于启用和管理V8 Inspector的内置模块，它允许开发者通过Chrome DevTools远程调试和检查运行中的Node.js应用程序。

#### 解决方案

- hvigorfile.ts文件暂时不支持在DevEco Studio调试。
- 可借助Node.js的Inspector模块通过Chrome DevTools进行断点调试，具体步骤如下：
  1. 在hvigorfile.ts通过open启动调试器并等待连接：
    ```
    import { hapTasks } from '@ohos/hvigor-ohos-plugin';
    import { HvigorPlugin, HvigorNode } from '@ohos/hvigor';
    import { open } from 'inspector';
    
    /**
     * open(port?: number, host?: string, wait?: boolean): void
     * port：用于监听检查器连接的端口。
     * host：用于监听检查器连接的主机。
     * wait：阻塞直到有客户端连接。
     */
    open(9229, undefined, true);
    
    // 自定义插件
    function customPlugin(): HvigorPlugin {
      return {
        pluginId: 'customPlugin',
        apply(node: HvigorNode): void {
          debugger
          console.info("hello customPlugin");
        }
      }
    }
    
    export default {
      system: hapTasks, /* Built-in plugin of Hvigor. It cannot be modified. */
      plugins: [
        customPlugin()
      ]       /* Custom plugin to extend the functionality of Hvigor. */
    }
    ```
  2. 打开Chrome调试页面：chrome://inspect/#devices：
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/70/v3/Z_Ts6pOdQeqI9dJlBnMmIA/zh-cn_image_0000002658928587.png?HW-CC-KV=V1&HW-CC-Date=20261205T121403Z&HW-CC-Expire=31536000000&HW-CC-Sign=96FBB38DCEEBB0BBF243895CBEF996F73E77679B03AD62B3A2A4C7A55B6362F4)
  3. 勾选“Discover network targets”，点击Configure按钮：
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3a/v3/ivb8b74-RtSe76yCotWExQ/zh-cn_image_0000002658808637.png?HW-CC-KV=V1&HW-CC-Date=20261205T121403Z&HW-CC-Expire=31536000000&HW-CC-Sign=4A2C24499E68F2DDC28474687F0D23E081388141ACA07CC8AE4AF3B3228D69EB)
  4. 配置监听接口，勾选“Enable port forwarding”，点击Done：
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/45/v3/32ooGhh8SZGRFJS3aO2q_Q/zh-cn_image_0000002628569272.png?HW-CC-KV=V1&HW-CC-Date=20261205T121403Z&HW-CC-Expire=31536000000&HW-CC-Sign=36EC1B29A66B2821799437883124FA71B50F65544DAC197722FE7B73D59515A5)
  5. 回到DevEco Studio界面，执行构建：
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ef/v3/nnqyC0KdRayyvFHqtBwn-A/zh-cn_image_0000002628409366.png?HW-CC-KV=V1&HW-CC-Date=20261205T121403Z&HW-CC-Expire=31536000000&HW-CC-Sign=DFD178440A951A272734C6F0C9E8E12CE131E7C54F699025EAED424478044676)
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/58/v3/Q8NBNB2yTDKBhci6ghmRZg/zh-cn_image_0000002658928589.png?HW-CC-KV=V1&HW-CC-Date=20261205T121403Z&HW-CC-Expire=31536000000&HW-CC-Sign=6D8027C8FB63EBA06D0042E2EF56E6B22F446909CEDAFB5AA5BBA1F1260EF2E9)
  6. 切换至Chrome调试页面，点击“inspect”，即可开始调试：
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f4/v3/PkwM64yMRwSuzQadg3uvdg/zh-cn_image_0000002658808639.png?HW-CC-KV=V1&HW-CC-Date=20261205T121403Z&HW-CC-Expire=31536000000&HW-CC-Sign=29839132EDA01B8CC38F4162E0E4640A6D04903936757AE29C2C0FF77B2D3AC6)
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5e/v3/pC6HX8WYQHmkuvTKsZ0nBg/zh-cn_image_0000002628569274.png?HW-CC-KV=V1&HW-CC-Date=20261205T121403Z&HW-CC-Expire=31536000000&HW-CC-Sign=E2B308CDA042CF7DC19B8CDC18F34FAEAF901BB5009E287784FF695E09499188)
  7. 调试如果开启了守护进程，二次构建时会因守护进程还在出现以下报错，关闭当前工程的守护进程重新执行步骤5即可：
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f3/v3/RW-TVnCGSce-EvF2Z04MPw/zh-cn_image_0000002628409368.png?HW-CC-KV=V1&HW-CC-Date=20261205T121403Z&HW-CC-Expire=31536000000&HW-CC-Sign=DD3212155C7586D12AD241B3E7A43F341B21DB34BA8D524667C3DCE6669FEADB)
