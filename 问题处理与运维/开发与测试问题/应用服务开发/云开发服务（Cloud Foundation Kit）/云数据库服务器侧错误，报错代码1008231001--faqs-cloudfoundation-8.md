---
title: "云数据库服务器侧错误，报错代码1008231001"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-cloudfoundation-8
fileName: faqs-cloudfoundation-8
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 应用服务开发 > 云开发服务（Cloud Foundation Kit）"
updated: "2026-11-11 06:52:18"
---
# 云数据库服务器侧错误，报错代码1008231001

#### 问题现象

- 问题1:云数据库服务器侧报错：
  ```
  Failed to sign in:code:1008231001,message:1006001:object type is not found.
  ```
- 问题2:云数据库使用真机调试时数据请求失败，错误代码：
  ```
  code: 1008231001, message: 403:205525004:hmos auth app doesn't have permission.
  ```
- 问题3:云数据库使用异常，错误代码：
  ```
  code:1008231001,message:1005000:the system status does not meet the operation execution conditions.
  ```

#### 解决方案

- 问题1:对象类型不存在，在HarmonyOS 开发者中心上检查一下操作步骤对象类型列表中对象类型名字和代码中是否一致。
- 问题2:云开发服务所有Kit的认证鉴权仅支持手动签名的环境，需要将DevEco Studio自动签名改成手动签名保证云数据库正常访问。
- 问题3：该报错和加密字段有关，加密字段只允许sdk访问。若不需要使用加密字段需要删除表重新创建。
