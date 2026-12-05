---
title: "原生操控"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-celia/agent2agent-native-control-0000002735764874
fileName: agent2agent-native-control-0000002735764874
lang: cn
section: "开发与测试 > 小艺开放平台 > 小艺开放平台 > 端A2A模式Agent > 协议规范 > 端A2A协议消息指令定义 > 消息指令定义"
updated: "2026-11-02 09:09:58"
---
# 原生操控

#### 原生操控

Agent识别到特定意图后，可以根据应用是否在前台通过不同方式进行原生操控，实现应用自主进行瞬时操控并伴随对话体验。

#### 场景一：目标应用不在前台

Agent识别到需要原生操控，且目标应用不在前台时，需要下发一个state为TASK_STATE_WORKING的中间帧，其中的message.parts[]包括data.jump和text，data.jump.overlayMode应设为capsule。小艺接收到后会根据data.jump中指定的方式跳转，并根据data.jump.overlayMode将小艺变为对应的onApp形态，同时text内容将在状态胶囊中展示。

这种情况下，胶囊只展示过程信息，不展示正文。但是若Agent下发了正文，点击胶囊将其展开为半屏态后仍然能展示。另外，手动将胶囊态展开成半屏态后无法再收缩。

```
{
     "jsonrpc":"2.0",
     "id":"req-001",
     "result":{
         "statusUpdate":{
             "taskId":"task-9e1b4d5f-0001",
             "contextId":"ctx-session-xyz",
             "status":{
                 "state":"TASK_STATE_WORKING",
                 "message":{
                     "role":"ROLE_AGENT",
                     "messageId":"msg-001",
                     "parts":[{
                             "data":{
                                 "jump":{
                                     "overlayMode":"capsule",
                                     "deepLink":{
                                         "url":"example://service",
                                         "appName":"示例应用",
                                         "appPackage":"com.example.app"
                                     }
                                 }
                             }
                         },{
                             "text":"正在打开页面",
                             "mediaType":"text/plain"
                         }
                     ]
                 },
                 "timestamp":"2026-03-24T10:00:01.000Z"
             }
         },
         "metadata":{
             "traceId":"trace-7f8a2b3c-0001",
             "agentId":"agent-example-001",
             "agentVersion":"1.2.0"
         }
     }
 }
```

#### 场景二：目标应用在前台

目标应用在前台时，打开小艺以onApp发送query后，小艺会进入收音思考态。此时Agent会接收到小艺发送的query，若识别到是原生操控的意图，则Agent在发送TASK_STATE_SUBMITTED后，接着发送一个displayPanel指令，表示想要小艺呈现的形态，同时发送TASK_STATE_INPUT_REQUIRED帧，表示等待小艺的回复。小艺接收到后进行内部处理，处理结束后向Agent发送readyReceive指令，标识现在准备好接收后续的文本（stepInfo或正文）。Agent接收到后就可以正常发送文本。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5b/v3/E_Y3lcW5TyG71obKVqXl0w/zh-cn_image_0000002735605078.png?HW-CC-KV=V1&HW-CC-Date=20261205T121325Z&HW-CC-Expire=31536000000&HW-CC-Sign=04BDC5D6C1C7E415C53DEDD71966775E94D3294F899D7073B181C604EDD77B98)

**规格**

**1. 以上原生操控流程基于****目标应用在前台****且****小艺非全屏形态在前台****。**

- Agent必须先返回displayPanel。直接返回文本，则会报错。
- displayPanel.panelStyle若为胶囊，对应原生操控，则后续Agent第一次返回只能返回过程信息，若Agent返回正文仍然展开为面板。
- displayPanel.panelStyle若为面板，则后续Agent返回文本都在面板展示。
- 如果Agent下发多个displayPanel，端侧需要做处理，只接收每次query（一个新的taskId）后第一个displayPanel，忽略后续的displayPanel。
- Agent在接收到readyReceive之后，需要在一秒内发出接下来的内容，超时后自动展开为面板。

**2. 若为分屏状态，即目标应用和小艺都以全屏形态在前台，Agent回复displayPanel后，小艺直接回复readyReceive。**

```
{
    "jsonrpc": "2.0",
    "id": "req-001",
    "result": {
        "statusUpdate": {
            "taskId": "task-9e1b4d5f-0001",
            "contextId": "ctx-session-xyz",
            "status": {
                "state": "TASK_STATE_WORKING",
                "message": {
                    "role": "ROLE_AGENT",
                    "messageId": "msg-001",
                    "parts": [{
                            "data": {
                                "displayPanel": {
                                    "panelStyle": "capsule"
                                }
                            }
                        }, {
                            "text": "正在打开页面",
                            "mediaType": "text/plain"
                        }
                    ]
                },
                "timestamp": "2026-03-24T10:00:01.000Z"
            }
        },
        "metadata": {
            "traceId": "trace-7f8a2b3c-0001",
            "agentId": "agent-example-001",
            "agentVersion": "1.2.0"
        }
    }
}
```
