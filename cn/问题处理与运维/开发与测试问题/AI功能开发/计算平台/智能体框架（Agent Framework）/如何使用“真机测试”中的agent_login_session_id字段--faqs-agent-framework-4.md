---
title: "如何使用“真机测试”中的agent_login_session_id字段"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-agent-framework-4
fileName: faqs-agent-framework-4
lang: cn
section: "问题处理与运维 > 开发与测试问题 > AI功能开发 > 计算平台 > 智能体框架（Agent Framework）"
updated: "2026-10-27 03:14:33"
---
# 如何使用“真机测试”中的agent_login_session_id字段

#### 问题现象

小艺开放平台创建智能体后，使用“真机测试”，工作流插件运行时，没有看到系统变量字段agent_login_session_id，如何解决？

#### 解决方案

agent_login_session_id是智能体登录后才能使用，不会在开发阶段显示。当智能体正式发布或者真机调试时，且用户在真机上使用时默认生成。
