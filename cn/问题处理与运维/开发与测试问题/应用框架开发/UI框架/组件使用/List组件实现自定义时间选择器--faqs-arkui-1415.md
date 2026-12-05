---
title: "List组件实现自定义时间选择器"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-arkui-1415
fileName: faqs-arkui-1415
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 应用框架开发 > UI框架 > 组件使用"
updated: "2026-10-27 10:03:11"
---
# List组件实现自定义时间选择器

#### 问题现象

目前HarmonyOS官方提供的TextPicker组件没有横向滑动的能力，怎样实现横向滑动的时间选择器？

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/51/v3/tykgHxhFStGPt_Sb0dHWLg/zh-cn_image_0000002628763170.png?HW-CC-KV=V1&HW-CC-Date=20261205T121422Z&HW-CC-Expire=31536000000&HW-CC-Sign=0A519B1D642C68331DE7DB27F164641D61304082450A0771E478A9090241F3C5)

#### 效果预览

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f9/v3/T4reLxeOSBOHUmHHw8UR5g/zh-cn_image_0000002658962483.gif?HW-CC-KV=V1&HW-CC-Date=20261205T121422Z&HW-CC-Expire=31536000000&HW-CC-Sign=A8CD7F9B59873234A5419304683AE6217EBFE3917E257630ED29FBCE527485B7)

#### 背景知识

- TextPicker组件：滑动选择文本内容的组件，但是没有横向滑动的能力，目前只支持竖向滑动。
- List组件：是官方提供的常用的滚动组件之一，其接口listDirection可设置List组件排列方向，其Axis参数如下：

| 序号 | 名称 | 说明 |
| --- | --- | --- |
| 1 | Vertical | 方向为纵向。 |
| 2 | Horizontal | 方向为横向。 |

#### 解决方案

由于TextPicker组件没有横向滑动的能力，因此可以采用List滑动组件，实现横向滚动的时间选择器，采用[scrollSnapAlign](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-container-list#scrollsnapalign10)属性使List中间项对齐，同时将中间的Item差异化处理来进行突出显示。

```
@Entry
@Component
struct ListCustomTimePicker {
  private arr: string[] = ['5', '10', '15', '20', '25', '30', '35', '40', '45', '50', '55', '60'];
  @State centerIndex: number = 0;

  build() {
    Row() {
      List() {
        ForEach(this.arr, (item: number, index: number) => {
          ListItem() {
            Row() {
              Text('' + item)
                // 判断语句,当索引位置在显示的中间时，对该时间放大处理
                .fontSize(index === this.centerIndex ? 30 : 18)
                .fontColor(index === this.centerIndex ? Color.Black : Color.Gray)
                .textAlign(TextAlign.Center);
            }
            .width('20%') // 单行显示5个item
            .height(50)
            .justifyContent(FlexAlign.Center);
          };
        }, (item: string) => item);
      }
      .scrollSnapAlign(ScrollSnapAlign.CENTER) // 中间项对齐
      .listDirection(Axis.Horizontal) // List组件设置横向滚动
      .scrollBar(BarState.Off)
      .onScrollIndex((firstIndex: number, lastIndex: number, centerIndex: number) => {
        // 获取屏幕中间item的索引值
        this.centerIndex = centerIndex;
        console.info(`firstIndex：${firstIndex},lastIndex：${lastIndex}`);
      })
      .width('100%');
    }
    .width('100%')
    .height(50)
    .backgroundColor(0xDCDCDC);
  }
}
```
