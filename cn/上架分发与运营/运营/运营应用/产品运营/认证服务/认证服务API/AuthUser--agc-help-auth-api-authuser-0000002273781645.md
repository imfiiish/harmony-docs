---
title: "AuthUser"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-operations/agc-help-auth-api-authuser-0000002273781645
fileName: agc-help-auth-api-authuser-0000002273781645
lang: cn
section: "上架分发与运营 > 运营 > 运营应用 > 产品运营 > 认证服务 > 认证服务API"
updated: "2026-10-09 13:46:20"
---
# AuthUser

当前登录的用户信息。

#### Method Summary

| Qualifier and Type | Method Name and Description |
| --- | --- |
| string | [getUid](#section1312317535214)() 获取用户ID，此ID由HarmonyOS 开发者中心生成。 |
| string | [getEmail](#section1320432912212)() 获取用户邮箱。 |
| string | [getPhone](#section1169817018235)() 获取用户手机号码。 |
| string | [getDisplayName](#section948316131197)() 获取用户名称。 |
| string | [getPhotoUrl](#section1063155522017)() 获取用户头像。 |
| string | [getProviderId](#section1324190192617)() 获取当前用户的提供者，第三方认证平台的名称。 |
| Array<Map<String, String>> | [getProviderInfo](#section12137941202819)() 获取全部第三方平台的用户信息。 |
| Promise<[TokenResult](https://developer.huawei.com/consumer/cn/doc/doccenter-operations/agc-help-auth-api-tokenresult-0000002238777828)> | [getToken](#section13527236162712)(forceRefresh: boolean) 获取已登录HarmonyOS 开发者中心用户的Access Token信息。 |
| Promise<[AuthUserExtra](https://developer.huawei.com/consumer/cn/doc/doccenter-operations/agc-help-auth-api-authuserextra-0000002238782368)> | [getUserExtra](#section41083419316)() 获取当前用户的Extra信息。 |
| boolean | [isAnonymous](#section15810340163512)() 是否是匿名登录用户。 |
| boolean | [getEmailVerified](#section565161913377)() 获取邮箱验证标记。 |
| boolean | [getPasswordSetted](#section9652101912371)() 获取密码设置标记。 |
| Promise<[SignInResult](https://developer.huawei.com/consumer/cn/doc/doccenter-operations/agc-help-auth-api-signinresult-0000002273777081)> | [link](#section27316362445)(credentialInfo: [CredentialInfo](https://developer.huawei.com/consumer/cn/doc/doccenter-operations/agc-help-auth-api-credentialinfo-0000002273621689)) 当前用户关联新的登录方式。 |
| Promise<[SignInResult](https://developer.huawei.com/consumer/cn/doc/doccenter-operations/agc-help-auth-api-signinresult-0000002273777081)> | [unlink](#section12443118145319)(type: [ProviderType](https://developer.huawei.com/consumer/cn/doc/doccenter-operations/agc-help-auth-api-providertype-0000002273781649)) 当前用户解除关联的登录方式。 |
| Promise<void> | [updateEmail](#section7264195173019)(emailInfo: [EmailInfo](https://developer.huawei.com/consumer/cn/doc/doccenter-operations/agc-help-auth-api-emailinfo-0000002238618028)) 更新当前用户邮箱。 |
| Promise<void> | [updatePhone](#section11672161715314)(phoneInfo: [PhoneInfo](https://developer.huawei.com/consumer/cn/doc/doccenter-operations/agc-help-auth-api-phoneinfo-0000002273617157)) 更新当前用户手机号码。 |
| Promise<void> | [updatePassword](#section152730591310)(passwordInfo: [PasswordInfo](https://developer.huawei.com/consumer/cn/doc/doccenter-operations/agc-help-auth-api-passwordinfo-0000002238777840)) 更新当前用户密码。 |
| Promise<void> | [updateProfile](#section15189164517510)(userProfile: [UserProfileInfo](https://developer.huawei.com/consumer/cn/doc/doccenter-operations/agc-help-auth-api-userprofileinfo-0000002238782372)) 更新当前用户的个人信息。 |
| Promise<[SignInResult](https://developer.huawei.com/consumer/cn/doc/doccenter-operations/agc-help-auth-api-signinresult-0000002273777081)> | [userReauthenticate](#section49111416135613)(signInParam: [SignInParam](https://developer.huawei.com/consumer/cn/doc/doccenter-operations/agc-help-auth-api-signinparam-0000002273777089)) 用户登录后重认证。 |

#### Methods

#### getUid

| Method |
| --- |
| getUid():string 获取用户ID，此ID由HarmonyOS 开发者中心平台生成。 |

**Return**

| Type | Description |
| --- | --- |
| string | 用户ID。 |

**Sample Code**

```
import auth from '@hw-agconnect/auth';

auth.getCurrentUser().then(user=>{
  if(user){
    let uid = user.getUid();
  }
})
```

#### getEmail

| Method |
| --- |
| getEmail():string 获取用户邮箱地址。 |

**Return**

| Type | Description |
| --- | --- |
| string | 用户Email。 |

**Sample Code**

```
import auth from '@hw-agconnect/auth';

auth.getCurrentUser().then(user=>{
  if(user){
    let email = user.getEmail();
  }
})
```

#### getPhone

| Method |
| --- |
| getPhone():string 获取用户手机号码。 |

**Return**

| Type | Description |
| --- | --- |
| string | 用户手机号码。 |

**Sample Code**

```
import auth from '@hw-agconnect/auth';

auth.getCurrentUser().then(user=>{
  if(user){
    let phone = user.getPhone();
  }
})
```

#### getDisplayName

| Method |
| --- |
| getDisplayName():string 获取用户名称。 |

**Return**

| Type | Description |
| --- | --- |
| string | 用户名称。 |

**Sample Code**

```
import auth from '@hw-agconnect/auth';

auth.getCurrentUser().then(user=>{
  if(user){
    let phone = user.getDisplayName();
  }
})
```

#### getPhotoUrl

| Method |
| --- |
| getPhotoUrl():string 获取用户头像的url。 |

**Return**

| Type | Description |
| --- | --- |
| string | 用户头像的url。 |

**Sample Code**

```
import auth from '@hw-agconnect/auth';

auth.getCurrentUser().then(user=>{
  if(user){
    let phone = user.getPhotoUrl();
  }
})
```

#### getProviderId

| Method |
| --- |
| getProviderId():string 获取当前用户的提供者，即第三方认证平台的名称。 |

**Return**

| Type | Description |
| --- | --- |
| string | 用户的提供者。 |

**Sample Code**

```
import auth from '@hw-agconnect/auth';

auth.getCurrentUser().then(user=>{
  if(user){
    let providerId = user.getProviderId();
  }
})
```

#### getProviderInfo

| Method |
| --- |
| getProviderInfo():Array<Map<String, String>> 获取全部第三方平台的用户信息。 |

**Return**

| Type | Description |
| --- | --- |
| Array<Map<String, String>> | 当前登录的各个第三方认证平台用户信息的列表。 |

**Sample Code**

```
import auth from '@hw-agconnect/auth';

auth.getCurrentUser().then(user=>{
  if(user){
    let providerInfo = user.getProviderInfo();
  }
})
```

#### getToken

| Method |
| --- |
| getToken(forceRefresh:boolean):Promise<TokenResult> 获取已登录HarmonyOS 开发者中心用户的Access Token信息。 |

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| forceRefresh | boolean | 可选，默认为false。是否强制刷新Access Token。 |

**Return**

| Type | Description |
| --- | --- |
| Promise<[TokenResult](https://developer.huawei.com/consumer/cn/doc/doccenter-operations/agc-help-auth-api-tokenresult-0000002238777828)> | 已登录HarmonyOS 开发者中心用户的Access Token信息的Promise对象。 |

**Sample Code**

```
import auth from '@hw-agconnect/auth';

auth.getCurrentUser().then((user) => {
  if(user){
    user.getToken(false).then(tokenResult => {
      console.log(`accessToken:${tokenResult.getString()} ExpirePeriod:${tokenResult.getExpirePeriod()}`);
    })
  }
})
```

#### getUserExtra

| Method |
| --- |
| getUserExtra():Promise<[AuthUserExtra](https://developer.huawei.com/consumer/cn/doc/doccenter-operations/agc-help-auth-api-authuserextra-0000002238782368)> 获取当前用户的Extra信息。 |

**Return**

| Type | Description |
| --- | --- |
| Promise<[AuthUserExtra](https://developer.huawei.com/consumer/cn/doc/doccenter-operations/agc-help-auth-api-authuserextra-0000002238782368)> | 用户的Extra信息的Promise对象。 |

**Sample Code**

```
import auth from '@hw-agconnect/auth';

auth.getCurrentUser().then(user=>{
  if(user){
    let userExtra = user.getUserExtra();
  }
})
```

#### isAnonymous

| Method |
| --- |
| isAnonymous():boolean 是否是匿名登录用户。 |

**Return**

| Type | Description |
| --- | --- |
| boolean | 是否是匿名用户。 |

**Sample Code**

```
import auth from '@hw-agconnect/auth';

auth.getCurrentUser().then(user=>{
  if(user){
    let isAnonymous = user.isAnonymous();
  }
})
```

#### getEmailVerified

| Method |
| --- |
| getEmailVerified():boolean 获取邮箱认证标记。 |

**Return**

| Type | Description |
| --- | --- |
| boolean | 邮箱验证标记。 |

**Sample Code**

```
import auth from '@hw-agconnect/auth';

auth.getCurrentUser().then(user=>{
  if(user){
    let emailVerified = user.getEmailVerified();
  }
})
```

#### getPasswordSetted

| Method |
| --- |
| getPasswordSetted():boolean 获取密码设置标记。 |

**Return**

| Type | Description |
| --- | --- |
| boolean | 密码设置标记。 |

**Sample Code**

```
import auth from '@hw-agconnect/auth';

auth.getCurrentUser().then(user=>{
  if(user){
    let passwordSetted = user.getPasswordSetted();
  }
})
```

#### link

| Method |
| --- |
| link(credentialInfo: [CredentialInfo](https://developer.huawei.com/consumer/cn/doc/doccenter-operations/agc-help-auth-api-credentialinfo-0000002273621689)): Promise<[SignInResult](https://developer.huawei.com/consumer/cn/doc/doccenter-operations/agc-help-auth-api-signinresult-0000002273777081)> 当前用户关联新的登录方式。 |

此接口会验证用户Access Token和Refresh Token，请确保用户Refresh Token在有效期内，否则会抛出错误码203817986，表示用户Refresh Token无效。

收到此错误码后，请重新登录应用，获取新的Access Token和Refresh Token。

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| credentialInfo | [CredentialInfo](https://developer.huawei.com/consumer/cn/doc/doccenter-operations/agc-help-auth-api-credentialinfo-0000002273621689) | 必选，凭证信息。编译器会根据其中kind自动推断类型，例如其内部kind填为：'phone'，则类型被推断为“PhoneCredentialInfo”。 |

**Return**

| Type | Description |
| --- | --- |
| Promise<[SignInResult](https://developer.huawei.com/consumer/cn/doc/doccenter-operations/agc-help-auth-api-signinresult-0000002273777081)> | 登录结果信息的Promise对象。 |

若您在注册或登录时使用了密码，则调用link()接口时无需再传入password字段，否则会导致关联失败。

**Sample Code**

```
import auth from '@hw-agconnect/auth';

// 关联新的email账户
auth.getCurrentUser().then(user => {
  if(user){
    user.link({
      kind: 'email',
      password: '123456',
      email: 'yyyy@xxxx.com',
      verifyCode: 'xxxxxx'
    });
  }
});

// 关联新的手机账户
auth.getCurrentUser().then(user => {
  if(user){
    user.link({
      kind: 'phone',
      phoneNumber: '138********',
      countryCode: '86',
      verifyCode: 'xxxxxx'
    });
  }
});
```

#### unlink

| Method |
| --- |
| unlink(type: [ProviderType](https://developer.huawei.com/consumer/cn/doc/doccenter-operations/agc-help-auth-api-providertype-0000002273781649)): Promise<[SignInResult](https://developer.huawei.com/consumer/cn/doc/doccenter-operations/agc-help-auth-api-signinresult-0000002273777081)> 当前用户解除已关联的登录方式。 |

此接口会验证用户Access Token和Refresh Token，请确保用户Refresh Token在有效期内，否则会抛出错误码203817986，表示用户Refresh Token无效错误码。

收到此错误码后，请重新登录应用，获取新的Access Token和Refresh Token。

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| type | [ProviderType](https://developer.huawei.com/consumer/cn/doc/doccenter-operations/agc-help-auth-api-providertype-0000002273781649) | 必选，渠道类型支持'email' 、 'phone' 、 'hwid' 或 'selfBuild'。 |

**Return**

| Type | Description |
| --- | --- |
| Promise<[SignInResult](https://developer.huawei.com/consumer/cn/doc/doccenter-operations/agc-help-auth-api-signinresult-0000002273777081)> | 登录结果信息的Promise对象。 |

**Sample Code**

```
import auth from '@hw-agconnect/auth';

auth.getCurrentUser().then(user => {
  if(user){
    user.unlink('phone');
  }
});
```

#### updateEmail

| Method |
| --- |
| updateEmail(emailInfo: [EmailInfo](https://developer.huawei.com/consumer/cn/doc/doccenter-operations/agc-help-auth-api-emailinfo-0000002238618028)): Promise<void> 用户邮箱登录后，更新用户邮箱地址。 |

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| emailInfo | [EmailInfo](https://developer.huawei.com/consumer/cn/doc/doccenter-operations/agc-help-auth-api-emailinfo-0000002238618028) | Email账号信息类。 |

**Return**

| Type | Description |
| --- | --- |
| Promise<void> | void类型的Promise对象。 |

Sample Code

```
import auth from '@hw-agconnect/auth';

auth.getCurrentUser().then((user) => {
  if(user){
    user.updateEmail({
      email: 'xxxx@xxx.com',
      lang: 'zh_CN',
      verifyCode: 'xxxxxx'
    })
  }
})
```

#### updatePhone

| Method |
| --- |
| updatePhone(phoneInfo: [PhoneInfo](https://developer.huawei.com/consumer/cn/doc/doccenter-operations/agc-help-auth-api-phoneinfo-0000002273617157)): Promise<void> 用户手机登录后，更新用户手机号码。 |

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| phoneInfo | [PhoneInfo](https://developer.huawei.com/consumer/cn/doc/doccenter-operations/agc-help-auth-api-phoneinfo-0000002273617157) | 必选，手机号码信息类。 |

**Return**

| Type | Description |
| --- | --- |
| Promise<void> | void类型的Promise对象。 |

Sample Code

```
import auth from '@hw-agconnect/auth';

auth.getCurrentUser().then((user) => {
  if(user){
    user.updatePhone({
      countryCode: '86',
      phoneNumber: '138********',
      verifyCode: 'xxxxxx',
      lang: 'zh_CN'
    })
  }
})
```

#### updatePassword

| Method |
| --- |
| updatePassword(passwordInfo: [PasswordInfo](https://developer.huawei.com/consumer/cn/doc/doccenter-operations/agc-help-auth-api-passwordinfo-0000002238777840)): Promise<void> 更新当前用户密码。 |

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| passwordInfo | [PasswordInfo](https://developer.huawei.com/consumer/cn/doc/doccenter-operations/agc-help-auth-api-passwordinfo-0000002238777840) | 必选，更新密码操作相关的密码信息类。 |

**Return**

| Type | Description |
| --- | --- |
| Promise<void> | void类型的Promise对象。 |

Sample Code

```
import auth from '@hw-agconnect/auth';

auth.getCurrentUser().then((user) => {
  if(user){
    user.updatePassword({
      password: '123456',
      verifyCode: 'xxxxxx',
      providerType: 'phone'
    })
  }
})
```

#### updateProfile

| Method |
| --- |
| updateProfile(userProfile: [UserProfileInfo](https://developer.huawei.com/consumer/cn/doc/doccenter-operations/agc-help-auth-api-userprofileinfo-0000002238782372)): Promise<void> 更新当前用户的个人信息。 |

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| userProfile | [UserProfileInfo](https://developer.huawei.com/consumer/cn/doc/doccenter-operations/agc-help-auth-api-userprofileinfo-0000002238782372) | 必选，个人账户信息类。 |

**Return**

| Type | Description |
| --- | --- |
| Promise<void> | void类型的Promise对象。 |

Sample Code

```
import auth from '@hw-agconnect/auth';

auth.getCurrentUser().then(user => {
  if(user){
    user.updateProfile({
      photoUrl: 'https://xxx.png',
      displayName: 'HamonyOSUser'
    })
  }
})
```

#### userReauthenticate

| Method |
| --- |
| userReauthenticate(signInParam: [SignInParam](https://developer.huawei.com/consumer/cn/doc/doccenter-operations/agc-help-auth-api-signinparam-0000002273777089)): Promise<[SignInResult](https://developer.huawei.com/consumer/cn/doc/doccenter-operations/agc-help-auth-api-signinresult-0000002273777081)> 用户登录后重认证。 |

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| signInParam | [SignInParam](https://developer.huawei.com/consumer/cn/doc/doccenter-operations/agc-help-auth-api-signinparam-0000002273777089) | 必选，登录操作的参数类。 |

**Return**

| Type | Description |
| --- | --- |
| Promise<[SignInResult](https://developer.huawei.com/consumer/cn/doc/doccenter-operations/agc-help-auth-api-signinresult-0000002273777081)> | 登录结果信息的Promise对象。 |

Sample Code

```
import auth from '@hw-agconnect/auth';

auth.getCurrentUser().then(user => {
  if (!user) {
    return;
  }
  user.userReauthenticate({
    credentialInfo: {
      kind: 'phone',
      password: '123456',
      phoneNumber: '138********',
      countryCode: '86',
      verifyCode: 'xxxxxx'
    }
  });
});
```
