---
title: "ArkWeb Process"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/web-component-process
fileName: web-component-process
lang: en
section: "Guides and API references > Guides > Application Framework > ArkWeb"
updated: "2026-12-02 11:49:43"
---
# ArkWeb Process

ArkWeb is a multi-process model, which consists of the application process, Web rendering process, Web GPU process, Web incubation process, and Foundation process.

The Web kernel has no limit on the memory size it requests.

**Figure 1** ArkWeb process model

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ba/v3/t7LPZoFQR4enfXji5vYdlw/en-us_image_0000002800109596.png?HW-CC-KV=V1&HW-CC-Date=20261205T130425Z&HW-CC-Expire=31536000000&HW-CC-Sign=3E45B5B3FD90D0CED81C5D497EF8424F7594B1B03826D779BF924A6A75CBF0BA)

- Web-related threads in the application process (unique for the application)
  - The application process is the main process, which includes the network thread, video thread, audio thread, and I/O thread.
  - It processes external APIs and callbacks of the **Web** component, and provides functionalities that require interaction with other system services, such as network requests and media services.
- Foundation process (unique in the system)
  Receives requests from the application process to spawn processes and manages the binding relationship between the application process and Web rendering process.
- Web incubation process (unique in the system)
  - Receives requests from the Foundation process and incubates the Web rendering and Web GPU processes.
  - Performs post-incubation processing such as sandbox privilege reduction and preloading of dynamic link libraries to improve performance.
- Web rendering process (shared or independent processes can be specified for multiple **Web** instances)
  - Runs the Web rendering process engine, which implements HTML parsing, typesetting, drawing, and rendering.
  - Runs the ArkWeb execution engine, which executes JavaScript and Web Assembly.
  - Provides APIs for applications to choose whether to share rendering processes among multiple **Web** instances, meeting requirements on security, stability, and memory usage in different scenarios.
  - Default policy: Share rendering processes on mobile devices to save memory, and use independent rendering processes on 2-in-1 devices to improve security and stability.
- Web GPU process (unique for an application)
  Responsible for interaction with GPU and RenderService, such as rasterization and composition for display. Improves the stability and security of the application process.

1. You can use [setRenderProcessMode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-webview-webviewcontroller#setrenderprocessmode12) to set the rendering process mode to single-process or multi-process.
  Mobile devices use single-process rendering by default, while 2-in-1 devices use multi-process rendering by default. You can call [getRenderProcessMode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-webview-webviewcontroller#getrenderprocessmode12) to query the current render subprocess mode, where the enumeration value 0 indicates single-process mode and the enumeration value 1 indicates multi-process mode. If the value passed to setRenderProcessMode is not within the [RenderProcessMode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-webview-e#renderprocessmode12) enumeration range, the system automatically uses multi-process rendering mode as the default setting.
  ```
  import { webview } from '@kit.ArkWeb';
  import { BusinessError } from '@kit.BasicServicesKit';
  
  @Entry
  @Component
  struct WebComponent {
    controller: webview.WebviewController = new webview.WebviewController();
  
    build() {
      Column() {
        Button('getRenderProcessMode')
          .onClick(() => {
            let mode = webview.WebviewController.getRenderProcessMode();
            console.info('getRenderProcessMode: ' + mode);
          })
        Button('setRenderProcessMode')
          .onClick(() => {
            try {
              webview.WebviewController.setRenderProcessMode(webview.RenderProcessMode.MULTIPLE);
            } catch (error) {
              console.error(`ErrorCode: ${(error as BusinessError).code},  Message: ${(error as     BusinessError).message}`);
            }
          })
        Web({ src: 'www.example.com', controller: this.controller })
      }
    }
  }
  ```
2. You can use [terminateRenderProcess](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-webview-webviewcontroller#terminaterenderprocess12) to stop the rendering process. If a rendering process is not started or has been destroyed, this operation does not have any impact. However, destroying a rendering process affects all other instances associated with it.
  ```
  import { webview } from '@kit.ArkWeb';
  
  @Entry
  @Component
  struct WebComponent {
    controller: webview.WebviewController = new webview.WebviewController();
  
    build() {
      Column() {
        Button('terminateRenderProcess')
          .onClick(() => {
            let result = this.controller.terminateRenderProcess();
            console.info('terminateRenderProcess result: ' + result);
          })
        Web({ src: 'www.example.com', controller: this.controller })
      }
    }
  }
  ```
3. You can use [onRenderExited](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-basic-components-web-events#onrenderexited9) to listen for the exit event of the rendering process to obtain the specific exit cause (such as OOM, crash, or normal exit). Multiple **Web** components may share the same rendering process. Therefore, each time the rendering process exits, each affected **Web** component triggers a corresponding callback.
  ```
  import { webview } from '@kit.ArkWeb';
  
  @Entry
  @Component
  struct WebComponent {
    controller: webview.WebviewController = new webview.WebviewController();
  
    build() {
      Column() {
        Web({ src: 'chrome://crash/', controller: this.controller })
          .onRenderExited((event) => {
            if (event) {
              console.info('reason:' + event.renderExitReason);
            }
          })
      }
    }
  }
  ```
4. You can use [onRenderProcessNotResponding](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-basic-components-web-events#onrenderprocessnotresponding12) and [onRenderProcessResponding](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-basic-components-web-events#onrenderprocessresponding12) to listen for the non-response status of the rendering process.
  When a **Web** component cannot process an input event or fails to navigate to a new URL within the expected time, the system determines that the web page process does not respond and triggers the **onRenderProcessNotResponding** callback. When a web page process does not respond for a long time, this callback may be triggered repeatedly until the process is restored to the normal running state. In this case, the **onRenderProcessResponding** callback is triggered.
  ```
  import { webview } from '@kit.ArkWeb';
  
  @Entry
  @Component
  struct WebComponent {
    controller: webview.WebviewController = new webview.WebviewController();
  
    build() {
      Column() {
        Web({ src: 'www.example.com', controller: this.controller })
          .onRenderProcessNotResponding((data) => {
            console.info('onRenderProcessNotResponding: [jsStack]= ' + data.jsStack +
              ', [process]=' + data.pid + ', [reason]=' + data.reason);
          })
      }
    }
  }
  ```
  ```
  import { webview } from '@kit.ArkWeb';
  
  @Entry
  @Component
  struct WebComponent {
    controller: webview.WebviewController = new webview.WebviewController();
  
    build() {
      Column() {
        Web({ src: 'www.example.com', controller: this.controller })
          .onRenderProcessResponding(() => {
            console.info('onRenderProcessResponding again');
          })
      }
    }
  }
  ```
5. Parameters of the [Web component](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-basic-components-web) cover the use of the multi-process model. **sharedRenderProcessToken** identifies the token of a shared rendering process specified by the current **Web** component. In multi-rendering process mode, **Web** components with the same token preferentially attempt to reuse the rendering process bound to the token. The token and the rendering process are bound in the initialization phase of the rendering process. Once a rendering process is no longer associated with any **Web** component, its binding to the token is removed.
  ```
  import { webview } from '@kit.ArkWeb';
  
  @Entry
  @Component
  struct WebComponent {
    controller1: webview.WebviewController = new webview.WebviewController();
    controller2: webview.WebviewController = new webview.WebviewController();
  
    build() {
      Column() {
        Web({ src: 'www.example.com', controller: this.controller1, sharedRenderProcessToken: '111' })
        Web({ src: 'www.w3.org', controller: this.controller2, sharedRenderProcessToken: '111' })
      }
    }
  }
  ```
