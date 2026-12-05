---
title: "输入文件设置"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-celia/input-file-settings-0000002775710043
fileName: input-file-settings-0000002775710043
lang: cn
section: "开发与测试 > 小艺开放平台 > 小艺开放平台 > 云A2A模式Agent > 能力介绍"
updated: "2026-11-02 09:09:23"
---
# 输入文件设置

用于配置Agent接收用户输入文件（图片/文档）的能力。

**照片设置**

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d9/v3/gG53kHN9SuGZvGsH-PDIQA/zh-cn_image_0000002775790241.png?HW-CC-KV=V1&HW-CC-Date=20261205T121324Z&HW-CC-Expire=31536000000&HW-CC-Sign=EA51D003E629E5A344D396B94F6940085A1D9BB4EEC68418A614173993E65867)

**支持上传照片**：开启后，用户可发送本地图片。支持格式：JPEG、JPG、PNG、BMP、WEBP。

**支持拍摄**：开启后，用户可使用相机实时拍摄并发送。（注：该功能不支持在网页调试，需在真机上体验。）

**发送方式**：

- 直接发送：用户选择照片后立即发送。
- 进待发送区发送：用户可将照片放入待发送区，与文本等内容组合后一起发送。

**照片快捷指令配置**：可为待发送区的图片配置预设的快捷指令，方便用户快速发起特定对话。

**文件设置**

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/78/v3/50YgvVsuTk2B591JQ6Ux0Q/zh-cn_image_0000002746111092.png?HW-CC-KV=V1&HW-CC-Date=20261205T121324Z&HW-CC-Expire=31536000000&HW-CC-Sign=6FB198F346A53DBE376BCF4238DEE724827EFA4489E147B6C8E8E8AF5C98E561)

- 支持上传文件：开启后，用户可发送本地文档。支持格式：pdf、doc、docx、txt、ppt、pptx、xlsx、xls。
- 发送方式：支持“直接发送”或“进待发送区发送”，逻辑与照片设置相同。
- 文件快捷指令配置：可为待发送区的文件配置预设的快捷指令。

小艺APP内用户使用该Agent时的效果如下，可发送图片和文字。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8c/v3/6lq4mKUYTJGGJFjTB6Ashw/zh-cn_image_0000002778685675.png?HW-CC-KV=V1&HW-CC-Date=20261205T121324Z&HW-CC-Expire=31536000000&HW-CC-Sign=F6145B33098C579E8A67E1C7D65820ECD932167BDB9DC1056802A3EE0B7583D0)

小艺发给Agent Server的报文示例如下，详细的报文格式见[发起会话](https://developer.huawei.com/consumer/cn/doc/doccenter-celia/message-stream-0000002763022677)

```
{
  "conversationId": "66ab2b954ca241c89efe48882adf16db",
  "deviceId": "0181ec2d-cea6-793b-ab22-e974ab724c03",
  "id": "ff208583-1af3-4db1-91e7-2280eb8992f7&1&4a3c&0",
  "jsonrpc": "2.0",
  "method": "message/stream",
  "params": {
    "id": "ff208583-1af3-4db1-91e7-2280eb8992f7&1&4a3c&0",
    "message": {
      "kind": "message",
      "messageId": "ff208583-1af3-4db1-91e7-2280eb8992f7&1&4a3c&0",
      "parts": [
        {
          "kind": "text",
          "text": "查明天南京的天气"
        },
        {
          "file": {
            "name": "7148139e-3fc8-497f-8c9b-aa1d3d4fc03b.jpg",
            "fileId": "8f9cdb96-5729-42cd-aee8-369325ca70c8",
            "uri": "https://******",
            "mimeType": "image/jpeg"
          },
          "kind": "file"
        }
      ],
      "role": "user"
    },
    "sessionId": "66ab2b954ca241c89efe48882adf16db"
  },
  "sessionId": "ff208583-1af3-4db1-91e7-2280eb8992f7"
}
```
