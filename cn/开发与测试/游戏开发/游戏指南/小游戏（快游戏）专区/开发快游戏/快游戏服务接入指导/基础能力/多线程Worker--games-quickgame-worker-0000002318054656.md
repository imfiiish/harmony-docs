---
title: "多线程Worker"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-games/games-quickgame-worker-0000002318054656
fileName: games-quickgame-worker-0000002318054656
lang: cn
section: "开发与测试 > 游戏开发 > 游戏指南 > 小游戏（快游戏）专区 > 开发快游戏 > 快游戏服务接入指导 > 基础能力"
updated: "2026-10-26 08:59:00"
---
# 多线程Worker

#### 场景介绍

游戏默认每16ms刷新一次屏幕，若主线程在16ms内出现耗时任务，将不能及时刷新游戏画面，导致游戏画面不流畅、用户体验不佳，因此建议开发者把**耗时任务**放置在Worker子线程中运行，这种异步处理方式将大大提高游戏程序的运行流畅度。

#### 工作原理

Worker子线程与主线程在执行任务方式、通信方式均采用**异步**方式：

- 执行任务方式：Worker子线程独立于主线程，支持处理主线程中较耗时的任务，但不会阻塞主线程执行任务。
- 通信方式：主线程通知子线程执行耗时任务，Worker子线程任务执行结束后，再把任务完成结果反馈给主线程。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/dd/v3/bSvz0-MqRVe0hZxKJm7eoQ/zh-cn_image_0000002366164092.png?HW-CC-KV=V1&HW-CC-Date=20261205T121338Z&HW-CC-Expire=31536000000&HW-CC-Sign=CD4E2FB84BB7902C38BC7CEEC9439A818DB2135C85556C81EB570A3BDC49660E)

#### 可行性评估

快游戏的Worker子线程、主线程与Web Worker存在差异，在能力的体现上对比如下：

| 能力 | 快游戏Worker子线程 | 快游戏主线程 | Web Worker |
| --- | --- | --- | --- |
| 渲染能力 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8b/v3/zDGJqxbHTIiT6gkT0nUSlg/zh-cn_image_0000002399803933.png?HW-CC-KV=V1&HW-CC-Date=20261205T121338Z&HW-CC-Expire=31536000000&HW-CC-Sign=8CC1EDA3A7BF8447C2CCB46C610569522B2BCADB1160B9096277FAF25D5B15C0) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/30/v3/LMYlVsLRSGqmyFFyZYheZg/zh-cn_image_0000002366004216.png?HW-CC-KV=V1&HW-CC-Date=20261205T121338Z&HW-CC-Expire=31536000000&HW-CC-Sign=8E92452C16D32D8D0C565A5CC4866DBF3E0D75B5FD3A2336C86A0CA7E41A613A) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4/v3/8s4dcPzeTgywX37FUdWPCA/zh-cn_image_0000002399684021.png?HW-CC-KV=V1&HW-CC-Date=20261205T121338Z&HW-CC-Expire=31536000000&HW-CC-Sign=44A6047B9E9A095DD59CB05C1EB06DBA8FD43C05C1A0E8C8AB631F43A2009A43) |
| JS(qg) API | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5d/v3/oyOz6ENYSQ-3qkcUGp8gKQ/zh-cn_image_0000002366164100.png?HW-CC-KV=V1&HW-CC-Date=20261205T121338Z&HW-CC-Expire=31536000000&HW-CC-Sign=4C13FF704E86CCAACCFEE04B6C4889C5D524ED7716DC6C2C5E1E3363D73C5378) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/85/v3/GXX2SIanRjqMS-Yp0L9AsA/zh-cn_image_0000002399803937.png?HW-CC-KV=V1&HW-CC-Date=20261205T121338Z&HW-CC-Expire=31536000000&HW-CC-Sign=515AB80EAB54C4F201C8F2674447FC98EE8BE889C1EC29A66EC2732D4B9916E2) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/41/v3/vD-xK8E9QsO7Z4IVsOweUA/zh-cn_image_0000002366004220.png?HW-CC-KV=V1&HW-CC-Date=20261205T121338Z&HW-CC-Expire=31536000000&HW-CC-Sign=2C137C29E83319D7E20C08BDDEAD9A399330EC7EE4AEDA4BD40BE3BA6903903C) |
| 网络I/O | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/40/v3/Yb-hzil5T2mP7ALf_WJqQQ/zh-cn_image_0000002399684029.png?HW-CC-KV=V1&HW-CC-Date=20261205T121338Z&HW-CC-Expire=31536000000&HW-CC-Sign=EC4F65957D66225DA40516EACF86447F54EF9FCF126FC4456D239C622AB02F23) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d0/v3/U986ptlnSqi-ly3r167ChQ/zh-cn_image_0000002366164104.png?HW-CC-KV=V1&HW-CC-Date=20261205T121338Z&HW-CC-Expire=31536000000&HW-CC-Sign=CA00FF193C250874F51A78410E018283BE62C165EB5CCDFCD1521E73D6AEA991) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e4/v3/kZL58cNDTkGbe5Dta7Cjkg/zh-cn_image_0000002399803941.png?HW-CC-KV=V1&HW-CC-Date=20261205T121338Z&HW-CC-Expire=31536000000&HW-CC-Sign=6707461F8DC321B0F326FEDE5CFE196975B1A87B249C0620738493B622A49B49) |
| JS 运行时 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/86/v3/V_Klwct6RgKHNwElvCG5vg/zh-cn_image_0000002366004228.png?HW-CC-KV=V1&HW-CC-Date=20261205T121338Z&HW-CC-Expire=31536000000&HW-CC-Sign=A34AF9C44774BD50C75D80F178E6357A7AC043C10FBC975E0256E36F4AC1A0DA) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e7/v3/QZAVIu-dTYOcgVR73rNzsA/zh-cn_image_0000002399684033.png?HW-CC-KV=V1&HW-CC-Date=20261205T121338Z&HW-CC-Expire=31536000000&HW-CC-Sign=30B8CADBBE81C9CCC0F1909CE0EBBC01173B3C048D28B694D9453BC7CCD86755) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/23/v3/oxjROv0WSIiw6fxzQf_PyA/zh-cn_image_0000002366164108.png?HW-CC-KV=V1&HW-CC-Date=20261205T121338Z&HW-CC-Expire=31536000000&HW-CC-Sign=DC02F2944B9007E7AD53DE99AE2CD8DB1CE1DA4AAE50D43AD59B72CF3D9237C3) |
| 计时器 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/81/v3/W2bkk-YPQ_2MMAOXHqB-wA/zh-cn_image_0000002399803945.png?HW-CC-KV=V1&HW-CC-Date=20261205T121338Z&HW-CC-Expire=31536000000&HW-CC-Sign=63F9180214B6A15FE0CA7DB353780B1070EF576B63480258B9351AA66A909274) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/13/v3/zbiitSwMQdCkE01Hvh3Hug/zh-cn_image_0000002366004232.png?HW-CC-KV=V1&HW-CC-Date=20261205T121338Z&HW-CC-Expire=31536000000&HW-CC-Sign=20E8796156E91C538B78755E888C6D014B86EF4C77A59F46CB151C7F6F40EB7A) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/96/v3/2uQdcSmiR9qi_set_1mfzA/zh-cn_image_0000002399684041.png?HW-CC-KV=V1&HW-CC-Date=20261205T121338Z&HW-CC-Expire=31536000000&HW-CC-Sign=06D4EA5C251E4698C426F6B2DF4D6FB5C19B23DA203894A4C47CE7196D63EF87) |
| JIT | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e1/v3/4ij7KB8STNimiudbKwcK0A/zh-cn_image_0000002366164116.png?HW-CC-KV=V1&HW-CC-Date=20261205T121338Z&HW-CC-Expire=31536000000&HW-CC-Sign=E70C81ECA6E6E23BA4CEE0D5B7DA6B0FF54D3301FAA567F9ADD3EA1C341B8019) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1f/v3/02BozSW3TTa6fpoGlO6I3A/zh-cn_image_0000002399803949.png?HW-CC-KV=V1&HW-CC-Date=20261205T121338Z&HW-CC-Expire=31536000000&HW-CC-Sign=3E4BF5A10FEB0CE3C6339293DB57B02A3C4488778BE302D8835814E1E2F58B76) | - |
| 引擎能力 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e3/v3/7wV4bKxhSe-wrXz1yDhMNQ/zh-cn_image_0000002366004236.png?HW-CC-KV=V1&HW-CC-Date=20261205T121338Z&HW-CC-Expire=31536000000&HW-CC-Sign=7A7464B6ECE520ADFA16B309640914DEF551F694AF2AB9320A2BFCF21B8267DF) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/69/v3/HHb92Ju9T8-AwO8_6NGzcw/zh-cn_image_0000002399684045.png?HW-CC-KV=V1&HW-CC-Date=20261205T121338Z&HW-CC-Expire=31536000000&HW-CC-Sign=682C14396A3714AE027D19B574BA95D277FD63FBB42733E4BB43788F2CE4D620) | - |
| 并发数量 | 不能超过1个 | - | 无限制 |
| 线程通信数据传输方式 | 结构化克隆 | - | 结构化克隆/可转移对象 |
| 线程通信数据传输类型 | JS对象类型及基本类型 | - | JS对象类型及基本类型 |

#### 开发步骤

1. 在快游戏目录下新建Worker脚本文件。示例如下：
  ```
  workers/index.js
  ```
  添加文件后的目录结构示例如下：
  ```
  ├── game.js 
  ├── manifest.json 
  └── workers      // 存放Worker脚本的目录，支持放置JS文件，例如Worker脚本及其require脚本；不支持放置图片、视频等静态文件。     
        └── index.js
  ```
2. 在manifest.json文件中配置Worker脚本的路径。
  ```
  {
    "workers": {
      "path": "workers",  // 必选，指定Worker脚本的相对路径
    }
  }
  ```
3. （可选）目前仅支持同时存在1个Worker子线程。若存在已创建且未销毁的Worker子线程，您需先在主线程中调用Worker.terminate结束之前的Worker子线程。
  ```
  worker.terminate()
  ```
4. 调用qg.createWorker，在主线程中创建新的Worker子线程。
  ```
  const worker = qg.createWorker('workers/index.js')
  ```
5. 在主线程或Worker子线程中发送消息。
  Worker子线程不支持qg开头的快游戏API接口。
  ```
  // 主线程向Worker线程发送消息
  // worker是主线程调用qg.createWorker接口返回的对象
  worker.postMessage({
    msg: 'hello from main'
  })
  
  // Worker线程向主线程发送消息
  // 在Worker子线程中，worker是全局变量
  worker.postMessage({
    msg: 'hello from worker'
  })
  ```
6. 在主线程或Worker子线程中接收消息。
  ```
  // 主线程接收Worker线程发送的消息
  // worker是主线程调用qg.createWorker接口返回的对象
  worker.onMessage((message) => {
    console.log(`received message from worker: ${message}`)
  })
  
  // Worker线程接收主线程发送的消息
  // 在Worker子线程中，worker是全局变量
  worker.onMessage((message) => {
    console.log(`received message from main: ${message}`)
  })
  ```
