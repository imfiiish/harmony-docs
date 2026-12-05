---
title: "A2A输出配置"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-celia/a2a-output-configuration-0000002775790161
fileName: a2a-output-configuration-0000002775790161
lang: cn
section: "开发与测试 > 小艺开放平台 > 小艺开放平台 > 云A2A模式Agent > 能力介绍"
updated: "2026-11-02 09:09:18"
---
# A2A输出配置

“A2A输出配置”可为Agent的输出增加“卡片”展示。卡片展示效果如下所示：

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b4/v3/pI2MuyttTeCRAbm202fzAA/zh-cn_image_0000002778685027.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T121324Z&HW-CC-Expire=31536000000&HW-CC-Sign=88118C44D38A07113864D9935B6D4E0BC3952E5347A10FB0026895611A4A1892)

**输出配置名称**：此处填写的名称必须与云侧Agent返回的绑卡数据中的cardName保持一致。云侧绑卡数据结构参考[卡片数据定义](https://developer.huawei.com/consumer/cn/doc/service/response-data-0000002505931382#section1776154905619)。

**输出配置描述**：描述卡片内容即可。

**输出参数**：根据云侧Agent返回的卡片数据信息进行配置，可在默认的cardData下面添加参数。

参数名称：云侧Agent返回参数的名称。

参数描述：描述该参数的含义。

参数类型：云侧Agent返回参数的类型，数据类型包含String、Integer、Boolean、Double、Object、Array和Float。

输出配置示例：

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6/v3/A8tz9gHvSRel6Q3zQMwrsA/zh-cn_image_0000002751190926.png?HW-CC-KV=V1&HW-CC-Date=20261205T121324Z&HW-CC-Expire=31536000000&HW-CC-Sign=01C70537B180DB76F3AE75CB0992C02E7CD4571F500FE17ADC114F851C1E499B)

Agent Server向Agent Client基于SSE协议推送结果示意：

```
{
  "jsonrpc": "2.0",
  "id": "learn-rpc-location-20260923-140551",
  "result": {
    "taskId": "learn-location-20260923-140551",
    "kind": "artifact-update",
    "append": false,
    "lastChunk": true,
    "final": true,
    "artifact": {
      "artifactId": "******",
      "parts": [
        {
          "kind": "text",
          "text": "当前位置为南京市，2026-09-24：白天小雨、夜间阴，气温 22～27°C，降水概率 50%，东风3级。"
        },
        {
          "kind": "data",
          "data": {
            "cardsInfo": [
              {
                "cardName": "weatherSummary",
                "cardData": {
                  "locationLabel": "南京市",
                  "dateLabel": "明天 · 09/24",
                  "temperature": "22～27°C",
                  "condition": "小雨",
                  "summary": "全天气温 · 最低～最高",
                  "detail": "降水概率 50% · 东风3级",
                  "weatherIcon": "{{icon的url地址}}"
                },
                "displayType": "EmbedMarkdown"
              }
            ]
          }
        }
      ]
    }
  }
}
```

**绑定卡片**：完成输出参数配置后，点击“编辑卡片”进入卡片选择页面。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/42/v3/iYAFzk0QSLup87OQKN0HVA/zh-cn_image_0000002749205820.png?HW-CC-KV=V1&HW-CC-Date=20261205T121324Z&HW-CC-Expire=31536000000&HW-CC-Sign=B983CA9322705840517F1FBF2DA60D5CB446B87AB5778AFB73F4E4E8E8FB8FFF)

进入绑卡页面后点击“我的卡片”，点击“+新增”创建卡片。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6a/v3/sy0FaXlhSuGaG3Y1zWBCTQ/zh-cn_image_0000002749045938.png?HW-CC-KV=V1&HW-CC-Date=20261205T121324Z&HW-CC-Expire=31536000000&HW-CC-Sign=0CB0FF79B89E3E49ACDCAF12B61F4D2D87DBC60BCBF8D788C0B24CFE04C6CC2B)

**创建卡片**：选择“标准创建”，输入卡片名称（自定义即可）和卡片描述后点击“新建”进入卡片编辑页面。卡片创建也可以采用AI生成的方式，具体参考[卡片](https://developer.huawei.com/consumer/cn/doc/doccenter-celia/development-card-0000002763006537)。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9d/v3/9A54h1EQSTScrWXIXh39Sw/zh-cn_image_0000002778685029.png?HW-CC-KV=V1&HW-CC-Date=20261205T121324Z&HW-CC-Expire=31536000000&HW-CC-Sign=B06E0D39AA1FE0F30B42E5E732AFFD1F7BA5542706EE37710FE91DB9D29138C4)

**编辑卡片**

**自定义变量**：进入卡片编辑页面后首先在变量页面进行添加变量，自定义变量名称，变量类型选择Object（必须与A2A输出配置保持一致），把卡片参数配置到默认值编辑框。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/52/v3/PoMOeDJRS0qaKsfJK1B5IA/zh-cn_image_0000002780912911.png?HW-CC-KV=V1&HW-CC-Date=20261205T121324Z&HW-CC-Expire=31536000000&HW-CC-Sign=C10AB672F979C23F6F8E4DB927EBD1525F315B4430D06892AA4CA9613086791D)

**卡片设计**：绑定好变量后在组件页面进行卡片设计，可以添加布局组件和基础组件（也可以在模板页面选择合适模板直接使用或者改造使用），添加完组件后，点击内容区的（x）可以进行变量绑定。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7e/v3/HZJnFQh7Rzy7LZbDhe2s7Q/zh-cn_image_0000002749205822.png?HW-CC-KV=V1&HW-CC-Date=20261205T121324Z&HW-CC-Expire=31536000000&HW-CC-Sign=BFF7D97F94E099324AD4F7697FEDB49F11364DE82A2062F2ADD9E5AF1507CE95)

此时，返回卡片绑定页面后，可以在“我的卡片”中看到自己已经发布的卡片。点击“添加”按钮，表示使用这张卡片承载Agent的答复结果。此处绑定变量的映射关系，就是绑定Agent的输出中，各个字段分别映射到卡片的哪些输入变量中。完成此处绑定后，运行态的数据关系就确定了。Agent返回的各个字段，按这个界面的绑定关系给卡片的输入变量，而卡片的输入变量与卡片上各个组件的绑定关系，是上面创作卡片时你设置的(x)决定的。有了这两层绑定关系，就可以做到Agent的输出呈现在卡片中。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/42/v3/K1lKyJmaQtyKGzOrewbr6A/zh-cn_image_0000002749045940.png?HW-CC-KV=V1&HW-CC-Date=20261205T121324Z&HW-CC-Expire=31536000000&HW-CC-Sign=9587084D97D087633F287041AD000317B53CF337C9B25B8B129D81F0484447C8)

**提示：**若修改卡片配置，需要在新版本卡片发布后，在绑卡页面点击“**立即升级**”后**保存**才可生效。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8f/v3/Vbypno8ZR9yjzMV02YDhNg/zh-cn_image_0000002778685031.png?HW-CC-KV=V1&HW-CC-Date=20261205T121324Z&HW-CC-Expire=31536000000&HW-CC-Sign=3A5CA37FCEB8968BF548EE38C85C7156C93B777589272C521040C27A41E365FC)

绑定卡片建议使用真机测试功能进行验证，以手机上的展示效果为准。
