---
title: "PC Adaptation"
source: https://developer.huawei.com/consumer/en/doc/doccenter-games/games-adapt-pc-platform-0000002330261222
fileName: games-adapt-pc-platform-0000002330261222
lang: en
section: "Development and testing > Game development > Games > HarmonyOS App - Game Zone > Multi-Device Adaptation"
updated: "2026-11-17 12:20:02"
---
# PC Adaptation

To expand the game usage scope, increase the user base, and improve the market competitiveness of the game, it is recommended that your game be adapted to PCs.

#### Adding a Device Type

Add

2in1

to the

deviceTypes

field in the

module.json5

file.

```
"deviceTypes": [
      "phone",
      "tablet",
      "2in1"
],
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/eb/v3/t_baJHH2SbK4_P3S9LqfYA/en-us_image_0000002383314953.png?HW-CC-KV=V1&HW-CC-Date=20261205T130655Z&HW-CC-Expire=31536000000&HW-CC-Sign=082C005D0956B6456349E2ADF320119A436AEF04DFDF51827288EED45EED7708)

#### Window Mode Adaptation

#### Supported Window Modes

Set

supportWindowMode

in the

module.json5

file to specify the window modes supported during game running.

```
// fullscreen indicates the full-screen mode, and floating indicates the free-from multi-window mode.
"supportWindowMode": ["floating", "fullscreen"]
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f9/v3/7zm6jzmLQ5CNKejeXDKSag/en-us_image_0000002383474649.png?HW-CC-KV=V1&HW-CC-Date=20261205T130655Z&HW-CC-Expire=31536000000&HW-CC-Sign=73563D9D707EDECD0FEE1CB13AFE966353F246FAE7BAA0EE2329B9C28552C7AE)

#### Setting the Window Size

In free-from multi-window mode, you can scale the game window in either of the following ways:

- (Recommended) Fix the aspect ratio of the window and set the minimum width. The following is an example:
  ```
  "maxWindowRatio": 1.5, // Set this parameter based on the actual situation.
  "minWindowRatio": 1.5, // Set this parameter based on the actual situation.
  "minWindowWidth": 800
  ```
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5f/v3/UO4cGZ6NQKmM8Xv8dCRPew/en-us_image_0000002349634522.png?HW-CC-KV=V1&HW-CC-Date=20261205T130655Z&HW-CC-Expire=31536000000&HW-CC-Sign=C81392EFD9ED392BAE730C08417FD6F0A0F08F9351625A7B181D7643EC075BC5)
- Fix the maximum and minimum width and height of the window. The following is an example:
  ```
  "minWindowWidth": 1080,
  "maxWindowWidth": 1080,        
  "minWindowHeight": 720,
  "maxWindowHeight": 720
  ```
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9a/v3/r-3E7O9GSXa-J9n296aHXw/en-us_image_0000002349794278.png?HW-CC-KV=V1&HW-CC-Date=20261205T130655Z&HW-CC-Expire=31536000000&HW-CC-Sign=B52F0962F917587439E685760D287AB7C94C7065EDA5B140CA54A63862100934)

#### Hiding the Title Bar and Dock Bar for the Maximized Window

Find the **Ability** class of the **Entry** module and listen for the **windowStatusChange** event in the **onWindowStageCreate** lifecycle function. When the window is maximized, you can call the **maximize** API to hide the title bar and dock bar.

When

supportWindowMode

is set to support both full-screen mode and free-from multi-window mode, the game is started in free-from multi-window mode. You can call the

maximize

API to enable the game to start in full-screen mode.

```
onWindowStageCreate(windowStage: window.WindowStage): void {
  super.setPageUri('pages/Index');
  super.onWindowStageCreate(windowStage);

  // The immersive mode is supported. Modify the code as follows:
  windowStage.getMainWindow((err, win) => {
    if (err?.code) {
      console.error('Failed to obtain the main window. Cause: ' + err.message);
      return;
    }
    win.setWindowDecorVisible(false);
    win.maximize(window.MaximizePresentation.ENTER_IMMERSIVE); // Start the game in full-screen mode.
    win.on("windowStatusChange", (status) => {
      if (status == window.WindowStatusType.MAXIMIZE) {
        win.maximize(window.MaximizePresentation.ENTER_IMMERSIVE); // Hide the title bar and dock bar when the window is maximized.
      }
    });
  });
}
```

#### Hiding the Title Bar

Find the **Ability** class of the **Entry** module, listen for the **windowStatusChange** event in the **onWindowStageCreate** lifecycle function, and call the **setWindowDecorVisible** API to hide the title bar.

```
onWindowStageCreate(windowStage: window.WindowStage): void {
  super.setPageUri('pages/Index');
  super.onWindowStageCreate(windowStage);

  windowStage.getMainWindow((err, win) => {
    if (err?.code) {
      console.error('Failed to obtain the main window. Cause: ' + err.message);
      return;
    }
    win.setWindowDecorVisible(false); // Hide the title bar.
    win.on("windowStatusChange", (status) => {
      if (status == window.WindowStatusType.MAXIMIZE) {
        win.maximize(window.MaximizePresentation.ENTER_IMMERSIVE); // Hide the title bar and dock bar when the window is maximized.
      }
    });
  });
}
```

#### Keyboard and Mouse Adaptation

Games can also be adapted to two main input devices: keyboard and mouse.

#### Cocos Creator 3.8.5/3.8.6

You are advised to upgrade the version to the latest.

Since Cocos Creator 3.8.7, the engine has supported keyboard and mouse adaptation.

#### Cocos Creator 2.4.14/2.4.15

Cocos Creator will support keyboard and mouse adaptation in version 2.4.16. For details, please refer to [#4397](https://github.com/cocos/engine-native/pull/4397/files) and [#18689](https://github.com/cocos/cocos-engine/pull/18689/files).

If you estimate that the workload for keyboard and mouse adaptation is low, you can directly listen for HarmonyOS keyboard and mouse events. The development procedure is as follows:

1. Build a HarmonyOS Next project in Cocos Creator.
2. Find the XComponent custom rendering component in the src/main/ets/pages/index.ets file, listen for keyboard and mouse events in its parent component, and use the postMessage method to send messages from the UI main thread to the Worker thread. The following is an example:
  ```
  build() {
      Flex({
        direction: FlexDirection.Column,
        alignItems: ItemAlign.Center,
        justifyContent: FlexAlign.Center
      } as FlexOptions) {
        XComponent({ id: 'xcomponentId', type: 'surface', libraryname: 'cocos' })
          .onLoad((context) => {
            // Set the cache directory in the ts layer.
            this.workPort.postMessage("onXCLoad", "XComponent");
          })
          .onDestroy(() => {
            console.log('cocos onDestroy')
          })
  
        ForEach(this.webViewArray, (item: WebViewInfo) => {
          CocosWebView({ viewInfo: item, workPort: this.workPort })
        }, (item: WebViewInfo): string => item.viewTag.toString())
  
        ForEach(this.videoArray, (item: VideoInfo) => {
          CocosVideoPlayer({ videoInfo: item, workPort: this.workPort })
        }, (item: VideoInfo): string => item.viewTag.toString())
      }
      // Listen for key events.
      .onKeyEvent((event: KeyEvent) => {
        let keyCode = event.keyCode;
        let action = event.type;
        this.workPort.postMessage("onKeyEvent", { keyCode, action });
      })
      // Listen for mouse events.
      .onMouse((event: MouseEvent) => {
        let mouseButton = event.button;
        let action = event.action;
        this.workPort.postMessage("onMouseEvent", { mouseButton, action });
      })
      .width('100%')
      .height('100%')
    }
  ```
3. Find the message processing function uiPort._messageHandle in src/main/ets/workers/cocos_worker.ts. When the onKeyEvent and onMouseEvent messages sent in the previous step are received, continue to call back Cocos. The procedure is as follows:
  1. Define the message processing method in Cocos and bind it to the global scope. The following is an example:
    ```
    onLoad: function () {
        globalThis.onKeyEvent = this.onKeyEvent.bind(this);
        globalThis.onMouseEvent = this.onMouseEvent.bind(this);
    },
    
    onKeyEvent(code, action) {
        console.log("onKeyEvent", code, action);
    },
    
    onMouseEvent(button, action) {
        console.log("onMouseEvent", button, action);
    },
    ```
  2. There are two scenarios based on the JavaScript engine used by Cocos:
    - Scenario 1: Cocos uses the Ark engine.
      The Worker thread and Cocos can directly communicate with each other through
      globalThis
      . Modify
      uiPort._messageHandle
      as follows:
      ```
      uiPort._messageHandle = function (e) {
        var data = e.data;
        var msg = data.data;
      
        switch (msg.name) {
          case "onXCLoad":
            const renderContext = cocos.getContext(ContextType.NATIVE_RENDER_API);
            renderContext.nativeEngineInit();
      
              launchEngine().then(() => {
                console.info('launch CC engine finished');
              }).catch(e => {
                console.error('launch CC engine failed');
              });
      
            // @ts-ignore
            globalThis.oh.postMessage = nativeContext.postMessage;
            // @ts-ignore
            globalThis.oh.postSyncMessage = nativeContext.postSyncMessage;
            renderContext.nativeEngineStart();
            break;
          case "onTextInput":
            nativeEditBox.onTextChange(msg.param);
            break;
          case "onComplete":
            nativeEditBox.onComplete(msg.param);
            break;
          case "onPageBegin":
            nativeWebView.shouldStartLoading(msg.param.viewTag, msg.param.url);
            break;
          case "onPageEnd":
            nativeWebView.finishLoading(msg.param.viewTag, msg.param.url);
            break;
          case "onErrorReceive":
            nativeWebView.failLoading(msg.param.viewTag, msg.param.url);
            break;
          case "onVideoEvent":
            nativeVideo.onVideoEvent(JSON.stringify(msg.param));
            break;
          case "backPress":
            appLifecycle.onBackPress();
            break;
          // Process a key message.
          case "onKeyEvent":
            if (typeof globalThis.onKeyEvent === 'function') {
              globalThis.onKeyEvent(msg.param.keyCode, msg.param.action);
            }
            break;
          // Process a mouse message.
          case "onMouseEvent":
            if (typeof globalThis.onMouseEvent === 'function') {
              globalThis.onMouseEvent(msg.param.mouseButton, msg.param.action);
            }
            break;
          default:
            hilog.info(0x0000, 'testTag', 'cocos worker: message type unknown:%{public}s', msg.name);
            console.error("cocos worker: message type unknown");
            break;
        }
      }
      ```
    - Scenario 2: Cocos uses the V8/JSVM engine.
      You can use the
      evalString
      method provided by the native layer of the engine to call back Cocos from the Worker thread. Modify
      uiPort._messageHandle
      as follows:
      ```
      uiPort._messageHandle = function (e) {
        var data = e.data;
        var msg = data.data;
      
        switch (msg.name) {
          case "onXCLoad":
            const renderContext = cocos.getContext(ContextType.NATIVE_RENDER_API);
            renderContext.nativeEngineInit();
      
              launchEngine().then(() => {
                console.info('launch CC engine finished');
              }).catch(e => {
                console.error('launch CC engine failed');
              });
      
            // @ts-ignore
            globalThis.oh.postMessage = nativeContext.postMessage;
            // @ts-ignore
            globalThis.oh.postSyncMessage = nativeContext.postSyncMessage;
            renderContext.nativeEngineStart();
            break;
          case "onTextInput":
            nativeEditBox.onTextChange(msg.param);
            break;
          case "onComplete":
            nativeEditBox.onComplete(msg.param);
            break;
          case "onPageBegin":
            nativeWebView.shouldStartLoading(msg.param.viewTag, msg.param.url);
            break;
          case "onPageEnd":
            nativeWebView.finishLoading(msg.param.viewTag, msg.param.url);
            break;
          case "onErrorReceive":
            nativeWebView.failLoading(msg.param.viewTag, msg.param.url);
            break;
          case "onVideoEvent":
            nativeVideo.onVideoEvent(JSON.stringify(msg.param));
            break;
          case "backPress":
            appLifecycle.onBackPress();
            break;
          // Process a key message.
          case "onKeyEvent":
            cocos.evalString(`onKeyEvent(${msg.param.keyCode}, ${msg.param.action})`);
            break;
          // Process a mouse message.
          case "onMouseEvent":
            cocos.evalString(`onMouseEvent(${msg.param.mouseButton}, ${msg.param.action})`);
            break;
          default:
            hilog.info(0x0000, 'testTag', 'cocos worker: message type unknown:%{public}s', msg.name);
            console.error("cocos worker: message type unknown");
            break;
        }
      }
      ```

#### LayaAir 1.X

You are advised to upgrade the LayaAir engine to the latest version and LayaAir Native SDK to [LayaAir Native SDK 1.0.14](https://ldc.layabox.com/layadownload/?type=layaairnative-LayaAir Native SDK 1.0.14) or later.

#### LayaAir 2.X

You are advised to upgrade the LayaAir engine to the latest version and LayaNative-Release to [LayaNative-Release-2.13.9.1](https://ldc2.layabox.com/layadownload/?language=en&type=layaairnative-LayaNative-Release-2.13.9.1) or later.

#### LayaAir 3.X

You are advised to upgrade the LayaAir engine to [LayaAir 3.3.3](https://www.layaair.com/#/engineDownload/LayaAir 3.3.3) or later.

#### Terms

| Overview | Description |
| --- | --- |
| Full-screen mode | The game content is displayed in a maximized manner on the computer screen. In this case, UI elements such as the taskbar and menu bar are usually hidden so that the game content occupies the entire screen, providing an immersive gaming experience for users. |
| Free-form multi-window mode | Window in non-full-screen mode. |
