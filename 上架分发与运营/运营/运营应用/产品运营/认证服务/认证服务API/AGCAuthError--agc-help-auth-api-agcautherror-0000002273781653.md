---
title: "AGCAuthError"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-operations/agc-help-auth-api-agcautherror-0000002273781653
fileName: agc-help-auth-api-agcautherror-0000002273781653
lang: cn
section: "上架分发与运营 > 运营 > 运营应用 > 产品运营 > 认证服务 > 认证服务API"
updated: "2026-10-09 13:46:20"
---
# AGCAuthError

异常行为枚举类。

#### Parameters

| Name | Type | Description |
| --- | --- | --- |
| code | number | 异常错误码。 |
| message | string | 异常消息。 |

#### 错误码

捕捉认证服务SDK的异常，其中2038XXXXX的错误码为后端服务器的错误信息，其他的为SDK内部错误信息。

| 错误码 | 错误码值 | 说明 |
| --- | --- | --- |
| NULL_TOKEN | 1210001 | Token为空，建议重新登录。 |
| NOT_SIGN_IN | 1210002 | 当前无已登录用户。 |
| USER_LINK_FAILED | 1210003 | 用户关联失败。 |
| USER_UNLINK_FAILED | 1210004 | 用户取消关联失败。 |
| ALREADY_SIGN_IN_USER | 1210005 | 已经使用一个账号登录，在未登出情况下使用此账号或者其他账号登录。 |
| FAIL_TO_GET_ACCESS_TOKEN | 1210006 | 获取Access Token失败。 |
| FAIL_TO_UPDATE_PROFILE | 1210007 | 更新用户信息失败。 |
| FAIL_TO_UPDATE_EMAIL | 1210008 | 更新用户邮箱失败。 |
| CREDENTIAL_INVALID | 1210009 | 凭证信息不合法。 |
| INVALID_EMAIL | 203817223 | 输入的邮箱地址不合法。 |
| INVALID_PHONE | 203817224 | 输入的手机号码不合法。 |
| GET_UID_ERROR | 203817728 | 获取用户ID失败。 |
| UID_PRODUCTID_NOT_MATCH | 203817729 | 用户ID和项目ID不匹配。 |
| GET_USER_INFO_ERROR | 203817730 | 获取用户信息失败。 |
| PRODUCT_STATUS_ERROR | 203817744 | 项目没有开通认证服务。 |
| PASSWORD_VERIFICATION_CODE_OVER_LIMIT | 203817811 | 密码验证码次数超过限制。 |
| INVALID_TOKEN | 203817984 | Client Token不可用。 |
| INVALID_ACCESS_TOKEN | 203817985 | Access Token不可用。 |
| INVALID_REFRESH_TOKEN | 203817986 | Refresh Token不可用。 用户的Refresh Token过期，重新登录，获取新的Refresh Token。 |
| TOKEN_AND_PRODUCTID_NOT_MATCH | 203817987 | Token和product_id（即项目ID）不匹配，建议检查“agconnect-services.json”是否与平台上申请的信息一致。 |
| AUTH_METHOD_IS_DISABLED | 203817988 | 不支持的认证方式。 |
| ACCESS_TOKEN_OVER_LIMIT | 203817991 | AccessToken数量超过了限定数量，配额是每个项目每个用户每小时500个。 |
| FAIL_TO_USER_LINK | 203817992 | 关联用户失败。 |
| FAIL_TO_USER_UNLINK | 203817993 | 取消用户关联失败。 |
| ANONYMOUS_SIGNIN_OVER_LIMIT | 203818019 | 同一IP下的匿名用户登录超过限制，配额是每小时100个请求。 |
| INVALID_APPID | 203818020 | AppID不可用。 |
| INVALID_APPSECRET | 203818021 | App Secret不可用。 |
| PASSWORD_VERIFY_CODE_ERROR | 203818032 | 密码和验证码错误。 |
| SIGNIN_USER_STATUS_ERROR | 203818036 | 用户被开发者停用。 |
| SIGNIN_USER_PASSWORD_ERROR | 203818037 | 用户密码错误。 |
| PROVIDER_USER_HAVE_BEEN_LINKED | 203818038 | 身份验证提供方已经被其他用户绑定。 |
| PROVIDER_HAVE_LINKED_ONE_USER | 203818039 | 账号中该身份验证提供方类型已经被绑定过。 |
| FAIL_GET_PROVIDER_USER | 203818040 | 获取身份验证提供方用户失败。 |
| CANNOT_UNLINK_ONE_PROVIDER_USER | 203818041 | 不能对单一的身份验证提供方做取消关联操作。 |
| VERIFY_CODE_INTERVAL_LIMIT | 203818048 | 在发送间隔内发送验证码。 |
| VERIFY_CODE_EMPTY | 203818049 | 验证码为空。 |
| VERIFY_CODE_LANGUAGE_EMPTY | 203818050 | 验证码发送语言为空。 |
| VERIFY_CODE_RECEIVER_EMPTY | 203818051 | 验证码接收器为空。 |
| VERIFY_CODE_ACTION_ERROR | 203818052 | 验证码类型为空。 |
| VERIFY_CODE_TIME_LIMIT | 203818053 | 验证码发送次数超过限制。 |
| ACCOUNT_PASSWORD_SAME | 203818064 | 用户名密码一致。 |
| PASSWORD_STRENGTH_LOW | 203818065 | 密码强度太低。 |
| UPDATE_PASSWORD_ERROR | 203818066 | 更新密码失败。 |
| PASSWORD_SAME_AS_BEFORE | 203818067 | 密码与老密码相同。 |
| PASSWORD_IS_EMPTY | 203818068 | 密码为空。 |
| PASSWORD_LENGTH_ERROR | 203818071 | 密码长度错误，请在HarmonyOS 开发者中心“认证服务-配置”页面确认密码复杂度。 |
| SENSITIVE_OPERATION_TIMEOUT | 203818081 | 敏感操作的最近登录时间超时。 |
| ACCOUNT_HAVE_BEEN_REGISTERED | 203818082 | 账号已经被注册。 |
| UPDATE_ACCOUNT_ERROR | 203818084 | 更新账号失败。 |
| USER_NOT_REGISTERED | 203818087 | 用户没有注册。 |
| VERIFY_CODE_ERROR | 203818129 | 验证码错误。 |
| USER_HAVE_BEEN_REGISTERED | 203818130 | 用户已经被注册。 |
| REGISTER_ACCOUNT_IS_EMPTY | 203818132 | 注册账号为空。 |
| VERIFY_CODE_FORMAT_ERROR | 203818134 | 验证码格式错误。 |
| VERIFY_CODE_AND_PASSWORD_BOTH_NULL | 203818135 | 验证码和密码都为空。 |
| SEND_EMAIL_FAIL | 203818240 | 发送邮件失败。 |
| SEND_MESSAGE_FAIL | 203818241 | 发送短信失败。 |
| CONFIG_LOCK_TIME_ERROR | 203818261 | 密码/验证码最大尝试次数超过设定值后对账号进行冻结处理，冻结期间用户无法使用该账号进行密码验证/验证码验证。 |
