---
title: "如何实现类似其他平台popwindow弹窗效果"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-arkui-1591
fileName: faqs-arkui-1591
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 应用框架开发 > UI框架 > UI界面"
updated: "2026-10-27 03:21:13"
---
# 如何实现类似其他平台popwindow弹窗效果

#### 问题现象

如何实现类似其他平台popwindow弹窗效果？点击标题栏文字，下拉弹出对应的选择内容弹窗。

问题效果预览：

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d2/v3/1vlpjnQaSBS1_XtDr6udkw/zh-cn_image_0000002658849571.png?HW-CC-KV=V1&HW-CC-Date=20261205T121428Z&HW-CC-Expire=31536000000&HW-CC-Sign=BCC16BC5C08B4D526DC4861D134E1AFDC4CD92C1253FCC5993FBA8570768BCB8)

#### 效果预览

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/53/v3/b0XYuhw2SbyOI2UDo0Ao-w/zh-cn_image_0000002628770206.gif?HW-CC-KV=V1&HW-CC-Date=20261205T121428Z&HW-CC-Expire=31536000000&HW-CC-Sign=C7F67CBAE4F1145A71B25373A5FF6A88D9474115B73E44145915619A381E2D01)

#### 背景知识

[Popup弹窗](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-universal-attributes-popup)：给组件绑定Popup弹窗，并设置弹窗内容，交互逻辑和显示状态。

#### 解决方案

使用Popup弹窗可以实现类似其他平台popwindow弹窗效果。

```
@Component
@Entry
struct PopupDemoForPopWindow {
  private arr: string[] =
    ['全部', '三元区', '沙县区', '明溪县', '清流县', '宁化县', '大田县', '尤溪县', '将乐县', '泰宁县', '建宁县',
      '永安市'];
  private arrTitle: string[] = ['区县', '全部', '开始时间', '结束时间'];
  @State handlePopup: boolean = false;

  @Builder
  OverlayNode() {
    Column() {
    }.width('100%').height('100%').alignItems(HorizontalAlign.Center)
    .backgroundColor('rgba(0,0,0,0.2)');
  }

  @Builder
  CustomItem(str: string) {
    Column() {
      Text(str)
        .fontColor(Color.Red)
        .width(80)
        .height(50);
    }
    .width('100%');
  }

  @Builder
  customDialogBuilder() {
    Flex({ direction: FlexDirection.Row, wrap: FlexWrap.Wrap }) {
      ForEach(this.arr, (item: string) => {
        Text(item).height(40).onClick(() => {
          this.handlePopup = !this.handlePopup;
        }).width('25%').textAlign(TextAlign.Center);
      });
    }
    .width('100%')
  }

  build() {
    Column() {
      Line()
        .width('100%')
        .height(1)
        .bindPopup(this.handlePopup, {
          builder: this.customDialogBuilder(),
          enableArrow: false,
          radius: 0,
          width: '100%',
          targetSpace: 39,
          onStateChange: (e) => {
            if (!e.isVisible) {
              this.handlePopup = false;
            }
          }
        });
      Row() {
        Flex({ direction: FlexDirection.Row, wrap: FlexWrap.Wrap }) {
          ForEach(this.arrTitle, (item: string, index: number) => {
            Text(item).height(60)
              .onClick(() => {
                if (index === 0) {
                  this.handlePopup = !this.handlePopup;
                }
              })
              .width('25%').textAlign(TextAlign.Center);
          });
        };
      }
      .backgroundColor('#F2F2F2')
      .height(40);

      Stack() {
        Column() {
          Text('我是内容');
        };

        Column() {
        }
        .width('100%')
        .height('100%')
        .alignItems(HorizontalAlign.Center)
        .backgroundColor('rgba(0,0,0,0.2)')
        .visibility(this.handlePopup === false ? Visibility.Hidden : Visibility.Visible);
      };
    }
    .backgroundColor(Color.White)
    .width('100%')
    .height('100%');
  }
}
```
