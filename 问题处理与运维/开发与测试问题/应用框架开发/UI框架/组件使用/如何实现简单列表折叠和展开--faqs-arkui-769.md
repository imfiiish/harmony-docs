---
title: "如何实现简单列表折叠和展开"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-arkui-769
fileName: faqs-arkui-769
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 应用框架开发 > UI框架 > 组件使用"
updated: "2026-10-27 10:02:14"
---
# 如何实现简单列表折叠和展开

#### 问题现象

如何实现列表项可折叠和展开，类似QT中TreeWidget组件的效果？

#### 效果预览

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/cf/v3/_w7JxQVCQuyyyEL9wKK87w/zh-cn_image_0000002628395806.gif?HW-CC-KV=V1&HW-CC-Date=20261205T121419Z&HW-CC-Expire=31536000000&HW-CC-Sign=FB3C562A568973EBD15F99076322740A9C8E232A5D8EB156B0D9E1D3B921E737)

#### 背景知识

- List组件包含一系列相同宽度的列表项。适合连续、多行呈现同类数据，子组件仅支持ListItem、ListItemGroup和自定义组件。
- TreeView作为一种分层显示的列表，适合显示嵌套结构。拥有父列表项和子列表项，可展开或折叠。用于效率型应用，如备忘录、电子邮件、图库中的侧边导航栏中。

#### 解决方案

- 方案一：可以使用TreeView组件实现简单树视图效果，可以对各节点项目新增、删除、重命名操作，推荐使用此方法。
- 方案二：可以直接使用List组件构建列表容器，列表ListItem子项中添加Button按钮绑定点击事件和条件判断实现折叠和展开效果。
  ```
  @Entry
  @Component
  struct ListTest {
    private arr: number[] = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14];
    @State isContentShow: boolean[] = new Array(15).fill(false);
    context: UIContext = this.getUIContext();
  
    build() {
      Column() {
        List({ initialIndex: 0 }) {
          ForEach(this.arr, (item: number, index: number) => {
            ListItem() {
              Column({ space: 10 }) {
                Row() {
                  Text(item.toString());
                  Button(this.isContentShow[index] ? '收起' : '展开')
                    .onClick(() => {
                      this.context.animateTo({
                        // 设置按钮收起展开动画效果
                        duration: 300,
                        onFinish: () => {
                          console.info('animation end');
                        }
                      }, () => {
                        this.isContentShow[index] = !this.isContentShow[index];
                      });
                    });
                }
                .padding({ left: 16, right: 16 })
                .width('100%')
                .justifyContent(FlexAlign.SpaceBetween);
  
                if (this.isContentShow[index]) { // 判断当前按钮为“收起”显示内容区域
                  Text('这是内容区域')
                    .backgroundColor('#33000000')
                    .textAlign(TextAlign.Center)
                    .width('100%')
                    .height(100);
                }
              }
              .backgroundColor('#FFFFFF')
              .width('100%')
              .padding({
                top: 12,
                bottom: 12
              })
              .margin({ top: 10 })
              .borderRadius(10);
            };
          }, (item: string) => item.toString());
        }
        .scrollBar(BarState.Off)
        .height('100%')
        .width('100%');
      }
      .backgroundColor('#F1F3F5')
      .padding(12);
    }
  }
  ```
