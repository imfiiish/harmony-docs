---
title: "DevEco Studio无法登录成功"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-tools-faq/faqs-development-environment-26
fileName: faqs-development-environment-26
lang: cn
section: "问题处理与运维 > 工具问题 > DevEco Studio > 环境准备"
updated: "2026-10-27 03:14:54"
---
# DevEco Studio无法登录成功

#### 问题现象

IDE登录华为账号，跳转浏览器登录华为账号后点击“允许”按钮，浏览器跳转至https://localhost:10101/xxx，提示“无法访问此网站”。

#### 解决方案

出现该问题的原因一般是登录授权过程中，DevEco Studio与华为账号之间的登录通道异常导致，如点击了DevEco Studio登录界面的Cancel按钮，或者登录过程中，DevEco Studio异常关闭。

尝试以下操作：

1. 请尝试重新登录，建议在登录过程中不要做其他操作，避免误操作。
2. 检查HTTP Proxy设置。
  - 如果您的网络无需代理即可访问Internet，设置了代理会影响登录授权，请检查并将HTTP Proxy设置为“No proxy”。
  - 如果您的网络需要代理访问Internet，未设置代理会影响登录授权，请检查并将HTTP Proxy设置为“Manual proxy configuration”，设置方法可参考DevEco Studio代理设置。
