---
title: "如何对SelectDialog的单选项进行增减"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-arkui-1580
fileName: faqs-arkui-1580
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 应用框架开发 > UI框架 > UI界面"
updated: "2026-10-27 03:21:13"
---
# 如何对SelectDialog的单选项进行增减

#### 问题现象

如图所示，[纯列表弹出框](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ohos-arkui-advanced-dialog#示例2纯列表弹出框)提供如下的示意图，如何自定义单选项的数量，使得弹窗属性title的内容是从string数组foreach遍历获取？

问题效果预览：

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6c/v3/tWHUuHnrQ26pYpjhcBC9aA/zh-cn_image_0000002658969515.png?HW-CC-KV=V1&HW-CC-Date=20261205T121428Z&HW-CC-Expire=31536000000&HW-CC-Sign=CC3D1357F1E4A0F0FD574340405D7F52A53901DFCA425E36C075B0D59B9FE32C)

#### 效果预览

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/60/v3/Xvz-g5RgQGK8zEIJqL7OMw/zh-cn_image_0000002628610296.gif?HW-CC-KV=V1&HW-CC-Date=20261205T121428Z&HW-CC-Expire=31536000000&HW-CC-Sign=13755140252C3102705F85117DBA444CBC9C5BEC0EB959F584A06597620ADB14)

#### 背景知识

[SelectDialog](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ohos-arkui-advanced-dialog#selectdialog)：选择类弹出框，弹框中以列表或网格的形式提供可选的内容。

#### 解决方案

在aboutToAppear中使用for循环动态初始化SelectDialog的radioContent。

```
import { SelectDialog } from '@kit.ArkUI';

@Entry
@Component
struct SelectDialogDemo {
  // title数组
  titleList: string[] = [];
  // SelectDialog的radioContent进行初始化
  radioContent: Array<SheetInfo> = [];
  // 设置默认选中radio的index
  radioIndex = 0;
  dialogControllerList: CustomDialogController = new CustomDialogController({
    builder: SelectDialog({
      title: '文本标题',
      selectedIndex: this.radioIndex,
      confirm: {
        value: '取消',
        action: () => {
        },
      },
      // 将初始化后的radioContent赋值给SelectDialog的radioContent属性
      radioContent: this.radioContent
    }),
  });

  build() {
    Row() {
      Stack() {
        Column() {
          Button('纯列表弹出框')
            .width(96)
            .height(40)
            .onClick(() => {
              this.titleList.push('文本');
              this.titleList.push('文本文本');
              this.titleList.push('文本文本文本');
              this.titleList.push('文本文本文本文本');
              this.titleList.push('文本文本文本文本文本');
              this.titleList.push('文本文本文本文本文本文本');

              // 赋值给radioContent
              this.titleList.forEach((value: string, index: number) => {
                let sheetInfo: SheetInfo = {
                  title: value,
                  action: () => {
                    this.radioIndex = index;
                  }
                };
                this.radioContent.push(sheetInfo);
              });
              this.dialogControllerList.open();
            });
        }.margin({ bottom: 300 });
      }
      .align(Alignment.Bottom)
      .width('100%')
      .height('100%');
    }
    .backgroundImageSize({ width: '100%', height: '100%' })
    .height('100%');
  }
}
```
