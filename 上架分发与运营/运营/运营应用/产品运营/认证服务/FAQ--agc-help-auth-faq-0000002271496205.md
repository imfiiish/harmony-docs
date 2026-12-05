---
title: "FAQ"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-operations/agc-help-auth-faq-0000002271496205
fileName: agc-help-auth-faq-0000002271496205
lang: cn
section: "上架分发与运营 > 运营 > 运营应用 > 产品运营 > 认证服务"
updated: "2026-10-09 13:46:06"
---
# FAQ

#### 通用

#### 认证服务与华为账号服务的区别和关系？

认证服务和华为账号服务关注的是开发者两个不同层面的诉求。

华为账号服务致力于华为账号的开放，可以让您的用户方便快捷地使用其华为账号登录您的应用和游戏。而认证服务则致力于帮助您快速地低成本构建一个安全可靠的用户认证系统。

两者并不冲突，认证服务支持与包括华为账号服务在内的多种第三方认证系统对接，支持您的用户采用包括华为账号在内的多种认证方式来登录您的应用和游戏。

无论您的应用和游戏是否已经集成了华为账号服务，或者是否打算集成华为账号服务，我们都推荐您使用认证服务来构建您的用户认证系统，这有助于减少您在用户认证系统构建和运维上的投入和成本。

#### 日志中出现错误"code":401,"msg":"Invalid parameters"时，该如何解决？

可能原因：此问题出现概率极低，可能是在将Unit8Array转换为string类型时破坏了二进制完整性，导致HUKS解密出现异常。错误码详情请参见[401通用错误码](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/errorcode-universal#section401-参数检查失败)说明。

解决方法：可以尝试调用[登出](https://developer.huawei.com/consumer/cn/doc/doccenter-operations/agc-help-auth-logout-0000002236337014)方法，或清空应用缓存后重新调用[登录](https://developer.huawei.com/consumer/cn/doc/doccenter-operations/agc-help-auth-login-0000002271496189)方法。
