---
title: "UX样式或效果的变更"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-release-notes/changelogs-ux-b112
fileName: changelogs-ux-b112
lang: cn
section: "版本说明 > HarmonyOS版本 > 更多版本 > 历史版本 > 5.0.1(13) > OS平台能力 > OS平台行为变更说明 > HarmonyOS 5.0.1(13) Release引入的行为变更"
updated: "2026-11-30 09:44:26"
---
# UX样式或效果的变更

#### Tabs组件底部页签默认高度由52vp变更为48vp

**变更原因**

Tabs组件底部页签默认高度由52vp调整到48vp，优化用户体验。

**变更影响**

此变更涉及应用适配。

变更前：设置BottomTabBarStyle样式且vertical属性为false时，barHeight的默认值为52vp。

变更后：设置BottomTabBarStyle样式且vertical属性为false时，barHeight的默认值为48vp。

| 变更前 | 变更后 |
| --- | --- |
| ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/17/v3/-vO8ci7fRty6Wse4jjR1ZA/zh-cn_image_0000002411206108.png?HW-CC-KV=V1&HW-CC-Date=20261205T121117Z&HW-CC-Expire=31536000000&HW-CC-Sign=D36D084E0C6A2D5327A5A72DE49CF4894224C90E9CECA75FD934F481BFEF3F42) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5c/v3/7HaaV0DcT8WOPJPYwJhVUg/zh-cn_image_0000002444645301.png?HW-CC-KV=V1&HW-CC-Date=20261205T121117Z&HW-CC-Expire=31536000000&HW-CC-Sign=AF07646E19425C948938543EBDDCB8585CEBA2266771A27E1387EAE45DE26733) |

**起始API Level**

11

**变更的接口/组件**

barHeight

**适配指导**

若发现组件高度变化导致界面内容出现留白，可通过修改内容区高度或自适应内容区高度。

若组件高度发生变化，开发者期望保持原有高度样式。示例如下：

```
@Entry
@Component
struct barHeightTest {
  build() {
    Column() {
      Tabs() {
        TabContent() {
          Column().width('100%').width('100%').height('100%').backgroundColor(Color.Pink)
        }
        .tabBar(new BottomTabBarStyle($r('sys.media.ohos_app_icon'), "Pink"))

        TabContent() {
          Column().width('100%').width('100%').height('100%').backgroundColor(Color.Green)
        }
        .tabBar(new BottomTabBarStyle($r('sys.media.ohos_app_icon'), "Green"))
      }
      .barHeight(52)
    }
  }
}
```

#### 画布组件在绘制文本时设置globalCompositeOperation、fillStyle和globalAlpha属性的效果变更

**变更原因**

使用画布组件（CanvasRenderingContext2D和OffscreenCanvasRenderingContext2D）进行文本绘制时，设置globalCompositeOperation属性和pattern样式的fillStyle属性无效；设置带透明度颜色的fillStyle属性，同时设置globalAlpha属性，文本的透明度仅由globalAlpha决定，不考虑fillStyle属性的颜色透明度。导致绘制效果与W3C标准存在差异，因此需要变更绘制行为。

**变更影响**

此变更已做版本隔离，变更仅在应用的targetSdkVersion设置为大于等于5.0.1(13)时生效。

变更前：CanvasRenderingContext2D和OffscreenCanvasRenderingContext2D的globalCompositeOperation属性与fillStyle属性设置的pattern样式在绘制文本时不生效；fillStyle属性设置带透明度颜色并设置globalAlpha属性时，fillText绘制文本的透明度为globalAlpha属性值。

变更后：CanvasRenderingContext2D和OffscreenCanvasRenderingContext2D的globalCompositeOperation属性与fillStyle属性设置的pattern样式在绘制文本时生效；fillStyle属性设置带透明度颜色并设置globalAlpha属性时，fillText绘制文本的透明度为颜色透明度×globalAlpha。

| 使用场景 | 变更前 | 变更后 |
| --- | --- | --- |
| globalCompositeOperation与fillText组合使用 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ba/v3/RwYsMueZTUyKvW32Am398Q/zh-cn_image_0000002444645289.png?HW-CC-KV=V1&HW-CC-Date=20261205T121117Z&HW-CC-Expire=31536000000&HW-CC-Sign=B72ACA06C245AA05FB32CE8FCC5E3E42CCE8C56542B114F7646FF7FB1047D1F3) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/93/v3/XGkaoAeuRoK-nJfSn6Z5Vw/zh-cn_image_0000002444725405.png?HW-CC-KV=V1&HW-CC-Date=20261205T121117Z&HW-CC-Expire=31536000000&HW-CC-Sign=B68C83A5E4F640F760218A9D998B4E379B2BABEAA3DB0BBB068D40D7B902BBEB) |
| fillStyle设置pattern样式与fillText组合使用 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e2/v3/s879bhwNTUCZaDiva5hTqg/zh-cn_image_0000002411046260.png?HW-CC-KV=V1&HW-CC-Date=20261205T121117Z&HW-CC-Expire=31536000000&HW-CC-Sign=9572BEAE5A9D4FFC7C5385481F665CD69F2B8D0B0D44A715608F358CF747A7D9) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2c/v3/91mVV3lvRYe65c2m4_m9UA/zh-cn_image_0000002444725461.png?HW-CC-KV=V1&HW-CC-Date=20261205T121117Z&HW-CC-Expire=31536000000&HW-CC-Sign=A5E7899016D70AA0FBD4B9CFB3BCD41BCAB3A23AE9FE90146EA1ECC92CFE2550) |
| globalAlpha设置透明度，fillStyle设置带透明度颜色，与fillText组合使用 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/46/v3/zklnDx6TTK65nypk76OCOA/zh-cn_image_0000002411046304.png?HW-CC-KV=V1&HW-CC-Date=20261205T121117Z&HW-CC-Expire=31536000000&HW-CC-Sign=ACF3CA3C4586F20420AE22C6B890EA08B9009DB2AEE793CED3B4EAFD69835EF7) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2b/v3/X8ae5zKITlOJFF2KLW9U0A/zh-cn_image_0000002411206180.png?HW-CC-KV=V1&HW-CC-Date=20261205T121117Z&HW-CC-Expire=31536000000&HW-CC-Sign=69FA2225B380845E3E1BAB4742CA0EA0B1D2760C21379DF83C193E02C3EB1A2B) |

**起始API Level**

8

**变更的接口/组件**

CanvasRenderingContext2D和OffscreenCanvasRenderingContext2D的fillText和strokeText接口。

**适配指导**

若希望在绘制文本时globalCompositeOperation属性保持默认值，需在fillText/strokeText方法前声明context.globalCompositeOperation = 'source-over'；若希望pattern样式在绘制文本时不生效，需在fillText方法前指定所需的fillStyle；若希望文本透明度不受fillStyle颜色透明度的影响，需将fillStyle设置为不透明颜色。

示例：

```
// xxx.ets
@Entry
@Component
struct FillText {
  private settings: RenderingContextSettings = new RenderingContextSettings(true)
  private context: CanvasRenderingContext2D = new CanvasRenderingContext2D(this.settings)
  private img:ImageBitmap = new ImageBitmap("common/images/icon.jpg")
  build() {
    Flex({ direction: FlexDirection.Column, alignItems: ItemAlign.Center, justifyContent: FlexAlign.Center }) {
      Canvas(this.context)
        .width('100%')
        .height('100%')
        .onReady(() =>{
          this.context.font = '30vp sans-serif'
          this.context.fillStyle = 'rgb(227, 248, 249)'
          this.context.fillRect(0, 0, 150, 150)
          this.context.fillStyle = 'rgb(39, 135, 217)'
          this.context.globalCompositeOperation = 'xor' // 设置globalCompositeOperation为'xor'模式
          this.context.fillText('Hello World', 50, 50) // 生效'xor'模式
          this.context.globalCompositeOperation = 'source-over' // 设置globalCompositeOperation为默认值
          this.context.fillText('Hello World', 50, 150) // 生效'source-over'模式
          let pattern = this.context.createPattern(this.img, 'repeat')
          if (pattern) {
            this.context.fillStyle = pattern // 设置fillStyle为pattern样式
          }
          this.context.fillText('Hello World', 50, 250) // 生效pattern样式
          this.context.fillStyle = '#88FF0000' // 设置fillStyle为带透明度颜色
          this.context.globalAlpha = 0.5 // 设置画布透明度
          this.context.fillText('Hello World', 50, 350) // 透明度为颜色透明度×globalAlpha
        })
    }
    .width('100%')
    .height('100%')
  }
}
```

#### NavDestination的Dialog模式默认支持系统动画

**变更原因**

NavDestination的Dialog模式支持系统动画。

**变更影响**

此变更已做版本隔离，变更仅在应用的targetSdkVersion设置为大于等于5.0.1(13)时生效。

变更前：NavDestination的Dialog模式，无系统默认动画。

变更后：NavDestination的Dialog模式，默认带有系统转场动画。

| 变更前 | 变更后 |
| --- | --- |
| ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4d/v3/rIWK-J7CTa-87IWxrWDeYA/zh-cn_image_0000002430747862.gif?HW-CC-KV=V1&HW-CC-Date=20261205T121117Z&HW-CC-Expire=31536000000&HW-CC-Sign=D3E49D0F8FF2F9E792C1DC118E3639139A57606A59E77DD2A6998786EA7D4FC0) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a0/v3/DomZk1RBSwCZY4cDrsVi0w/zh-cn_image_0000002464114981.gif?HW-CC-KV=V1&HW-CC-Date=20261205T121117Z&HW-CC-Expire=31536000000&HW-CC-Sign=8B8A337453FD32546D7336026D435068918B448CBFA63D593EEAB9B977F64F13) |

**起始API Level**

9

**变更的接口/组件**

NavDestination

**适配指导**

开发者可以通过在pop与push接口中设置false关闭NavDestination的系统默认动画。

示例：

```
@Entry
@Component

struct NavigationDemo {
	@State pageInfos: NavPathStack = new NavPathStack();

	@Builder
	pageOneTmp() {
		NavDestination() {
          Text("This is a sample")
            .fontSize(50)
		}
		.title("PageOne")
		.mode(NavDestinationMode.DIALOG)
    .backgroundColor(Color.Blue)
	}

	@Builder
	PageMap(name: string, param: object) {
		if (name === 'pageOne') {
			this.pageOneTmp()
		}
	}

	build() {
		Column({ space: 10 }) {
			Button('Pop Dialog')
			.onClick(() => {
				// Set true to enable system animations, or set false to disable system animations.
				this.pageInfos.pop(true)
			})
			Button('Push Dialog')
			.onClick(() => {
				// Set true to enable system animations, or set false to disable system animations.
				this.pageInfos.pushPath({ name: 'pageOne' }, true)
			})
			Navigation(this.pageInfos) {
				Column({ space: 10 }) {
					Text("This is navigation").fontSize(60).align(Alignment.Center)
				}
			}
			.height(500)
			.backgroundColor(Color.Grey)
			.navDestination(this.PageMap)
		}.height(50)
	}
}
```
