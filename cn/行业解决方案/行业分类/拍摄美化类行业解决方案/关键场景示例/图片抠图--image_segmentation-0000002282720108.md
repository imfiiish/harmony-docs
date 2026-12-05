---
title: "图片抠图"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-industry-solutions/image_segmentation-0000002282720108
fileName: image_segmentation-0000002282720108
lang: cn
section: "行业解决方案 > 行业分类 > 拍摄美化类行业解决方案 > 关键场景示例"
updated: "2026-11-11 09:42:32"
---
# 图片抠图

#### 场景介绍

图片抠图是拍摄美化类应用的典型场景之一。

本示例基于[subjectSegmentation](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/core-vision-subjectsegmentation-api)实现图片抠图，并可将抠出的图片保存至图库。

#### 效果预览

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/42/v3/lRpVx3G_TL2jK9CWdLxQ7g/zh-cn_image_0000002785219032.png?HW-CC-KV=V1&HW-CC-Date=20261205T121500Z&HW-CC-Expire=31536000000&HW-CC-Sign=D7079AE255833020918628017FAE91CE77E248549F219D9AC09BF98CE43E981B)

#### 实现思路

1. 配置通用主体分割的配置项SegmentationConfig，配置项包括：最大分割主体个数、是否输出各主体信息、是否输出分割后的前景图。
2. 调用subjectSegmentation的subjectSegmentation.doSegmentation接口，实现主体分割。
  ```
  static async process(pixelMap: image.PixelMap, maxSubjects: number): Promise<SegmentationResult> {
    try {
      // Configure the general subject segmentation item SegmentationConfig,
      // including the maximum number of segmentation subjects,
      // whether to output the segmentation details of each subject,
      // and whether to output the segmented foreground image.
      const CONFIG: subjectSegmentation.SegmentationConfig = {
        maxCount: maxSubjects,
        enableSubjectDetails: true,
        enableSubjectForegroundImage: true
      };
      // Call the subjectSegmentation.doSegmentation API to perform subject segmentation.
      const RESULT = await subjectSegmentation.doSegmentation({ pixelMap }, CONFIG);
      return {
        success: true,
        analysis: ImageSegmentation.formatAnalysis(RESULT, maxSubjects),
        foregroundImage: RESULT.fullSubject?.foregroundImage
      };
    } catch (err) {
      const ERR = err as BusinessError;
      hilog.error(0x0000, TAG, `Failed with code ${ERR.code}: ${ERR.message}`);
      return { success: false, error: ERR.message };
    }
  }
  ```

#### 环境准备

- 本示例基于DevEco Studio 6.1.1 Release版本进行编译运行。
- 本示例基于API Version 24 Release版本进行开发与验证。

#### 工程目录

```
├──entry/src/main/ets                        // 代码区
│  ├──common
│  │  └──Constants.ets                       // 常量文件
│  ├──entryability
│  │  └──EntryAbility.ets
│  ├──entrybackupability
│  │  └──EntryBackAbility.ets
│  ├──pages
│  │  └──MainPage.ets                        // 首页   
│  └──utils 
│     ├──ImagePickerUtils.ets                // 图片选择工具类  
│     ├──ImageSegmentation.ets               // 抠图服务模块 
│     └──SaveImage.ets                       // 图片保存模块
└──entry/src/main/resources                  // 应用资源目录
```

#### 参考文档

[subjectSegmentation（主体分割）](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/core-vision-subjectsegmentation-api)

#### 示例代码

[图片抠图示例代码](https://gitcode.com/scenario_samples/SubjectSegmentation)
