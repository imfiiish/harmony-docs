---
title: "使用AppLinking拉起应用，为什么webview会展示一段json代码"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-ability-158
fileName: faqs-ability-158
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 应用框架开发 > 程序框架 > 程序框架（Ability）"
updated: "2026-10-27 03:20:46"
---
# 使用AppLinking拉起应用，为什么webview会展示一段json代码

#### 问题现象

使用Web加载本地H5文件，在H5文件中加载AppLinking链接拉起应用时会展示一段json代码。

问题代码示例参考如下：

```
var scheme = "https://xxxx.com/.well-known/applinking.json?xxxx=xxxx";
function deepLinkApp() {
    urlOpen.location(scheme)
}
```

问题现象如图：

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/48/v3/H2di0blJRR-ezVL-7kPFmw/zh-cn_image_0000002628789250.png?HW-CC-KV=V1&HW-CC-Date=20261205T121410Z&HW-CC-Expire=31536000000&HW-CC-Sign=A130E8926FA2328C213171B29217EE2585321F924F1F1783856ED61B27A0369F)

#### 解决方案

根据展示的json代码中可以看出，是applinking.json配置文件代码。检查H5中加载的AppLinking链接是否包含“/.well-known/applinking.json”。确认包含，将该链接中的“/.well-known/applinking.json”删除即可。applinking.json域名配置文件需要放在域名服务器的固定目录下，使用AppLinking拉起应用只需要加载[在HarmonyOS 开发者中心控制台关联的网址域名](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/app-linking-startupapp)即可。
