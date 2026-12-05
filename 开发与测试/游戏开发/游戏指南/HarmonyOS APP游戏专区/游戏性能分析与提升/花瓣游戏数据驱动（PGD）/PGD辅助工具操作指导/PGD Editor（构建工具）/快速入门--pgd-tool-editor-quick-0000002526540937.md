---
title: "快速入门"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-games/pgd-tool-editor-quick-0000002526540937
fileName: pgd-tool-editor-quick-0000002526540937
lang: cn
section: "开发与测试 > 游戏开发 > 游戏指南 > HarmonyOS APP游戏专区 > 游戏性能分析与提升 > 花瓣游戏数据驱动（PGD） > PGD辅助工具操作指导 > PGD Editor（构建工具）"
updated: "2026-10-26 08:59:14"
---
# 快速入门

通过如下示例简单演示PGD Editor的使用。

#### 第一步：创建一个空项目

参考[官方文档](https://docs.unity.cn/cn/2021.3/Manual/UnityManual.html)创建一个空项目。

#### 第二步：添加PGD World

在场景中新建一个空GameObject，并添加PGD World组件。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/99/v3/9g9OtgB8Qhi4lKlyFVjk4A/zh-cn_image_0000002526542327.gif?HW-CC-KV=V1&HW-CC-Date=20261205T121337Z&HW-CC-Expire=31536000000&HW-CC-Sign=B17C87AEC01E95FA9B1B44D4954F363CC9007BBA2F18576CB5A1D9C56D575036)

#### 第三步：添加PGD Entity

1. 在已创建的GameObject下添加一个Cube。
2. 在Cube上挂载PGD Entity组件，并添加PgdPosition，PgdScale，RotationEuler三个预置Component。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d4/v3/u0bo89tmQeeZB8hM65SonA/zh-cn_image_0000002529217585.gif?HW-CC-KV=V1&HW-CC-Date=20261205T121337Z&HW-CC-Expire=31536000000&HW-CC-Sign=C84E0DBFA3480B0BA0123C3D7B659EBB9B7F535AB46392C65D766314FFB7004E)

#### 第四步：添加PGD Systems

1. 添加一个和GameObject存在交互的System。示例如下：
  ```
  using Pgd;
  using Pgd.UnityExtension.Runtime;
  namespace script
  {
      public class CustomSystem : PgdSystem<PgdPosition, PgdScale, RotationEuler>
      {
          public System.Numerics.Vector3 MoveSpeed;
          public System.Numerics.Vector3 ScaleSpeed;
          public float RotationSpeed;
          private int_direction = 1;
          protected override void OnUpdate()
          {
              var delta = Tick.DeltaTime * _direction ;
              _direction *= -1;
              foreach (var (positions, scale, rotation, entities) in GetQuery().ArchetypeChunk) {
                  for (int n = 0; n < entities.Length; n++) {
                      // 位置更新
                      positions[n].vec3 += delta * MoveSpeed;
                      // 缩放更新
                      scale[n].vec3 += delta * ScaleSpeed;
                      // 旋转更新
                      var rotationDelta = delta * RotationSpeed;
                      rotation[n].x += delta * rotationDelta ;
                      rotation[n].y += delta * rotationDelta ;
                      rotation[n].z += delta * rotationDelta ;
                  }
              }
          }
      }
  }
  ```
  将上述脚本保存在Assets文件中。示例如下：
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/33/v3/o-KH-YzeTse0JwBsfd9xeA/zh-cn_image_0000002497538036.png?HW-CC-KV=V1&HW-CC-Date=20261205T121337Z&HW-CC-Expire=31536000000&HW-CC-Sign=32AA0151126135C3DD2138806B02929948DC39F1E7F8D6FD30DFA3299F03C9F3)
2. 在GameObject中挂载PGD Systems组件。
  在该组件的World标签页挂载先前创建的World组件，在该组件的Systems标签页添加上述自定义的System（该System会被自动识别）。具体操作请参见[PGD Systems组件](https://developer.huawei.com/consumer/cn/doc/doccenter-games/pgd-tool-editor-systems-0000002494261300)。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/46/v3/-gCpjaQ4TEmlnXZDO0KrXQ/zh-cn_image_0000002529098245.gif?HW-CC-KV=V1&HW-CC-Date=20261205T121337Z&HW-CC-Expire=31536000000&HW-CC-Sign=BCF792EE58C7BA00B9FE5BE660EC6FABBF74CAE590AFC65EE6B515878DBE3B0C)
3. 在Systems组件中，调整System变量值，完成后注意保存（Ctrl+S）。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/bd/v3/IgL0QSVuRkmRFSGqRYaRtA/zh-cn_image_0000002497538316.png?HW-CC-KV=V1&HW-CC-Date=20261205T121337Z&HW-CC-Expire=31536000000&HW-CC-Sign=98C01DC243F7FE0646AE5099DCA1C7C8553719D930D6FBCF29AC3365AE265372)

#### 第五步：运行

进入Play Mode，若看到Cube的位置和大小及旋转角度在发生变化，说明该示例正在正常运行。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6b/v3/QyYs9ofFTGSBy6qfFyg6tQ/zh-cn_image_0000002497378450.gif?HW-CC-KV=V1&HW-CC-Date=20261205T121337Z&HW-CC-Expire=31536000000&HW-CC-Sign=A8251C120B2920F7D48ECBBEE36BF0DF000FDDA4B004EEA5E334EB288A395D89)
