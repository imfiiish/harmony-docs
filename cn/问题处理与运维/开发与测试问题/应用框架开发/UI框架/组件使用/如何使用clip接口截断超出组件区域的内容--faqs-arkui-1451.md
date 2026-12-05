---
title: "如何使用clip接口截断超出组件区域的内容"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-arkui-1451
fileName: faqs-arkui-1451
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 应用框架开发 > UI框架 > 组件使用"
updated: "2026-10-27 10:03:17"
---
# 如何使用clip接口截断超出组件区域的内容

#### 问题现象

当设置AlbumPickerComponent组件高度为0时，为何会出现黑色区域？问题代码如下：

```
import {
  AlbumInfo, AlbumPickerComponent, AlbumPickerOptions, PickerColorMode
} from '@kit.MediaLibraryKit';

@Entry
@Component
struct ClipTheArea {
  albumPickerOptions: AlbumPickerOptions = new AlbumPickerOptions();

  private onAlbumClick(albumInfo: AlbumInfo): boolean {
    if (albumInfo?.uri) {
    }
    if (albumInfo?.albumName) {
    }
    return true;
  }

  aboutToAppear(): void {
    this.albumPickerOptions.themeColorMode = PickerColorMode.DARK;
  }

  build() {
    Row() {
      Column() {
        Scroll() {
          Column() {
            Column() {
              Text('组件1')
                .fontSize(20);
            }
            .justifyContent(FlexAlign.Center)
            .width('calc(100%- 32px)')
            .height('48%')
            .backgroundColor('#f1f3f5')
            .borderRadius(30)
            .margin({ bottom: 17, left: '16px', right: '16px' });

            Stack() {
              AlbumPickerComponent({
                albumPickerOptions: this.albumPickerOptions,
                onAlbumClick: (albumInfo: AlbumInfo): boolean => this.onAlbumClick(albumInfo),
              }).height(0).border({
                width: '1px',
                style: BorderStyle.Solid,
                color: Color.Red
              });
            }.height(0).border({
              width: '1px',
              style: BorderStyle.Solid,
              color: '#0A59F7'
            })
            .width('calc(100%- 32px)');

            Column() {
              Text('组件2')
                .fontSize(20);
            }
            .justifyContent(FlexAlign.Center)
            .width('calc(100%- 32px)')
            .height('48%')
            .backgroundColor('#f1f3f5')
            .borderRadius(30)
            .margin({ top: 17, left: '16px', right: '16px' });
          };
        }.height('100%');
      }
      .width('100%');
    }
    .height('100%');
  }
}
```

问题效果预览：

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ed/v3/CIUQEx0YSuqKxepYMY_O0Q/zh-cn_image_0000002628764164.png?HW-CC-KV=V1&HW-CC-Date=20261205T121422Z&HW-CC-Expire=31536000000&HW-CC-Sign=195427E050D515DB87D63A5970CB6D69FEB8787A31925DDD594866A92F7B615E)

#### 效果预览

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1d/v3/WDdjaHP4SUa51_2BglPOJQ/zh-cn_image_0000002658963483.png?HW-CC-KV=V1&HW-CC-Date=20261205T121422Z&HW-CC-Expire=31536000000&HW-CC-Sign=5F3F1BCA5FA695288FC3CB33CF21DD7A9524913E79C387F3A0E10D6CFC652153)

#### 背景知识

[clip](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-universal-attributes-sharp-clipping)：形状裁剪clip用于对组件进行裁剪、遮罩处理。其默认值为false表示不对子组件进行裁剪，设置为true可截断超出区域的内容。

#### 解决方案

在使用AlbumPickerComponent时，其内部嵌入的UIExtensionComponent组件会有一个默认高度，可以通过设置clip属性值为true来截断超出区域。示例代码如下：

```
import {
  AlbumInfo, AlbumPickerComponent, AlbumPickerOptions, PickerColorMode
} from '@kit.MediaLibraryKit';

@Entry
@Component
struct ClipTheArea {
  albumPickerOptions: AlbumPickerOptions = new AlbumPickerOptions();

  private onAlbumClick(albumInfo: AlbumInfo): boolean {
    if (albumInfo?.uri) {
    }
    if (albumInfo?.albumName) {
    }
    return true;
  }

  aboutToAppear(): void {
    this.albumPickerOptions.themeColorMode = PickerColorMode.DARK;
  }

  build() {
    Row() {
      Column() {
        Scroll() {
          Column() {
            Column() {
              Text('组件1')
                .fontSize(20);
            }
            .justifyContent(FlexAlign.Center)
            .width('calc(100%- 32px)')
            .height('48%')
            .backgroundColor('#f1f3f5')
            .borderRadius(30)
            .margin({ bottom: 17, left: '16px', right: '16px' });

            Stack() {
              AlbumPickerComponent({
                albumPickerOptions: this.albumPickerOptions,
                onAlbumClick: (albumInfo: AlbumInfo): boolean => this.onAlbumClick(albumInfo),
              }).height(0).border({
                width: '1px',
                style: BorderStyle.Solid,
                color: Color.Red
              })
                .clip(true); // 设置clip为true可截断超出区域的内容
            }.height(0).border({
              width: '1px',
              style: BorderStyle.Solid,
              color: '#0A59F7'
            })
            .width('calc(100%- 32px)');

            Column() {
              Text('组件2')
                .fontSize(20);
            }
            .justifyContent(FlexAlign.Center)
            .width('calc(100%- 32px)')
            .height('48%')
            .backgroundColor('#f1f3f5')
            .borderRadius(30)
            .margin({ top: 17, left: '16px', right: '16px' });
          };
        }.height('100%');
      }
      .width('100%');
    }
    .height('100%');
  }
}
```
