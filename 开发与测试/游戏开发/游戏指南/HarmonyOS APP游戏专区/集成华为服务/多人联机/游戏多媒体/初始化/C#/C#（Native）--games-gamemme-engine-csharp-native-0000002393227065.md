---
title: "C#（Native）"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-games/games-gamemme-engine-csharp-native-0000002393227065
fileName: games-gamemme-engine-csharp-native-0000002393227065
lang: cn
section: "开发与测试 > 游戏开发 > 游戏指南 > HarmonyOS APP游戏专区 > 集成华为服务 > 多人联机 > 游戏多媒体 > 初始化 > C#"
updated: "2026-10-26 08:59:25"
---
# C#（Native）

调用相关接口需要先完成初始化，初始化是通过创建实例来实现的。

游戏多媒体服务语音相关功能需使用麦克风访问权限，因此，您需要动态申请设备的录音权限，具体请参见[打包](https://developer.huawei.com/consumer/cn/doc/doccenter-games/games-export-csharp-native-0000002359547198)。

#### 前提条件

- 您已开通游戏多媒体服务。
- 您已集成游戏多媒体SDK。

#### 创建实例

在进行加入房间等操作前，需先完成游戏多媒体实例的创建。

游戏启动后，仅需要维护一个实例即可。

1. 引入头文件。
  ```
  using GMME;
  ```
2. 构造游戏多媒体实例参数。
  - 为了提升服务的安全性，初始化SDK时，您还可以通过在您的服务器中计算出签名的方式进行安全加固，增强数据防篡改能力，具体请参见使用签名初始化SDK。如果您已开启安全加固，则必须使用签名初始化SDK。
  - “ClientSecret”和“CpAccessToken”二者传其一即可。基于安全考虑，推荐您使用CpAccessToken。如果同时传入，将使用传入的“CpAccessToken”作为最终HarmonyOS 开发者中心接入凭证。“CpAccessToken”主要是通过在您的服务器中编写一段调用获取Token接口的代码进行获取，具体请参见获取Token（项目级）。
  ```
  EngineCreateParams engineParams = new EngineCreateParams();
  engineParams.OpenId = openId;                          // 玩家ID
  engineParams.ClientId = clientId;                      // 客户端ID,具体获取请参见准备游戏信息
  engineParams.ClientSecret = clientSecret;              // 客户端密钥,具体获取请参见准备游戏信息
  engineParams.AppId = appId;                            // 应用ID,具体获取请参见准备游戏信息
  engineParams.ApiKey = apiKey;                          // API密钥（凭据）,仅实现语音转文本功能时需要,具体获取请参见准备游戏信息
  engineParams.LogEnable = true;                         // 开启SDK日志记录
  engineParams.LogPath = Application.persistentDataPath; // 日志路径
  engineParams.LogSize = 10240;                          // 日志存储大小
  engineParams.CpAccessToken = cpAccessToken;            // HarmonyOS 开发者中心接入凭证（推荐）
  ```
3. 调用GameMediaEngine.Create方法创建游戏多媒体实例。
  ```
  IGameMMEEventHandler callBackHandler = new IGameMMEEventHandler(); // 创建回调对象
  ...
  GameMediaEngine engine = GameMediaEngine.Create(engineParams, callBackHandler);
  ```
4. 创建游戏多媒体实例时，您可进行相关回调处理。由于游戏多媒体SDK已对回调函数onCreate进行了封装，您只需注册OnEngineCreateCompleteEvent事件监听，并实现EngineCreateCompleteCallback委托函数即可。
  ```
  // 对创建事件进行监听
  callBackHandler.OnEngineCreateCompleteEvent += new EngineCreateCompleteCallback(EngineCreateImpl);
  
  // 监听处理
  void EngineCreateImpl(int code, string msg)
  {
     // 根据返回结果做相应业务逻辑处理
  }
  ```

#### 销毁实例

如需退出游戏应用，建议先完成实例销毁，减少内存资源的占用。

1. 引入头文件。
  ```
  using GMME;
  ```
2. 调用GameMediaEngine.Destory方法来销毁实例。
  ```
  GameMediaEngine.Destroy();
  ```
3. 销毁实例时，您可进行相关回调处理。由于游戏多媒体SDK已对回调函数onDestroy进行了封装，您只需注册OnDestroyEngineCompleteEvent事件监听，并实现DestroyEngineCompleteCallback委托函数即可。
  ```
  // 对销毁事件进行监听
  callBackHandler.OnDestroyEngineCompleteEvent += new DestroyEngineCompleteCallback(DestroyEngineImpl);
  
  // 监听处理
  void DestroyEngineImpl(int code, string msg)
  {
     // 根据返回结果做相应业务逻辑处理
  }
  ```
