---
title: "游戏登录"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-games/games-quickgame-runtime-account-kit-0000002351893461
fileName: games-quickgame-runtime-account-kit-0000002351893461
lang: cn
section: "开发与测试 > 游戏开发 > 游戏指南 > 小游戏（快游戏）专区 > 开发快游戏 > 快游戏服务接入指导 > 登录（必选）"
updated: "2026-10-26 08:58:44"
---
# 游戏登录

华为账号服务为您提供了简单、安全的登录授权功能，方便用户快捷登录。用户不必输入账号、密码和繁琐验证，就可以通过“华为账号登录”方式快速登录，即刻打开您的快游戏。使用“华为账号登录”快游戏应遵守国家新闻出版署的相关规定。

#### 前提条件

- 已注册开发者账号。
- 已创建项目和快游戏。
- 已打开游戏服务API开关、打开华为账号API开关。
- 已配置免授权登录。

#### 开发指导

1. 快游戏启动时调用qg.gameLoginWithReal发起防沉迷登录，并处理不同的登录结果。
  ```
  gamelogin(){
      console.log("Sign-in");
      qg.gameLoginWithReal({
          forceLogin:1,
          appid:"103***5",
          success:function(data){ 
              // 登录成功后，可以存储账号信息。             
              console.log(" game login with real success:" + JSON.stringify(data));
          },
          fail:function(data,code){
              console.log("game login with real fail:" + data + ", code:" + code);
              //根据状态码处理游戏的逻辑。
              //状态码为7004或者2012，表示玩家取消登录。
              //此时，建议返回游戏界面，可以让玩家重新进行登录操作。
              if(code ==7004||code ==2012){
                  console.log("玩家取消登录，返回游戏界面让玩家重新登录。")
              }
              //状态码为7021表示玩家取消实名认证。
              //在中国大陆的情况下，此时需要禁止玩家进入游戏。
              if(code ==7021){
                  console.log("The player has canceled identity verification. Forbid the player from entering the game.")
              }
          }
      });
  },
  ```
2. 登录成功后，快游戏调用localStorage.getItem对比最新版本的《用户协议》、《隐私声明》与用户已签署的是否一致。仅当用户未签署协议、或用户签署旧协议时，快游戏出示协议条款让用户手动签署。
  ```
  if (!localStorage.getItem('isAgree')) {
      // 游戏方自行实现：用户未签署协议、或用户签署旧协议，快游戏需展示隐私协议或声明弹框，让用户手动签署协议。
      showToast()
      // 游戏方自行实现：用户手动同意后，存储数据
      if (getUserAgree) {
           window.localStorage.setItem('isAgree', 'true')
      }
  }
  ```
  玩家登录成功后建议调用[校验登录签名接口](https://developer.huawei.com/consumer/cn/doc/doccenter-games/games-api-quickgame-server-login-signature-0000002399796769)对登录结果进行校验。

#### 相关链接

#### FAQ

- 调用登录接口时，出现“auth fail -1”的错误，如何处理？
- 调用登录接口时，出现6004的错误码，如何处理？
- 登录游戏出现7001的错误码，如何处理？
- 校验登录签名时返回404错误，如何处理？
- 登录时提示7005错误码，如何处理？
- 取消安装HMS Core后，收到玩家登录失败错误码code=13，如何处理？
- 未登录可以玩游戏吗？用户登录时，选择退出，游戏要如何处理？
- 登录校验成功进入游戏，在下次断线重连的时候再拿之前登录成功的数据去校验， 获得30001错误码，如何处理？
- 调用游戏登录接口时，出现3001错误，例如：response:{"rtnCode":3001,"errMsg":"param [ts:1564034573508] should between [1564034852866,1564035452866] ."}，如何处理？
- 登录游戏时返回7错误码（game login fail:Login FAIL, code:7），如何处理？
- 账号登录验签失败，rtncode报-1，如何处理？
- 校验登录签名时返回-1，{"errMsg":"[4001]can not find publicKey of the cp:xxxxxx"}，如何处理？
- 账号登录接口的forceLogin设置为1，接口调用成功，但是为什么返回结果为空？
- 登录华为账号时，弹出账号授权界面为什么不显示icon？
- 游戏开通强制实名认证的流程是怎样的？
- 如何控制未成年人的支付限额？
- 调用qg.gameLoginWithReal接口出错，如何处理？
- qg.gameLoginWithReal和qg.gameLogin相比成功回调结果中没有isAuth参数，那么每次登录还需要校验签名吗？
- 快游戏在调用华为账号登录前需要先取得授权么？ HarmonyOS 开发者中心提交的证书指纹怎么生成？

#### 其他

[一文教你区分华为账号unionId、openId和游戏playerId](https://developer.huawei.com/consumer/cn/forum/topic/0203573539863840013?fid=0101271690375130218)
