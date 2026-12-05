---
title: "设置列表卡片样式"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/ui-design-set-listitem-style
fileName: ui-design-set-listitem-style
lang: cn
section: "指南与API参考 > 指南 > 应用框架 > UI Design Kit（UI设计套件） > 列表"
updated: "2026-11-30 07:09:56"
---
# 设置列表卡片样式

#### 场景介绍

从6.0.0(20)版本开始，新增支持设置列表卡片样式。

应用使用[HdsListItemCard (列表卡片)](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ui-design-hdslistitemcard)组件实现多设备上的系统列表样式。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/69/v3/-ht7ewLwSbys6NjzHparMQ/zh-cn_image_0000002826631907.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T121148Z&HW-CC-Expire=31536000000&HW-CC-Sign=DA1612B8ADC3A22E16D1E707E0E45A62B4E2F06F77686CE4199A2F6873A1854A)

#### 开发步骤

1. 导入相关模块。
  ```
  import { HdsListItemCard, PrefixImage, SuffixSwitch} from '@kit.UIDesignKit';
  import { promptAction } from '@kit.ArkUI';
  ```
2. 创建HdsListItemCard组件，设置左边为Image，中间为Text，右边为Switch的场景。
  ```
  @Entry
  @Component
  struct Index {
    private scroller: ListScroller = new ListScroller();
  
    build() {
      Column() {
        List({ space: 10, scroller: this.scroller }) {
          ListItem() {
            HdsListItemCard({
              // A区图片
              prefixItem: new PrefixImage({
                image: $r('app.media.background'),
                onClick: () => {
                  promptAction.openToast({ message: 'left image' });
                }
              }),
              // B区文本
              textItem: {
                primaryText: {
                  text: 'Primary Text'
                },
                secondaryText: {
                  text: 'Secondary Text'
                },
                description: {
                  text: 'Description Text'
                }
              },
              // C区Switch
              suffixItem: new SuffixSwitch({
                isCheck: false,
                onChange: (num: boolean) => {
                  if (num) {
                    promptAction.openToast({ message: 'switch is true' });
                  } else {
                    promptAction.openToast({ message: 'switch is false' });
                  }
                }
              }),
              onClick: () => {
                promptAction.openToast({ message: 'hdslistitem' });
              }
            })
          }
        }
        .width('100%')
        .height('100%')
        .margin(10)
      }.backgroundColor(0x1a0a59f7).height('100%')
    }
  }
  ```
