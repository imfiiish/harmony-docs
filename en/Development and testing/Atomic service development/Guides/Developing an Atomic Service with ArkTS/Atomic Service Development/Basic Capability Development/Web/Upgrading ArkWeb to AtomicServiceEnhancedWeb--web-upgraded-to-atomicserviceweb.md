---
title: "Upgrading ArkWeb to AtomicServiceEnhancedWeb"
source: https://developer.huawei.com/consumer/en/doc/doccenter-atomic-service/web-upgraded-to-atomicserviceweb
fileName: web-upgraded-to-atomicserviceweb
lang: en
section: "Development and testing > Atomic service development > Guides > Developing an Atomic Service with ArkTS > Atomic Service Development > Basic Capability Development > Web"
updated: "2026-11-19 02:50:21"
---
# Upgrading ArkWeb to AtomicServiceEnhancedWeb

**AtomicServiceEnhancedWeb** will no longer support APIs such as [registerJavaScriptProxy](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-webview-webviewcontroller#registerjavascriptproxy) and [runJavaScript](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-webview-webviewcontroller#runjavascript). To call the object methods of the ArkTS atomic service page on the webpage loaded by the **Web** component, you can use the APIs provided by the JS SDK for obtaining necessary data. If the JS SDK APIs cannot meet the requirements, you can still opt for the parameter passing approach. Specifically, you can obtain the result of the object method executed by the ArkTS atomic service page and pass the result to the webpage loaded by the **Web** component.

To display a webpage, an atomic service can use **AtomicServiceEnhancedWeb** with business domain name configured to carry the page content. **AtomicServiceEnhancedWeb** can run without being injected into ASCF. For details about how to configure and develop **AtomicServiceEnhancedWeb**, see the following relevant guides:

[AtomicServiceEnhancedWeb Development Guide](https://developer.huawei.com/consumer/en/doc/doccenter-atomic-service/components-atomicserviceenhancedweb), [AtomicServiceEnhancedWeb Reference](https://developer.huawei.com/consumer/en/doc/doccenter-atomic-service/components-atomicserviceenhancedweb), [Configuring Business Domain Names](https://developer.huawei.com/consumer/en/doc/doccenter-atomic-service/agc-help-harmonyos-business-domain)

#### Passing Parameters Through src

Example of passing login authentication session information:

When **WebView** is used, account login is conducted on HTML5 pages, which calls the account login API of the atomic service through APIs such as **registerJavaScriptProxy** to obtain related login parameters.

When **AtomicServiceEnhancedWeb** is used, account login is conducted on the ArkTS atomic service page, from which login information is passed through **src** to HTML5 pages; the HTML5 pages then store the received login information locally for future use.

The format of parameters passed through **src** is as follows:

```
src = `https://xx.com/login?authcode=${authcode}`;
```

Do not pass sensitive information to URL parameters. To obtain sensitive information, you are advised to connect to the server.

**Example**

- Implementation of **login.ets**
  ```
  import { authentication } from '@kit.AccountKit';
  import { hilog } from '@kit.PerformanceAnalysisKit';
  import { AtomicServiceEnhancedWeb, AtomicServiceEnhancedWebController } from '@atomicservice/ascfapi';
  @Entry
  @Component
  struct LoginPage {
    @State authorizationCode: string = '';
    @State src: ResourceStr = 'resource://rawfile/login.html';
    @State controller: AtomicServiceEnhancedWebController = new AtomicServiceEnhancedWebController();
    navPathStack: NavPathStack = new NavPathStack();
    async getAuthorizationCode() {
      // Create a sign-in request and set parameters.
      let loginRequest = new authentication.HuaweiIDProvider().createLoginWithHuaweiIDRequest();
      // Indicates whether to forcibly display the HUAWEI ID sign-in page when a player has not signed in.
      loginRequest.forceLogin = true;
      loginRequest.state = 'xxx';
      // Execute the sign-in request.
      try {
        let controller = new authentication.AuthenticationController(this.getUIContext().getHostContext());
        controller.executeRequest(loginRequest, (err, data) => {
          if (err) {
            hilog.error(0x0000, 'testTag', 'login fail, error: %{public}s', JSON.stringify(err));
            return;
          }
          let loginWithHuaweiIDResponse = data as authentication.LoginWithHuaweiIDResponse;
          let state = loginWithHuaweiIDResponse.state;
          if (state != undefined && loginRequest.state != state) {
            hilog.error(0x0000, 'testTag', 'login fail,The state is different: %{public}s',
              JSON.stringify(loginWithHuaweiIDResponse));
            return;
          }
          hilog.info(0x0000, 'testTag', 'login success, %{public}s', JSON.stringify(loginWithHuaweiIDResponse));
          let loginWithHuaweiIDCredential = loginWithHuaweiIDResponse.data!;
          this.authorizationCode = loginWithHuaweiIDCredential.authorizationCode!;
        });
      } catch (error) {
        hilog.error(0x0000, 'testTag', 'login failed: %{public}s', JSON.stringify(error));
      }
    }
    async aboutToAppear() {
      await this.getAuthorizationCode();
    }
    build() {
      NavDestination() {
        if(this.authorizationCode){
          AtomicServiceEnhancedWeb({
            src: this.src + `?AuthorizationCode=${this.authorizationCode}`,
            navPathStack: this.navPathStack,
            controller: this.controller
          })
        }
      }
      .onReady((context: NavDestinationContext) => {
        this.navPathStack = context.pathStack;
      })
    }
  }
  @Builder
  export function AtomicServiceEnhancedWebPageBuilder(name: string, param: Object) {
    LoginPage()
  }
  ```
- Implementation of **login.html**
  ```
  <!DOCTYPE html>
  <html>
  <style type="text/css">
      body { padding-left: 30px; }
      h1 { font-size: 100px; }
      .button { font-size: 80px; margin: 8px 0px; padding: 8px 15px; border-radius: 10px; color: #fff; background-color: #007bff; border-color: #007bff; border: 1px solid transparent; }
      .button_error { color: #fff; background-color: #dc3545; border-color: #dc3545; }
  </style>
  <body>
  <h1>H5 Page</h1>
  <br/>
  <button type="button" class="button" onclick="getUrlParams()">Obtain the AuthorizationCode parameter</button>;
  <p id="demo"></p>
  <script src="../dist/aseweb-sdk.umd.js"></script>
  <script>
      function getUrlParams() {
          const params = {};
          const url = window.location.href;
          const urlObj = new URL(url);
          for (const [key, value] of urlObj.searchParams.entries()) {
          params[key] = value;
          document.getElementById("demo").innerText = params[key];
       }
      return params;
  }
  </script>
  </body>
  </html>
  ```

#### Passing Parameters Through Routes

You can pass parameters through routes in scenarios where users are redirected from HTML5 pages to ArkTS atomic service pages — for tasks such as linking accounts or invoking native real-name authentication.

Example of account linking:

When **AtomicServiceEnhancedWeb** is used, account linking and unlinking are conducted on the ArkTS atomic service page, which is redirected through the route. In addition, pass parameters through the redirection route from the HTML5 page to the ArkTS atomic service page.

The format of parameters passed through routes is as follows:

```
has.router.pushPath('LoginPage','xxxxx')
```

**Example**

- Implementation of **login.html**
  ```
  <!DOCTYPE html>
  <html>
  <meta charset="utf-8">
  <style>
      body { padding-left: 30px; }
      h1 { font-size: 100px; }
      .button { font-size: 80px; margin: 8px 0px; padding: 8px 15px; border-radius: 10px; color: #fff; background-color: #007bff; border-color: #007bff; border: 1px solid transparent; }
      .button_error { color: #fff; background-color: #dc3545; border-color: #dc3545; }
  </style>
  <body>
  <h1>H5 Page</h1>
  <br/>
  <button type="button" class="button" onclick="pushPath('LoginPage', 'xxxxx')">HTML5 page passes parameters</button>
  <p id="demo"></p>
  <script src="../dist/aseweb-sdk.umd.js"></script>
  <script>
      function pushPath(name, param, animated, onPop) {
          has.navPathStack.pushPath({
              name: name,
              param: param,
              animated: animated,
              onPop: onPop,
              callback: (err, res) => commonCallback('pushPath', err, res)
          });
      }
      let onPop = event => {
          consoleLog('pushPath onPop event=' + JSON.stringify(event));
      };
  </script>
  </body>
  </html>
  ```
- Implementation of **LoginPage.ets**
  ```
  import { AtomicServiceEnhancedWeb, AtomicServiceEnhancedWebController } from '@atomicservice/ascfapi';
  
  @Entry
  @Component
  struct LoginPage {
    @State src: ResourceStr = 'resource://rawfile/login.html';
    @State param: object | string = '';
    @State controller: AtomicServiceEnhancedWebController = new AtomicServiceEnhancedWebController();
    navPathStack: NavPathStack = new NavPathStack();
  
    build() {
      NavDestination() {
        if (this.param ) {
          Column() {
            Text('Receive parameters passed by the HTML5 page: ${this.param}')
          }
          .width('100%')
        } else {
          AtomicServiceEnhancedWeb({
            src: this.src,
            navPathStack: this.navPathStack,
            controller: this.controller
          })
        }
      }
      .onReady((context: NavDestinationContext) => {
        this.navPathStack = context.pathStack;
        this.param = context.pathInfo?.param as string
      })
    }
  }
  
  @Builder
  export function AtomicServiceEnhancedWebPageBuilder(name: string, param: Object) {
    LoginPage()
  }
  ```
- Implementation of **MainPage.ets**
  ```
  @Entry
  @Component
  struct MainPage {
    navPathStack: NavPathStack = new NavPathStack();
    
    @Builder
    NavPathStackComponent(name: string, page: string, param?: object): void {
      Button(name)
        .type(ButtonType.Capsule)
        .width('60%')
        .margin({
          top: '50px'
        }).onClick(() => {
        this.navPathStack.pushPath({ name: page, param: param });
      })
    }
  
    build() {
      Navigation(this.navPathStack) {
        Row() {
          Column() {
            this.NavPathStackComponent('LoginPage', 'LoginPage')
          }.width('100%')
        }.height('100%')
      }.title('XXX')
    }
  }
  ```
  [Create route navigation](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-navigation-navigation) and add the corresponding route to the **route_map.json** file.
  ```
  {
    "name": "LoginPage",
    "pageSourceFile": "src/main/ets/pages/LoginPage.ets",
    "buildFunction": "AtomicServiceEnhancedWebPageBuilder",
    "data": {
      "description": "this is LoginPage"
    }
  }
  ```

#### Migration of Common APIs/Attributes

- controller
  Replaces **AtomicServiceEnhancedWebController**.
  ```
  // xxx.ets
   import { AtomicServiceEnhancedWeb, AtomicServiceEnhancedWebController } from '@atomicservice/ascfapi';
   @Entry
   @Component
   struct WebComponent {
   @State controller: AtomicServiceEnhancedWebController = new AtomicServiceEnhancedWebController();
    build() {
    Column() {
      AtomicServiceEnhancedWeb({
        src: 'www.example.com',
        controller: this.controller
      })
     }
    }
   }
  ```
- javaScriptAccess
  The default value is **true**. You do not need to set this parameter separately.
- domStorageAccess
  The default value is **true**. You do not need to set this parameter separately.
- mixedMode
  Use case:
  ```
  // xxx.ets
  import { AtomicServiceEnhancedWeb, AtomicServiceEnhancedWebController } from '@atomicservice/ascfapi';
  @Entry
  @Component
   struct WebComponent {
     @State controller: AtomicServiceEnhancedWebController = new AtomicServiceEnhancedWebController();
     @State mixedMode: MixedMode = MixedMode.All;
     build() {
       Column() {
         AtomicServiceEnhancedWeb({
           src: 'www.example.com',
           controller: this.controller,
        mixedMode: this.mixedMode
         })
       }
     }
   }
  ```
- darkMode
  Use case:
  ```
  // xxx.ets
  import { AtomicServiceEnhancedWeb, AtomicServiceEnhancedWebController } from '@atomicservice/ascfapi';
  @Entry
  @Component
   struct WebComponent {
     @State controller: AtomicServiceEnhancedWebController = new AtomicServiceEnhancedWebController();
     @State mode: WebDarkMode = WebDarkMode.On;
     build() {
       Column() {
         AtomicServiceEnhancedWeb({
           src: 'www.example.com',
           controller: this.controller,
           darkMode: this.mode,
         })
       }
     }
   }
  ```
- forceDarkAccess
  Use case:
  ```
  // xxx.ets
  import { AtomicServiceEnhancedWeb, AtomicServiceEnhancedWebController } from '@atomicservice/ascfapi';
  @Entry
  @Component
  struct WebComponent {
     @State controller: AtomicServiceEnhancedWebController = new AtomicServiceEnhancedWebController();
     @State access: boolean = true;
     build() {
       Column() {
      AtomicServiceEnhancedWeb({
        src: 'www.example.com',
        controller: this.controller,
        forceDarkAccess: this.access
        })
       }
     }
   }
  ```
- fileAccess
  The default value is **false** in **AtomicServiceEnhancedWeb**. Only the file protocol resources in the read-only resource directory **/data/storage/el1/bundle/entry/resources/resfile** can be accessed. Files in the **rawfile** directory are not restricted by this property. (You can obtain the rawfiles using **$rawfile(filepath/filename)**.) This API cannot be customized in **AtomicServiceEnhancedWeb** and you need to delete it.
- onlineImageAccess
  The default value is **True** in **AtomicServiceEnhancedWeb**. This API cannot be customized in **AtomicServiceEnhancedWeb** and you need to delete it.
- imageAccess
  The default value is **True** in **AtomicServiceEnhancedWeb**. This API cannot be customized in **AtomicServiceEnhancedWeb** and you need to delete it.
- geolocationAccess
  This API is not supported in **AtomicServiceEnhancedWeb**. You can use **has.location.getLocation()** on HTML5 pages instead.
- onGeolocationShow
  This API is not supported in **AtomicServiceEnhancedWeb**. You can use **has.location.getLocation()** on HTML5 pages instead.
- onPageEnd
  Use case:
  ```
  // xxx.ets
  import { AtomicServiceEnhancedWeb, AtomicServiceEnhancedWebController } from '@atomicservice/ascfapi';
  @Entry
    @Component
    struct WebComponent {
    @State controller: AtomicServiceEnhancedWebController = new AtomicServiceEnhancedWebController();
     build() {
      Column() {
      AtomicServiceEnhancedWeb({
        src: 'www.example.com',
        controller: this.controller,
            onPageBegin: (event: OnPageBeginEvent) => {
          console.info(`AtomicServiceEnhancedWeb onPageBegin event=${JSON.stringify({ url: event.url })}`);
          }
         })
       }
     }
   }
  ```
- onPageBegin
  Use case:
  ```
  // xxx.ets
  import { AtomicServiceEnhancedWeb, AtomicServiceEnhancedWebController } from '@atomicservice/ascfapi';
  @Entry
  @Component
    struct WebComponent {
      @State controller: AtomicServiceEnhancedWebController = new AtomicServiceEnhancedWebController();
      build() {
        Column() {
          AtomicServiceEnhancedWeb({
            src: 'www.example.com',
            controller: this.controller,
            onPageBegin: (event: OnPageBeginEvent) => {
              console.info(`AtomicServiceEnhancedWeb onPageBegin event=${JSON.stringify({ url: event.url })}`);
            }
          })
        }
      }
    }
  ```
- onErrorReceive
  Use case:
  ```
  // xxx.ets
  import { AtomicServiceEnhancedWeb, AtomicServiceEnhancedWebController } from '@atomicservice/ascfapi';
  @Entry
  @Component
  struct WebComponent {
    @State controller: AtomicServiceEnhancedWebController = new AtomicServiceEnhancedWebController();
      build() {
      Column() {
        AtomicServiceEnhancedWeb({
          src: 'www.example.com',
          controller: this.controller,
          onErrorReceive: (event: OnErrorReceiveEvent) => {
            console.info(`AtomicServiceEnhancedWeb onErrorReceive event=${JSON.stringify({
              requestUrl: event.request?.getRequestUrl(),
              requestMethod: event.request?.getRequestMethod(),
              errorCode: event.error?.getErrorCode(),
              errorInfo: event.error?.getErrorInfo()
            })}`);
          },
        })
      }
    }
  }
  ```
- onHttpErrorReceive
  Use case:
  ```
  // xxx.ets
  import { AtomicServiceEnhancedWeb, AtomicServiceEnhancedWebController } from '@atomicservice/ascfapi';
  @Entry
  @Component
  struct WebComponent {
    @State controller: AtomicServiceEnhancedWebController = new AtomicServiceEnhancedWebController();
    build() {
      Column() {
        AtomicServiceEnhancedWeb({
          src: 'www.example.com',
          controller: this.controller,
            onHttpErrorReceive: (event: OnHttpErrorReceiveEvent) => {
            console.info(`AtomicServiceEnhancedWeb onHttpErrorReceive event=${JSON.stringify({
              requestUrl: event.request?.getRequestUrl(),
              requestMethod: event.request?.getRequestMethod(),
              responseCode: event.response?.getResponseCode(),
              responseData: event.response?.getResponseData(),
            })}`);
          },
        })
      }
    }
  }
  ```
- onShowFileSelector
  This API is not supported in **AtomicServiceEnhancedWeb**. You can use **has.request.uploadFile()** or **has.photoViewPicker.select()** on HTML5 pages instead. An example is as follows:
  ```
  <script type="text/javascript">
      let filePath1;
      let filePath2;
      function downloadImage(url) {
          has.request.downloadFile({
              url: url,
              callback: (err, res) => {
                  commonCallback('downloadImage', err, res);
                  filePath1 = res.uri;
              }
          });
      }
      function chooseImage() {
          has.photoViewPicker.select({
              callback: (err, res) => {
                  commonCallback('chooseImage', err, res);
                  if (res.photoUris && res.photoUris.length > 0) {
                      filePath2 = res.photoUris[0];
                  }
              }
          });
      }
      function uploadFile(filePath) {
          if (!filePath) {
              consoleError('filePath is null');
              return;
          }
          has.request.uploadFile({
              url: 'https://www.baidu.com/upload',
              header: { 'Accept': '*/*' },
              method: 'POST',
              files: [{
                  filename: '123456.jpg',
                  name: 'file',
                  uri: filePath,
                  type: 'jpg'
              }],
              data: [{
                  name: 'key1',
                  value: 'value1'
              }],
              callback: (err, res) => commonCallback('uploadImage', err, res)
          });
      }
      function uploadFileAll() {
          let files = [];
          if (filePath1) {
              files.push({
                  filename: '123456.jpg',
                  name: 'file',
                  uri: filePath1,
                  type: 'jpg'
              });
          }
          if (filePath2) {
              files.push({
                  filename: '345678.jpg',
                  name: 'file',
                  uri: filePath2,
                  type: 'jpg'
              });
          }
          has.request.uploadFile({
              url: 'http://www.baidu.com/upload',
              header: { 'Accept': '*/*' },
              method: 'POST',
              files: files,
              data: [],
              callback: (err, res) => commonCallback('uploadImage', err, res)
          });
      }
  </script>
  ```
- onLoadIntercept
  Use case:
  ```
  // xxx.ets
  import { AtomicServiceEnhancedWeb, AtomicServiceEnhancedWebController } from '@atomicservice/ascfapi';
  @Entry
  @Component
  struct WebComponent {
    @State controller: AtomicServiceEnhancedWebController = new AtomicServiceEnhancedWebController();
    build() {
      Column() {
        AtomicServiceEnhancedWeb({
          src: 'www.example.com',
          controller: this.controller,
          onLoadIntercept: (event: OnLoadInterceptEvent) => {
            console.info("AtomicServiceEnhancedWeb onLoadIntercept event = " + JSON.stringify({
              getRequestUrl: event.data.getRequestUrl(),
              getRequestMethod: event.data.getRequestMethod(),
              getRequestHeader: JSON.stringify(event.data.getRequestHeader()),
              isRequestGesture: event.data.isRequestGesture(),
              isMainFrame: event.data.isMainFrame(),
              isRedirect: event.data.isRedirect(),
            }));
            return false;
          }
        })
      }
    }
  }
  ```
- onControllerAttached
  Use case:
  ```
  // xxx.ets
  import { AtomicServiceEnhancedWeb, AtomicServiceEnhancedWebController } from '@atomicservice/ascfapi';
  @Entry
  @Component
  struct WebComponent {
    @State controller: AtomicServiceEnhancedWebController = new AtomicServiceEnhancedWebController();
    build() {
      Column() {
        AtomicServiceEnhancedWeb({
          src: 'www.example.com',
          controller: this.controller,
          onControllerAttached: () => {
            console.info('AtomicServiceEnhancedWeb onControllerAttached');
            this.controller.setCustomUserAgent('Mozilla/5.1 (Phone; OpenHarmony 5.0) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/114.0.0.0 Safari/537.36  ArkWeb/4.1.6.1 Mobile');
          }
        })
      }
    }
  }
  ```
- setWebDebuggingAccess
  Currently, the debug certificate is supported by default.
- accessBackward
  Use case:
  ```
  // xxx.ets
  import { AtomicServiceEnhancedWeb, AtomicServiceEnhancedWebController } from '@atomicservice/ascfapi';
  @Entry
  @Component
  struct WebComponent {
    @State controller: AtomicServiceEnhancedWebController = new AtomicServiceEnhancedWebController();
    build() {
      Column() {
        Button('accessBackward')
          .onClick(() => {
            let result = this.controller.accessBackward()
            console.info('result:' + result)
          })
        AtomicServiceEnhancedWeb({
          src: 'www.example.com',
          controller: this.controller
        })
      }
    }
  }
  ```
- accessForward
  Use case:
  ```
  // xxx.ets
  import { AtomicServiceEnhancedWeb, AtomicServiceEnhancedWebController } from '@atomicservice/ascfapi';
  @Entry
  @Component
  struct WebComponent {
    @State controller: AtomicServiceEnhancedWebController = new AtomicServiceEnhancedWebController();
    build() {
      Column() {
        Button('accessForward')
          .onClick(() => {
            let result = this.controller.accessForward()
            console.info('result:' + result)
          })
        AtomicServiceEnhancedWeb({
          src: 'www.example.com',
          controller: this.controller
        })
      }
    }
  }
  ```
- accessStep
  Use case:
  ```
  // xxx.ets
  import { AtomicServiceEnhancedWeb, AtomicServiceEnhancedWebController } from '@atomicservice/ascfapi';
  @Entry
  @Component
  struct WebComponent {
    @State controller: AtomicServiceEnhancedWebController = new AtomicServiceEnhancedWebController();
    build() {
      Column() {
        Button('accessStep')
          .onClick(() => {
            let result = this.controller.accessStep(-1)
            console.info('result:' + result)
          })
        AtomicServiceEnhancedWeb({
          src: 'www.example.com',
          controller: this.controller
        })
      }
    }
  }
  ```
- forward
  Use case:
  ```
  // xxx.ets
  import { AtomicServiceEnhancedWeb, AtomicServiceEnhancedWebController } from '@atomicservice/ascfapi';
  @Entry
  @Component
  struct WebComponent {
    @State controller: AtomicServiceEnhancedWebController = new AtomicServiceEnhancedWebController();
    build() {
      Column() {
        Button('forward')
          .onClick(() => {
            this.controller.forward();
          })
        AtomicServiceEnhancedWeb({
          src: 'www.example.com',
          controller: this.controller
        })
      }
    }
  }
  ```
- backward
  Use case:
  ```
  // xxx.ets
  import { AtomicServiceEnhancedWeb, AtomicServiceEnhancedWebController } from '@atomicservice/ascfapi';
  @Entry
  @Component
  struct WebComponent {
    @State controller: AtomicServiceEnhancedWebController = new AtomicServiceEnhancedWebController();
    build() {
      Column() {
        Button('accessStep')
          .onClick(() => {
            let result = this.controller.accessStep(-1)
            console.info('result:' + result)
          })
        AtomicServiceEnhancedWeb({
          src: 'www.example.com',
          controller: this.controller
        })
      }
    }
  }
  ```
- clearHistory
  Use **has.router.clear()**/**has.navPathStack.clear()** instead.
- refresh
  Use case:
  ```
  // xxx.ets
  import { AtomicServiceEnhancedWeb, AtomicServiceEnhancedWebController } from '@atomicservice/ascfapi';
  @Entry
  @Component
  struct WebComponent {
    @State controller: AtomicServiceEnhancedWebController = new AtomicServiceEnhancedWebController();
    build() {
      Column() {
        Button('refresh')
          .onClick(() => {
            this.controller.refresh();
          })
        AtomicServiceEnhancedWeb({
          src: 'www.example.com',
          controller: this.controller
        })
      }
    }
  }
  ```
- loadData
  You are advised to write data to the HTML local storage to replace **loadUrl**.
- getUserAgent
  Use case:
  ```
  // xxx.ets
  import { AtomicServiceEnhancedWeb, AtomicServiceEnhancedWebController } from '@atomicservice/ascfapi';
  @Entry
  @Component
  struct WebComponent {
    @State controller: AtomicServiceEnhancedWebController = new AtomicServiceEnhancedWebController();
    build() {
      Column() {
        Button('getUserAgent')
          .onClick(() => {
            let userAgent = this.controller.getUserAgent();
          })
        AtomicServiceEnhancedWeb({
          src: 'www.example.com',
          controller: this.controller
        })
      }
    }
  }
  ```
- setCustomUserAgent
  Use case:
  ```
  // xxx.ets
  import { AtomicServiceEnhancedWeb, AtomicServiceEnhancedWebController } from '@atomicservice/ascfapi';
  @Entry
  @Component
  struct WebComponent {
    @State controller: AtomicServiceEnhancedWebController = new AtomicServiceEnhancedWebController();
    build() {
      Column() {
        AtomicServiceEnhancedWeb({
          src: 'www.example.com',
          controller: this.controller,
          onControllerAttached: () => {
            this.controller.setCustomUserAgent('Mozilla/5.1 (Phone; OpenHarmony 5.0) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/114.0.0.0 Safari/537.36  ArkWeb/4.1.6.1 Mobile');
          }
        })
      }
    }
  }
  ```
