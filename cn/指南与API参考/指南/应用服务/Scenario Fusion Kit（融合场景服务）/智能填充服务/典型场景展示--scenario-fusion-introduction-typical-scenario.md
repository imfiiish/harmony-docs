---
title: "典型场景展示"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/scenario-fusion-introduction-typical-scenario
fileName: scenario-fusion-introduction-typical-scenario
lang: cn
section: "指南与API参考 > 指南 > 应用服务 > Scenario Fusion Kit（融合场景服务） > 智能填充服务"
updated: "2026-11-30 07:07:42"
---
# 典型场景展示

如下展示两种智能填充的典型场景。

#### 实名购票场景

示例一：智能识别剪贴板内容，一键复制，一键填充。

剪贴板数据源推荐场景目前仅支持中文姓名和中文地址。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b8/v3/VeUo-bk4T-SiWp9yBZMf_w/zh-cn_image_0000002826632863.png?HW-CC-KV=V1&HW-CC-Date=20261205T121213Z&HW-CC-Expire=31536000000&HW-CC-Sign=43D4309D6BE2F4121C41C93660E18A2176C68FE354864536309BE7B6D3965BCC)

示例二：根据用户输入，智能关联设备上历史表单输入、华为账号等信息提供输入建议，一键填充。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/71/v3/8q4yWEpCQOmT036np4u8vA/zh-cn_image_0000002826512921.png?HW-CC-KV=V1&HW-CC-Date=20261205T121213Z&HW-CC-Expire=31536000000&HW-CC-Sign=871748E124878937DCF85EBA837876E9352C788022ECE11DE65A603BA9347593)

#### 填写收货地址场景

示例一：智能识别剪贴板内容，一键复制，一键填充。

剪贴板数据源推荐场景目前仅支持中文姓名和中文地址。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/71/v3/OfVCxylIQAyLEZ-89BU6eg/zh-cn_image_0000002798152926.png?HW-CC-KV=V1&HW-CC-Date=20261205T121213Z&HW-CC-Expire=31536000000&HW-CC-Sign=C1E43AD651BF8D7433197DE0986EA749C1759EF5C13EB3A07E0351291C08A35A)

示例二：根据用户输入，智能关联设备上历史表单输入、华为账号等信息提供输入建议，一键填充。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f8/v3/ipfBHOOsScSAi5UmWzI9rg/zh-cn_image_0000002797992998.png?HW-CC-KV=V1&HW-CC-Date=20261205T121213Z&HW-CC-Expire=31536000000&HW-CC-Sign=B535981CFAD36BFB971EDF675E72DBD200A6A4DFA09DB5C8CCD23787CC690774)

#### 示例代码

```
import { autoFillManager } from '@kit.AbilityKit';
import { hilog } from '@kit.PerformanceAnalysisKit';
import { BusinessError } from '@kit.BasicServicesKit';

@Entry
@Component
struct SmartFill {
  @State isClicked: boolean = false;

  build() {
// ...

      Column({ space: 5 }) {
        Row() {
          Text('昵称：').textAlign(TextAlign.End).width('25%')
          TextInput().width('75%').contentType(ContentType.NICKNAME).selectionMenuHidden(true)
        }

        Row() {
          Text('姓名：').textAlign(TextAlign.End).width('25%')
          TextInput().width('75%').contentType(ContentType.PERSON_FULL_NAME).selectionMenuHidden(true)
        }

        Row() {
          Text('手机号码：').textAlign(TextAlign.End).width('25%')
          TextInput().width('75%').contentType(ContentType.PHONE_NUMBER).selectionMenuHidden(true)
        }

        Row() {
          Text('邮箱：').textAlign(TextAlign.End).width('25%')
          TextInput().width('75%').contentType(ContentType.EMAIL_ADDRESS).selectionMenuHidden(true)
        }

        Row() {
          Text('身份证号：').textAlign(TextAlign.End).width('25%')
          TextInput().width('75%').contentType(ContentType.ID_CARD_NUMBER).selectionMenuHidden(true)
        }

        Row() {
          Text('地址：').textAlign(TextAlign.End).width('25%')
          TextInput().width('75%').contentType(ContentType.FORMAT_ADDRESS).selectionMenuHidden(true)
        }

        Button('保存')
          .onClick(() => {
            if (!this.isClicked) {
              // 主动触发保存历史表单输入。
              try {
                autoFillManager.requestAutoSave(this.getUIContext());
              } catch (err) {
                let e: BusinessError = err as BusinessError;
                hilog.error(0x0000, 'DemoTest', 'error: %{public}d %{public}s', e.code, e.message);
              }
              this.isClicked = true;
              // 设置超时时间以防止重复点击按钮保存历史表单输入。
              setTimeout(() => {
                this.isClicked = false;
              }, 1000);
              // 或者通过路由跳转其他页面触发保存历史表单输入。
              this.getUIContext().getRouter().pushUrl({
                url: 'pages/xxxxxx'
              });
            }
          })
          .width('50%')
      }
      .alignItems(HorizontalAlign.Center)
      .height('100%')
      .width('100%')
// ...
  }
}
```

- 智能填充在页面发生跳转的时候，或者手动触发保存逻辑的时候，方可触发保存表单逻辑。
- 剪贴板文本内容识别功能现已实现超过90%的准确率。尽管如此，我们认识到在特定场景下仍可能出现识别误差。为了提升填表数据的准确性，我们建议在关键环节引入增强校验。这些校验措施包括但不限于：
  1. 格式校验：自动检测输入格式，确保数据符合预设标准。
  2. 确认提示：在提交前通过弹窗提示用户再次确认信息，避免输入错误。
- 若在页面中也提供了弹窗提醒填充建议的功能，为避免弹窗冲突，建议将对应输入组件的[enableAutoFill](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-basic-components-textinput#enableautofill11)属性设置为"false"以关闭智能填充功能。
