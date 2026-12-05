---
title: "存在多个DNS服务器时模拟器无法连接网络问题"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-tools-faq/faqs-app-running-41
fileName: faqs-app-running-41
lang: cn
section: "问题处理与运维 > 工具问题 > DevEco Studio > 应用运行"
updated: "2026-10-27 03:15:01"
---
# 存在多个DNS服务器时模拟器无法连接网络问题

**问题现象**

计算机网络环境中配置了多个DNS服务器地址，HarmonyOS模拟器启动时只会选择其中一个地址用于DNS解析。当该地址无法解析某域名，但是主机备用DNS可以解析该域名时，这可能导致宿主机能够解析的域名，在模拟器中解析失败。

**解决措施**

- Windows：打开控制面板，选择网络和Internet设置 > 本地连接/查看网络状态和任务，在活动网络中点击当前正在使用的网络 > 属性，在弹出的对话框中找到并双击Internet 协议版本4（TCP/IPv4），进入属性设置页面，选择使用下面的DNS服务器地址，并在DNS服务器地址栏中输入114.114.114.114。
- Mac：打开系统偏好设置，进入网络/Wi-Fi，点击当前使用网络的详细信息，修改DNS为114.114.114.114。

114.114.114.114是中国国内广泛使用的公共DNS服务器，可用于解析大多数国内公共域名。但是需要注意的是，公共DNS可能存在隐私风险，企业环境建议使用内部DNS服务器。
