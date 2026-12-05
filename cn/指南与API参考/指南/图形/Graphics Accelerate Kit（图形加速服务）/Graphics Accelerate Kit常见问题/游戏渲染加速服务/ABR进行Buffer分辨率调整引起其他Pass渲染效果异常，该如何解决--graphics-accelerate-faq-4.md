---
title: "ABR进行Buffer分辨率调整引起其他Pass渲染效果异常，该如何解决"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/graphics-accelerate-faq-4
fileName: graphics-accelerate-faq-4
lang: cn
section: "指南与API参考 > 指南 > 图形 > Graphics Accelerate Kit（图形加速服务） > Graphics Accelerate Kit常见问题 > 游戏渲染加速服务"
updated: "2026-11-30 07:05:14"
---
# ABR进行Buffer分辨率调整引起其他Pass渲染效果异常，该如何解决

**现象描述**

以团结引擎URP管线为例，ABR对DrawOpaqueObjects绑定的Buffer进行分辨率调整时会引起SSAO shadow效果异常。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/fd/v3/R0zC_CW0Qve5f3pn3FmJXA/zh-cn_image_0000002798152470.png?HW-CC-KV=V1&HW-CC-Date=20261205T121205Z&HW-CC-Expire=31536000000&HW-CC-Sign=822470C44F57E9D6EB0F98754EA7302809FF025FF1793CCF1A152D9EC6EDBEE5)

**原因分析**

通过上述URP管线可以看到，SSAO在渲染管线中是一个“前处理”，SSAO输出的图像会作为DrawOpaqueObjects的输入。当ABR对DrawOpaqueObjects绑定的Buffer进行自适应分辨率调整时，SSAO输出的图像为原始分辨率，而DrawOpaqueObjects绑定的Buffer使用低分辨率，分辨率不一致导致SSAO shadow效果异常。

**处理步骤**

- 仅支持渲染线程的游戏引擎处理步骤
  - **方案1**：调整渲染管线，将SSAO作为“后处理”，SSAO不受DrawOpaqueObjects绑定的Buffer分辨率影响。
    在URP资产中勾选“After Opaque”：
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/23/v3/Z7uY94MLQDO0Gqva6nBMeA/zh-cn_image_0000002797992540.png?HW-CC-KV=V1&HW-CC-Date=20261205T121205Z&HW-CC-Expire=31536000000&HW-CC-Sign=B70360412707E41E2888C241E11B204CB47C93F3340D9C7E57160C4A663AEAE4)
  - **方案2**：获取实时的ABR Buffer分辨率因子，并根据Buffer分辨率因子对相关渲染数据进行同步调整。
    SSAO的shader会根据scaledScreenParams参数进行计算，该变量与渲染分辨率相关，在集成ABR后，scaledScreenParams需要根据实时的ABR Buffer分辨率因子调整。
    对于团结引擎，可在ScriptableRenderer.cs的SetPerCameraShaderVariables函数中根据Buffer分辨率因子设置scaledScreenParams参数。
    ```
    void SetPerCameraShaderVariables(CommandBuffer cmd, ref CameraData cameraData, bool isTargetFlipped)
    {
        Camera camera = cameraData.camera;
        float scaledCameraWidth = (float)cameraData.cameraTargetDescriptor.width;
        float scaledCameraHeight = (float)cameraData.cameraTargetDescriptor.height;
        // scale为通过HMS_ABR_GetScale接口获取的ABR Buffer分辨率因子
        scaledCameraWidth *= scale;
        scaledCameraHeight *= scale;
        cmd.SetGlobalVector(ShaderPropertyId.scaledScreenParams, new Vector4(scaledCameraWidth, scaledCameraHeight, 1.0f + 1.0f / scaledCameraWidth, 1.0f + 1.0f / scaledCameraHeight));
    }
    ```
- 支持渲染线程、RHI线程的游戏引擎处理步骤
  对于同时支持渲染线程、RHI线程的游戏引擎，而且RHI线程延迟于渲染线程的场景，渲染线程通过[HMS_ABR_GetScale](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/_graphics_accelerate#hms_abr_getscale)接口获取的ABR Buffer分辨率因子无法解决上述问题。
  对于该场景，渲染线程在Buffer渲染后调用[HMS_ABR_GetNextScale](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/_graphics_accelerate#hms_abr_getnextscale)接口获取下一帧的ABR Buffer分辨率因子，并根据Buffer分辨率因子对相关渲染数据进行同步调整。
  ```
  // 在Buffer渲染后调用
  float scale = 1.0f;
  errorCode = HMS_ABR_GetNextScale(context_, &scale);
  if (errorCode != ABR_SUCCESS) {
      GOLOGE("HMS_ABR_GetNextScale execution failed, error code: %d.", errorCode);
  }
  
  // 根据Buffer分辨率因子对渲染数据进行同步调整
  void SetViewUniformParameters()
  {
      ViewUniformParameters.BufferSize.X = (int)(ViewUniformParameters.BufferSize.X * scale);
      ViewUniformParameters.BufferSize.Y = (int)(ViewUniformParameters.BufferSize.Y * scale);
      ViewUniformParameters.BufferInvSize.X /= scale;
      ViewUniformParameters.BufferInvSize.Y /= scale;
  }
  ```
