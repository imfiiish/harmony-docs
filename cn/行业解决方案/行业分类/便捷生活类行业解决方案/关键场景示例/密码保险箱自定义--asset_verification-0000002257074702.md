---
title: "密码保险箱自定义"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-industry-solutions/asset_verification-0000002257074702
fileName: asset_verification-0000002257074702
lang: cn
section: "行业解决方案 > 行业分类 > 便捷生活类行业解决方案 > 关键场景示例"
updated: "2026-11-06 04:58:21"
---
# 密码保险箱自定义

#### 场景介绍

用户的账号密码、证件、住址和联系方式等关键资产一旦明文落盘极易被窃取，高敏感资产的读取还需要叠加生物识别等访问控制，避免设备被他人获取后隐私泄露。本示例基于[关键资产存储服务](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-asset)，提供关键资产的安全存储、删除以及基于生物识别认证的查询访问能力：

- 保存资产：输入账号、密码和备注，为关键资产设置生物识别访问控制属性，调用asset.addSync方法安全存储关键资产。
- 删除资产：输入目标账号，调用asset.removeSync方法删除对应的关键资产。
- 查询资产：输入账号发起精确查询，按照"预查询—指纹认证—精确查询—查询后处理"的访问控制流程，在生物识别认证通过后返回关键资产信息。

#### 效果预览

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/24/v3/4YdpRDCbRaevkn5A0YfjkQ/zh-cn_image_0000002780096394.png?HW-CC-KV=V1&HW-CC-Date=20261205T121458Z&HW-CC-Expire=31536000000&HW-CC-Sign=95B196651F0ABB9EA64B752D5DCCEF46B6F9347B6C92902EBD127E50EFF94AFC)

#### 实现思路

1. 保存关键资产：在保存页输入账号、密码和备注后，为关键资产设置访问控制属性：AUTH_TYPE设置为asset.AuthType.ANY，表示访问该资产时需要进行生物识别认证；IS_PERSISTENT设置为true，表示应用卸载后资产仍然保留。随后调用asset.addSync方法，以账号为别名（ALIAS）安全存储关键资产，密码作为资产内容（SECRET），备注写入自定义数据标签（DATA_LABEL_NORMAL_1）。
  ```
  static async addAsset(account: string, password: string, label: string, context: UIContext) {
    let attr: asset.AssetMap = new Map();
    attr.set(asset.Tag.ALIAS, Asset.stringToArray(account));
    attr.set(asset.Tag.SECRET, Asset.stringToArray(password));
    attr.set(asset.Tag.DATA_LABEL_NORMAL_1, Asset.stringToArray(label));
    attr.set(asset.Tag.AUTH_TYPE, asset.AuthType.ANY);
    attr.set(asset.Tag.IS_PERSISTENT, true);
    try {
      asset.addSync(attr);
      // ...
    } catch (error) {
      // ...
    }
  }
  ```
2. 删除关键资产：在删除页输入目标账号后，以账号为别名构造删除条件，调用asset.removeSync方法删除对应的关键资产。
  ```
  static async removeAssetPromise(deleteAccount: string, context: UIContext) {
    let attr: asset.AssetMap = new Map();
    attr.set(asset.Tag.ALIAS, Asset.stringToArray(deleteAccount));
    try {
      asset.removeSync(attr);
      // ...
    } catch (error) {
      // ...
    }
  }
  ```
3. 查询关键资产：对设置了访问控制的关键资产，查询需按照"预查询—指纹认证—精确查询—查询后处理"的流程进行。在查询页输入账号并点击查询按钮后，整体调用顺序如下。
  ```
  // If an account is entered during the query, it indicates an exact query, and secondary access control will be performed.
  if (this.checkAccount.length > 0) {
    let challenge = await Asset.preQueryAssetPromise(this.checkAccount);
    if (challenge.length === 0) {
      Asset.promptAction($r('app.string.query_failed'), this.context);
      return;
    }
    this.challenge = challenge;
  
    Asset.getAuthToken(this.challenge, this.context, async (isSuccess: boolean, authToken: Uint8Array) => {
      if (isSuccess) {
        // ...
        this.authToken = authToken;
        const account =
          await Asset.queryAuthAssetPromise(this.checkAccount, this.context, this.challenge, this.authToken);
        Asset.postQueryAssetPromise(this.challenge);
        this.pageInfo.pushDestinationByName('Query',
          Asset.convertMapArrayToMapItem(new Array<Map<string, string>>(account)), true
        );
      }
    });
  }
  ```
  具体实现分为四步：
  1. 预查询：设置认证有效期（AUTH_VALIDITY_PERIOD）与认证类型（AUTH_TYPE），调用asset.preQuerySync方法发起预查询，返回本次访问的挑战值（challenge）。
    ```
    static async preQueryAssetPromise(checkAccount: string): Promise<Uint8Array> {
      let assetMap: asset.AssetMap = new Map();
      assetMap.set(asset.Tag.AUTH_VALIDITY_PERIOD, Constants.PERIOD);
      assetMap.set(asset.Tag.AUTH_TYPE, asset.AuthType.ANY);
      if (checkAccount.length > 0) {
        assetMap.set(asset.Tag.ALIAS, Asset.stringToArray(checkAccount));
      }
      try {
        return asset.preQuerySync(assetMap);
      } catch (error) {
        return new Uint8Array(0);
      }
    }
    ```
  2. 指纹认证：构造认证参数与认证控件标题，调用userAuth.getUserAuthInstance方法获取认证对象并启动指纹认证，认证成功后回调返回认证令牌（token）。
    ```
    static async getAuthToken(challenge: Uint8Array, context: UIContext,
      callback: (isSuccess: boolean, challenge: Uint8Array) => void) {
      let authParam: userAuth.AuthParam = {
        challenge: challenge,
        authType: [userAuth.UserAuthType.FINGERPRINT],
        authTrustLevel: userAuth.AuthTrustLevel.ATL1,
      };
      try {
        let widgetParam: userAuth.WidgetParam = {
          title: (context.getHostContext() as Context).resourceManager.getStringSync(
            $r('app.string.check_lock_pwd_prompt').id),
        };
        let userAuthInstance = userAuth.getUserAuthInstance(authParam, widgetParam);
        userAuthInstance.on('result', {
          onResult(result) {
            // ...
            if (result.result === 12500000) {
              // ...
              callback(true, result.token);
            } else if (result.result === 12500010) {
              Asset.promptAction($r('app.string.biometrics'), context);
              callback(false, new Uint8Array(0));
            }
          }
        });
        userAuthInstance.start();
      } catch (error) {
        // ...
      }
    }
    ```
  3. 精确查询：携带挑战值（AUTH_CHALLENGE）与认证令牌（AUTH_TOKEN）调用asset.querySync方法，通过访问控制校验后返回关键资产的别名、内容和数据标签。
    ```
    static async queryAuthAssetPromise(checkAccount: string, context: UIContext, challenge: Uint8Array,
      authToken: Uint8Array): Promise<Map<string, string>> {
      let accountList: Map<string, string>[] = [];
      let attr: asset.AssetMap = new Map();
      let account: Map<string, string> = new Map<string, string>();
      if (checkAccount.length > 0) {
        attr.set(asset.Tag.ALIAS, Asset.stringToArray(checkAccount));
        attr.set(asset.Tag.RETURN_TYPE, asset.ReturnType.ALL);
        attr.set(asset.Tag.AUTH_CHALLENGE, challenge);
        attr.set(asset.Tag.AUTH_TOKEN, authToken);
      }
      try {
        let data: Array<asset.AssetMap> = asset.querySync(attr);
        accountList = Asset.convertAssetList(data, accountList);
        return accountList[0];
      } catch (error) {
        // ...
        return account;
      }
    }
    ```
  4. 查询后处理：携带挑战值调用asset.postQuerySync方法结束本次访问，使挑战值失效。
    ```
    static async postQueryAssetPromise(challenge: Uint8Array) {
      let attr: asset.AssetMap = new Map();
      attr.set(asset.Tag.AUTH_CHALLENGE, challenge);
      try {
        asset.postQuerySync(attr);
      } catch (error) {
        // ...
      }
    }
    ```

#### 环境准备

- 本示例基于DevEco Studio 26.0.0 Release版本进行编译运行。
- 本示例基于API Version 26 Release版本进行开发与验证。

#### 权限说明

- 获取存储持久化数据权限：ohos.permission.STORE_PERSISTENT_DATA。
- 获取使用生物识别进行身份认证权限：ohos.permission.ACCESS_BIOMETRIC。

#### 工程目录

```
├──entry/src/main/ets                   // 代码区
│  ├──constants
│  │  └──Constants.ets                  // 常量
│  ├──entryability
│  │  └──EntryAbility.ets
│  ├──entrybackupability
│  │  └──EntryBackupAbility.ets
│  ├──pages
│  │  ├──MainPage.ets                   // 主页面
│  │  └──QueryResult.ets                // 查询结果页
│  ├──utils
│  │  └──Asset.ets                      // 关键资产增删查
│  └──view
│     ├──Delete.ets                     // 删除资产页
│     ├──Query.ets                      // 查询资产页
│     └──Save.ets                       // 保存资产页
└──entry/src/main/resources             // 应用资源目录
```

#### 参考文档

[@ohos.security.asset（关键资产存储服务）](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-asset)

[@ohos.userIAM.userAuth（用户认证）](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-useriam-userauth)

#### 示例代码

[密码保险箱自定义示例代码](https://gitcode.com/scenario_samples/AssetVerification)
