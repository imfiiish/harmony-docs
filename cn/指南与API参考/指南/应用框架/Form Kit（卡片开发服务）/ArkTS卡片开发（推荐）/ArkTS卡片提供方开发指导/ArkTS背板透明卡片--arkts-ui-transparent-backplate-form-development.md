---
title: "ArkTS背板透明卡片"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/arkts-ui-transparent-backplate-form-development
fileName: arkts-ui-transparent-backplate-form-development
lang: cn
section: "指南与API参考 > 指南 > 应用框架 > Form Kit（卡片开发服务） > ArkTS卡片开发（推荐） > ArkTS卡片提供方开发指导"
updated: "2026-11-30 07:11:42"
---
# ArkTS背板透明卡片

从API version 22开始，Form Kit提供卡片背板元素透明显示的能力，满足更丰富的UI设计以及美观诉求。

示例效果请以真机运行为准，当前不支持DevEco Studio预览器。

#### 约束和限制

1. 非透明区域要求大于等于10%，不能有大面积全透明，让用户误以为此区域没有卡片的UI设计和实现。
2. 为保障卡片内容和文字清晰可见，建议根据加卡时系统告知的推荐颜色值来显示文字。

#### 开发准备

#### 透明卡片开放能力申请

因为背板透明卡片仅使用于符合UI规范以及声明使用的场景，不允许对用户隐藏卡片显示或者功能按钮的恶意设计，所以需要开发者申请上架开放能力。

因此在应用调试或发布时，必须使用[手动签名](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-signing-manual)，并在手动签名[申请Profile](https://developer.huawei.com/consumer/cn/doc/doccenter-getting-started/agc-help-debug-profile-0000002248181278)过程中[创建HarmonyOS应用](https://developer.huawei.com/consumer/cn/doc/doccenter-getting-started/agc-help-create-app-0000002247955506)，创建应用时参考如下指导为应用接入开放能力。

1. 登录AppGallery Connect，选择“开发与服务”。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/51/v3/Kw1WrRqASeK_2KWyC8VaIw/zh-cn_image_0000002797991954.png?HW-CC-KV=V1&HW-CC-Date=20261205T121148Z&HW-CC-Expire=31536000000&HW-CC-Sign=8C1347D6494D50B6F5003E53C69BFF7DBC501BF96133502421C906CDE56606FF)
2. 在项目列表中找到您的项目，并点击选择需开启开放能力的应用/元服务。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c3/v3/QtGKmXiaRaKzHEl-FbELmg/zh-cn_image_0000002826631823.png?HW-CC-KV=V1&HW-CC-Date=20261205T121148Z&HW-CC-Expire=31536000000&HW-CC-Sign=57B9A9C04CAF409115ABA8D6690C5B6EBA5D2851524D0636BCADE1EAD119202C)
3. 在“开放能力管理”页面，点击背板透明卡片对应的申请按钮。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/43/v3/DRMFLBwkT9W5NVyqL3qyGg/zh-cn_image_0000002826511883.png?HW-CC-KV=V1&HW-CC-Date=20261205T121148Z&HW-CC-Expire=31536000000&HW-CC-Sign=E9332137A23A15A04B2B509AA294B7FC54330E01750F5D965F3265DA51D6A083)
4. 在“新建业务申请”窗口填写申请信息，然后点击“提交”。申请原因：必填，包括应用介绍、使用场景、申请用途，不超过256个字符。上传附件：必填，提供对应卡片UI设计释义材料，仅可上传1个附件，大小不超过500MB。支持文本、表格、图片、视频、压缩包格式。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5a/v3/V1ABPO6KTIK28Vq9b19qpQ/zh-cn_image_0000002798151884.png?HW-CC-KV=V1&HW-CC-Date=20261205T121148Z&HW-CC-Expire=31536000000&HW-CC-Sign=A97C9EFFAC3ED65A116B06059C15D8FEF867048A1A7B946BDCF7C36B8B754E87)
5. 返回“开放能力管理”页面，原“申请”按钮变为“申请中”，1-3个工作日反馈申请结果。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3f/v3/2q0oK9TYTqGHnxqEvHoOww/zh-cn_image_0000002797991956.png?HW-CC-KV=V1&HW-CC-Date=20261205T121148Z&HW-CC-Expire=31536000000&HW-CC-Sign=2272810FA1BE4BFA88A3BC6C49641B1A9E6DD0D4D2547963C42097833460F23B)
6. 申请审批通过后，互动中心会发送通知给您，同时“申请中”按钮会变为置灰显示的“申请”。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ba/v3/h6XZb_-oSoyr9WYImCnv-w/zh-cn_image_0000002826631825.png?HW-CC-KV=V1&HW-CC-Date=20261205T121148Z&HW-CC-Expire=31536000000&HW-CC-Sign=CB70883D2727E0306A316012D443E6E0ED78C3993218563B6011395F2437EF50)
7. 能力申请通过后，勾选背板透明卡片的能力开关，点击右上角“保存”。至此，您的应用已成功接入开放能力。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f7/v3/31U4OAEpQCiGn2_2Ync9vA/zh-cn_image_0000002826511885.png?HW-CC-KV=V1&HW-CC-Date=20261205T121148Z&HW-CC-Expire=31536000000&HW-CC-Sign=472CDE3A2BD6461CEC8815C96C3ECBF6E9E38BEBE8091DD8E3F7D40883FC6751)

#### 开发步骤

下面给出示例，实现背板透明卡片功能。

1. [创建卡片](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/arkts-ui-widget-creation)。
2. 配置背板透明卡片。
  在form_config.json配置文件中，背板透明卡片必须配置transparencyEnabled字段为true。具体参考[配置文件字段说明](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/arkts-ui-widget-configuration#配置文件字段说明)。
  ```
  // entry/src/main/resources/base/profile/form_config.json
  
  {
    "forms": [
      {
          "name": "widget",
          "displayName": "$string:widget_display_name",
          "description": "$string:widget_desc",
          "src": "./ets/widget/pages/WidgetCard.ets",
          "uiSyntax": "arkts",
          "window": {
              "designWidth": 720,
              "autoDesignWidth": true
          },
          "isDynamic": true,
          "isDefault": true,
          "updateEnabled": false,
          "scheduledUpdateTime": "10:30",
          "updateDuration": 1,
          "defaultDimension": "2*2",
          "transparencyEnabled": true,
          "supportDimensions": [
              "2*2"
          ]
      }
    ]
  }
  ```
3. 设置背板透明卡片字体反色。
  在WidgetCard.ets卡片布局文件中，实现默认卡片反色字体颜色设置。
  ```
  // entry/src/main/ets/widget/pages/WidgetCard.ets
  const TAG: string = 'WidgetCard';
  
  @Entry
  @Component
  export struct WidgetCard {
    readonly title: string = '已配置form_config为true三方透明卡片';
    readonly actionType: string = 'router';
    readonly abilityName: string = 'EntryAbility';
    readonly message: string = 'add detail';
    readonly fullWidthPercent: string = '100%';
    readonly fullHeightPercent: string = '100%';
  
    // 获取反色信息
    @LocalStorageProp('textColor') @Watch('getTextColor') textColor: string = '#00ff00';
  
    build() {
      Row() {
        Column() {
          Text(this.title)
            .fontSize('20vp')
            .fontWeight(FontWeight.Medium)
            .fontColor(this.textColor)
        }
        .width(this.fullWidthPercent)
      }
      .height(this.fullHeightPercent)
      .backgroundColor(Color.Transparent)
      .onClick(() => {
        postCardAction(this, {
          action: this.actionType,
          abilityName: this.abilityName,
          params: {
            message: this.message
          }
        });
      })
    }
  
    private getTextColor(): void {
      console.info(TAG, `this.textColor = ${this.textColor}`);
    }
  }
  ```
  在卡片Ability生命周期EntryFormAbility.ets文件中，实现反色字体颜色更新。
  ```
  // entry/src/main/ets/entryformability/EntryFormAbility.ets
  import { formBindingData, FormExtensionAbility, formInfo, formProvider } from '@kit.FormKit';
  import { Want } from '@kit.AbilityKit';
  
  const TAG: string = 'ServiceEntryFormAbility';
  
  export default class EntryFormAbility extends FormExtensionAbility {
    onAddForm(want: Want) {
      console.info(TAG, 'onAddForm', JSON.stringify(want));
      let textColor: string = '#707070';
      let formData: Record<string, string> = {};
      if (want && want.parameters) {
        // 获取反色信息
        let testColorJsonStr = want.parameters[formInfo.FormParam.HOST_BG_INVERSE_COLOR_KEY] as TextColor;
        if (!testColorJsonStr) {
          console.error(TAG, `no host_bg_inverse_color in want parameters`);
        } else {
          textColor = testColorJsonStr.mTextColor;
          formData['textColor'] = textColor;
        }
      }
  
      return formBindingData.createFormBindingData(formData);
    }
  
    onCastToNormalForm(formId: string) {}
  
    onUpdateForm(formId: string, wantParams?: Record<string, Object>) {
      console.info(TAG, 'onUpdateForm', JSON.stringify(wantParams));
      let textColor: string = '#707070';
      if (wantParams) {
        let testColorJsonStr = wantParams[formInfo.FormParam.HOST_BG_INVERSE_COLOR_KEY] as TextColor;
        console.info(TAG, `onUpdate typeof testColorJsonStr = ${JSON.stringify(testColorJsonStr)}`);
        // 获取反色信息
        if (!testColorJsonStr) {
          console.error(TAG, `no host_bg_inverse_color in wantParams parameters`);
          return;
        } else {
          textColor = testColorJsonStr.mTextColor;
        }
      }
  
      let formMsg: Record<string, string> = {
        'textColor': textColor
      };
  
      let formData: formBindingData.FormBindingData = formBindingData.createFormBindingData(formMsg);
      formProvider.updateForm(formId, formData).then((succ) => {
        console.info(TAG,`succ = ${JSON.stringify(succ)}`);
      }).catch((fail :Error) => {
        console.info(TAG,`err = ${JSON.stringify(fail)}`);
      })
  
    }
  
    onFormEvent(formId: string, message: string) {}
  
    onRemoveForm(formId: string) {}
  
    onAcquireFormState(want: Want) {
      return formInfo.FormState.READY;
    }
  }
  
  interface  TextColor {
    mTextColor: string;
    mWallpaperType: number;
  }
  ```
4. 在应用调试或发布时，进行[手动签名](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-signing-manual)后运行。
5. 用户可在卡片中心-卡片管理页面，点击“添加至桌面”，此时在桌面即可看到新添加的背板透明卡片。结果示例如下。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/74/v3/n9FiwvtSQPW5Xxq2xh7v6Q/zh-cn_image_0000002798151886.gif?HW-CC-KV=V1&HW-CC-Date=20261205T121148Z&HW-CC-Expire=31536000000&HW-CC-Sign=C37ECD9E412ABD005093F768A6713F749F100D46DA497C3146CBACC27E60BF6D)
