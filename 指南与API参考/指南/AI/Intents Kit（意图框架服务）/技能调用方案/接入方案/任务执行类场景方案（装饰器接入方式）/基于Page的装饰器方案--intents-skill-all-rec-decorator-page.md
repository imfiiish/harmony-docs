---
title: "基于Page的装饰器方案"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/intents-skill-all-rec-decorator-page
fileName: intents-skill-all-rec-decorator-page
lang: cn
section: "指南与API参考 > 指南 > AI > Intents Kit（意图框架服务） > 技能调用方案 > 接入方案 > 任务执行类场景方案（装饰器接入方式）"
updated: "2026-11-30 07:04:26"
---
# 基于Page的装饰器方案

#### 概述

开发者使用@InsightIntentPage装饰器进行基于Page的意图声明，可快速将已有的Navigation页面接入意图框架，实现功能页面的拉起。

#### 约束说明

- 仅支持Navigation页面架构跳转。
- 该跳转不能有自定义上下文依赖，比如必须打开前置页面才能跳转，开发者需要进行验证，确认兜底策略。
- 跳转页面时，默认使用Navigation页面栈进行push，如果开发者需要实现其他跳转逻辑，则需要自行适配。

#### 开发示例

以购买电影票的意图为例，详细说明如下：

1. 装饰器添加位置：基于Page的装饰器需要添加在Entry页面组件上，建议在目标页面中进行声明。
  ```
  import { InsightIntentPage } from '@kit.AbilityKit';
  
  class PurchaseMovieTicketsParam {
    public cinema?: string = '';
    public film?: string = '';
    public time?: string = '';
  }
  
  @Builder
  export function purchaseMovieTicketsIntentPageBuilder(pageName: string, param: object) {
    PurchaseMovieTicketsIntentPage({ param: param });
  }
  
  @InsightIntentPage({
    intentName: 'PurchaseMovieTickets',
    domain: 'PurchaseTickets',
    intentVersion: '1.0.1',
    displayName: '购买电影票',
    llmDescription: '用于在线购买电影票，允许用户选择指定影院、电影和场次时间进行购票。在用户明确表达购票需求，且已提供所有必要信息（cinema, film, time）时使用。如果信息不全或者用户只是查询电影信息、放映时间或票价，不应调用此工具。',
    uiAbility: 'EntryAbility',
    pagePath: './ets/pages/MainPage',
    navDestinationName: 'PurchaseMovieTicketsIntentPage',
    parameters: {
      'type': 'object',
      'properties': {
        'cinema': {
          'type': 'string',
          'description': '目标影院名称，仅支持平台合作的影院'
        },
        'film': {
          'type': 'string',
          'description': '目标电影名称，需为当前上映或即将上映且在影院排片列表中的电影'
        },
        'time': {
          'type': 'string',
          'description': '放映时间，必须为未来的场次，且需为影院当天有效排片时间；时间格式应为\'YYYY-MM-DD HH:MM\'（例如\'2025-07-01 19:30\'）'
        }
      },
      'required': ['cinema', 'film', 'time']
    }
  })
  @Entry
  @Component
  struct PurchaseMovieTicketsIntentPage {
    param: PurchaseMovieTicketsParam = new PurchaseMovieTicketsParam();
    cinema: string = '';
    film: string = '';
    time: string = '';
    aboutToAppear(): void {
      this.cinema = this.param?.cinema ?? '';
      this.film = this.param?.film ?? '';
      this.time = this.param?.time ?? '';
    }
    build() {
      NavDestination(){
        Text(`${this.cinema} ${this.film} ${this.time}`)
          .fontSize(30)
          .fontWeight(FontWeight.Bolder)
      }
      .title('IntentPage')
      .width('100%')
    }
  }
  ```
2. 装饰器的字段说明以及示例：@InsightIntentPage字段以及具体说明如下。
  | 字段名称 | 类型 | 必选 | 说明 |
  | --- | --- | --- | --- |
  | intentName | string | 是 | 意图名称，最大长度：64。 |
  | domain | string | 是 | 意图所属的功能垂域。 |
  | intentVersion | string | 是 | 意图的版本号，用于兼容性管理。 |
  | displayName | string | 是 | 意图的展示名称，用于界面显示，最大长度：64。 |
  | llmDescription | string | 否 | 意图的描述，详细描述该意图可实现的能力，便于大模型理解并调用。 |
  | parameters | Record<string, object> | 否 | 意图参数定义，描述参数类型以及含义。 |
  | uiAbility | string | 否 | 页面依赖的UiAbility名，如果不传递默认使用EntryAbility。 |
  | pagePath | string | 是 | Navigation组件所在页面的路径，路径基于Module的根目录的相对路径。 |
  | navDestinationName | string | 否 | Navigation子页面名称，如果不填写，则跳转到pagePath指定的页面。 |
  为便于大模型理解和调用，相关参数定义需要遵照[自定义意图相关信息定义规范](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/intents-skill-all-rec-specification)。
3. 装饰器的添加方式：装饰器可以直接手动添加，同时也支持一键生成装饰器，建议使用后者，此方式需要安装相应插件，详细步骤如下。
  1. 打开CodeGenie插件：在DevEco Studio右侧边栏点击CodeGenie或输入快捷键Alt/Option+U，可以进入DevEco CodeGenie。若使用非最新版本的DevEco Studio，可通过[下载中心](https://developer.huawei.com/consumer/cn/download/deveco-codegenie)获取并使用相关功能，具体请参考[插件获取及安装](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-codegenie#section18337533718)。
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6b/v3/-g-9pZmoQD2asOVFY-ghqg/zh-cn_image_0000002797993166.png?HW-CC-KV=V1&HW-CC-Date=20261205T121217Z&HW-CC-Expire=31536000000&HW-CC-Sign=5D78CAB8AA84D8CD31E3FAA32BB078A9167039CD5D74C21E5978D70886E85283)
  2. 框选想要接入意图框架功能的代码。
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4e/v3/WX5tOrhJQru2oSKou5sL7A/zh-cn_image_0000002826633035.png?HW-CC-KV=V1&HW-CC-Date=20261205T121217Z&HW-CC-Expire=31536000000&HW-CC-Sign=9558BA31413FEE091E6B0A8F490C59E3B2411B5C5DD38409ED115997F09000EB)
  3. 在选中的代码块上右键CodeGenie > Insight Intent，选择适合的装饰器。
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b3/v3/ej9mUojISKuuKCXESerliA/zh-cn_image_0000002826513097.png?HW-CC-KV=V1&HW-CC-Date=20261205T121217Z&HW-CC-Expire=31536000000&HW-CC-Sign=CAC5A5FF8C333CB33E2C33818A9D901C20E7CAD5AF462A6FDCA657C1C209BA4F)
  4. 在DevEco CodeGenie对话框中对意图定义，功能，参数等进行描述。
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a3/v3/_szBW255TceVE-orFbQ5Fg/zh-cn_image_0000002798153096.png?HW-CC-KV=V1&HW-CC-Date=20261205T121217Z&HW-CC-Expire=31536000000&HW-CC-Sign=DEA7B497E29401B2674D7516206C2E54E55D876E51BB43970483B378E4C45CD4)
  5. 回车或者点击发送按钮，即可生成对应的装饰器内容。
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d5/v3/hKN3ZckPQyScBnCFqccb0w/zh-cn_image_0000002797993168.png?HW-CC-KV=V1&HW-CC-Date=20261205T121217Z&HW-CC-Expire=31536000000&HW-CC-Sign=953FC19559A32A0C8BADDACBAD80BA1FFE477C2AC75E72AD038667FA53FC027F)
  6. 将光标放置于要插入装饰器的位置，点击插入图标，即可在对应位置插入装饰器。
    插入前：
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/25/v3/l-UfmPBGQDy1AK5y_HotSw/zh-cn_image_0000002826633037.png?HW-CC-KV=V1&HW-CC-Date=20261205T121217Z&HW-CC-Expire=31536000000&HW-CC-Sign=38B1F5D029CCD1D42ACEAEC9CE05E214D87BE7216C09A120D3E2EF8D141F9D8D)
    插入后：
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ea/v3/BfSHW2nUTo2fw9Okv73F3A/zh-cn_image_0000002826513099.png?HW-CC-KV=V1&HW-CC-Date=20261205T121217Z&HW-CC-Expire=31536000000&HW-CC-Sign=CA1CB72CB5889EC97B88F3CB87AB5C78740592A2CEA600C70928943D2555AAFF)
