---
title: "如何实现图片模糊效果"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/arkgraphics2d-kit-faq-0001
fileName: arkgraphics2d-kit-faq-0001
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 图形开发 > 2D图形（ArkGraphics 2D） > 常见问题"
updated: "2026-10-27 03:02:19"
---
# 如何实现图片模糊效果

**Q：HarmonyOS如何设置组件内容高斯模糊效果，或修改图片像素数据实现高斯模糊效果，如为图片设置高斯模糊？**

**A**：

- 方案一：blur()方法可设置组件内容模糊，foregroundBlurStyle()方法可设置组件的图片内容模糊。具体代码示例如下：
  ```
  @Entry
  @Component
  struct PictureGaussianBlur1 {
    build() {
      Column() {
        Text('Thin Material').fontSize(30).fontColor(Color.Black)
          .blur(5); // 通过blur设置组件内容模糊，当前组件添加内容模糊效果，入参为模糊半径，模糊半径越大越模糊，为0时不模糊
        Image($r('app.media.startIcon'))
          .width(300)
          .height(350)
          .foregroundBlurStyle(BlurStyle.Thin,
            {
              colorMode: ThemeColorMode.LIGHT,
              adaptiveColor: AdaptiveColor.DEFAULT,
              scale: 1.0
            }); // 通过foregroundBlurStyle给图片设置内容模糊
      }
      .height('100%')
      .width('100%');
    }
  }
  ```
  实现效果如下：
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/fd/v3/00E8KwTlTkOfNO04zkFHqQ/zh-cn_image_0000002762492350.png?HW-CC-KV=V1&HW-CC-Date=20261205T121445Z&HW-CC-Expire=31536000000&HW-CC-Sign=F6C98E3D1B35A902064E1B1F3D6FAB4BFE6647DB8F8A7AEC53FDA4E7FB07494F)
  - 方案二：使用图片编解码创建新的PixelMap实例对象，并通过创建一个图像效果实例Filter，将高斯模糊效果添加到效果链表当中，最后使用getEffectPixelMap获取已添加链表的源图像，示例代码如下：
    ```
    import { image } from '@kit.ImageKit';
    import { effectKit } from '@kit.ArkGraphics2D';
    
    @Entry
    @Component
    struct PictureGaussianBlur2 {
      @State pixelMap: image.PixelMap | null = null;
      uiContext = this.getUIContext().getHostContext();
    
      CreatePixelMap() {
        // 资源文件中获取图片
        this.uiContext?.resourceManager.getMediaContent($r('app.media.startIcon').id)
          .then((data) => {
            let arrayBuffer = data.buffer.slice(data.byteOffset, data.byteLength + data.byteOffset);
            let imageSource: image.ImageSource = image.createImageSource(arrayBuffer);
            imageSource.getImageInfo((err, value) => { // 此处的value单位是像素px
              if (err) {
                return;
              }
              let opts: image.InitializationOptions =
                { editable: true, pixelFormat: 3, size: { height: value.size.height, width: value.size.width } };
              imageSource.createPixelMap(opts, (err, pixelMap) => {
                let radius = 5;
                effectKit.createEffect(pixelMap).blur(radius).getEffectPixelMap().then((pixel) => {
                  // 创建一个pixelMap存放数据用于组件展示
                  this.pixelMap = pixel;
                });
              });
            });
          });
      }
    
      build() {
        Column() {
          Image(this.pixelMap ? this.pixelMap : $r('app.media.startIcon'))
            .width(300)
            .height(350);
    
          Button('加强模糊效果')
            .onClick(() => {
              this.CreatePixelMap();
            })
            .margin({ top: 45 });
        }
        .justifyContent(FlexAlign.Center)
        .height('100%')
        .width('100%');
      }
    }
    ```
    实现效果图如下：
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5a/v3/ieRBOMqfSViFqYwWP7rz-Q/zh-cn_image_0000002792011127.png?HW-CC-KV=V1&HW-CC-Date=20261205T121445Z&HW-CC-Expire=31536000000&HW-CC-Sign=167DA14E0D1C1B124FB5F15E96BAFBDEB24EA211AED099CB1625448766B66007)
