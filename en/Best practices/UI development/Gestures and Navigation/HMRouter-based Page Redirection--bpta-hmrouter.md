---
title: "HMRouter-based Page Redirection"
source: https://developer.huawei.com/consumer/en/doc/doccenter-ui-dev/bpta-hmrouter
fileName: bpta-hmrouter
lang: en
section: "Best practices > UI development > Gestures and Navigation"
updated: "2026-11-23 13:48:42"
---
# HMRouter-based Page Redirection

#### Overview

HMRouter is a solution for page redirection on HarmonyOS applications. You can install, configure, and quickly get started with HMRouter by referring to [HMRouter Usage Guide](https://gitcode.com/HarmonyOS_Samples/HMRouter/blob/master/README_en.md#hmrouter-usage). This topic describes how to use the HMRouter framework in various development scenarios. The following features are provided:

- Uses custom annotations to implement route redirection.
- Supports the HAR or HSP file.
- Supports route interception and route lifecycle.
- Simplifies custom animation configuration, for example, configuring the global animation or specifying the switching animation of a specific page.
- Supports singleton page and Dialog page.

The bottom layer of the framework encapsulates related **Navigation** capabilities to help you reduce the attention to **Navigation** details and improve development efficiency. In addition, the framework enhances the page redirection capability, such as route interception and singleton pages. The following describes how to use the HMRouter framework in the scenarios such as page redirection, dialog box, transition animation, data loading, and maintenance and debugging.

#### Page Redirection

#### Page Redirection and Return

HMRouter provides the page redirection and return function based on custom annotations. The procedure is as follows:

1. Add the @HMRouter annotation to the page that needs redirection and set the pageUrl parameter. In the sample code, the parameter is set to ProductContent.
  ```
  @HMRouter({ pageUrl: 'ProductContent' })
  @Component
  export struct ProductContent {
    // ...
    @State param: ParamsType | null = null;
  
    aboutToAppear(): void {
      this.param = HMRouterMgr.getCurrentParam() as ParamsType;
    }
  
    // ...
  }
  ```
2. Call the to() method provided by HMRouterMgr at positions requiring page redirection, configuring the target page's address in the parameters. Use the withParam argument to pass any required parameters. You can also configure the unique navigationId for the page stack. You are advised to manually specify a navigationId when using multiple HMNavigation instances, whereas for a single instance, this parameter can be omitted as the system will handle it automatically. The onResult parameter is used to set a callback triggered when the user returns to the current page from another page. Within this callback, obtain the source page that initiated the navigation via srcPageInfo.name and retrieve any data returned to the current page via the result property.
  ```
  HMRouterMgr.to('ProductContent')
    .withNavigation('mainNavigationId')
    .withParam({ a: 1, b: 2 })
    .onResult((popInfo: HMPopInfo) => {
      const pageName = popInfo.srcPageInfo.name;
      const params = popInfo.result;
    })
    .pushAsync();
  ```
3. On the target page, use HMRouterMgr.getCurrentParam() to obtain the passed page parameters.
  ```
  @Component
  export struct ProductContent {
    // ...
    @State param: ParamsType | null = null;
  
    aboutToAppear(): void {
      this.param = HMRouterMgr.getCurrentParam() as ParamsType;
    }
  
    // ...
  }
  ```
4. To use the page return function, you can use pop() provided by HMRouterMgr in the corresponding service logic location to return the page. This method supports navigationId. In addition, HMRouter can pass parameters to the returned page by configuring the param.
  ```
  HMRouterMgr.pop({ navigationId: 'mainNavigationId', param: this.param });
  ```

#### Returning to the Target Page After Multiple Page Redirection

If the page redirection path is **HomePage** > **PageA** > **PageB** > **PageC** and you want to directly return to **HomePage** from **PageC** with parameters, simply use the **to()** method provided by **HMRouterMgr** with the target page address and relevant parameters. This enables a direct return to the specified page along with the passed data.

```
HMRouterMgr.to('MainPage')
  .withNavigation('mainNavigationId')
  .withParam(0)
  .pushAsync();
```

**Figure 1**Returning to a specified page 
![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/94/v3/LcEa622-S8KuacODI5OFpQ/en-us_image_0000002823964659.png?HW-CC-KV=V1&HW-CC-Date=20261205T130732Z&HW-CC-Expire=31536000000&HW-CC-Sign=DED763467F68A7C776530DFF30D536DBBCC25A1D5B5960FB4DFDB97478490B8F)

#### Redirecting to the Login Page When the Application is not Logged In

When a user does not log in to an application, the login page is automatically redirected to when the user taps some application content. To implement this scenario by using the HMRouter, perform the following steps:

1. Define the interceptor class LoginCheckInterceptor to implement the IHMInterceptor API.
2. Add the @HMInterceptor annotation to the defined interceptor class and set interceptorName to LoginCheckInterceptor.
3. Implement the asynchronous intercept method of the IHMInterceptor. In this method, control the navigation target based on the current login status.
  1. If the user has logged in, call chain.onContinue() to proceed with the original navigation.
  2. If the user has not logged in, prompt the user to log in with a toast, then navigate to the login page, and finally call chain.onIntercept() to intercept the navigation request.
    ```
    @HMInterceptor({ interceptorName: 'LoginCheckInterceptor' })
    export class LoginCheckInterceptor implements IHMInterceptor {
      async intercept(chain: IHMInterceptorChain): Promise<void> {
        const info = chain.getRouterInfo();
        const context = chain.getContext();
        // ...
          if (!!AppStorage.get('isLogin')) {
            await chain.onContinue();
          } else {
            info.context.getPromptAction().showToast({ message: 'Please log in first.' });
            HMRouterMgr.push({
              pageUrl: 'loginPage',
              skipAllInterceptor: true
            });
            await chain.onIntercept();
          }
          // ...
      }
    }
    ```
4. Set the interceptors parameter of @HMRouter on the page to be intercepted. Multiple interceptors can be configured on one page. Therefore, the associated interceptor names need to be encapsulated into an array for input.

The figure below shows the effect.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4c/v3/WrkHi-fwSAa6ppCt1-S8GQ/en-us_image_0000002795564610.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130732Z&HW-CC-Expire=31536000000&HW-CC-Sign=ABB3CE2C4AE0B9677630C5AD68D5E2A3536B47E83D0BE849E68E72AB725A4F8C)

#### Redirecting to a Singleton Page

If an application has pages that consume resources greatly during initialization and need to be reused, you can use a singleton page. The video playback page in a video application is one of the typical service scenarios. This page requires video decoder resources and initialization, and this page frequently appears in the video application. To solve this problem, set the singleton parameter in the @HMRouter annotation to **true**.

```
@HMRouter({
  pageUrl: 'liveHome',
  singleton: true,
  animator: 'liveInteractiveAnimator',
  lifecycle: 'liveHomeLifecycle'
})
@Component
export struct LiveHome {
  // ...
}
```

#### Dialog Box

#### Setting a Page to the Dialog Box Type

In the HMRouter framework, set **dialog** of the @HMRouter annotation to **true** and then the current page can be used as a dialog box.

```
@HMRouter({
  pageUrl: PageConstant.PRIVACY_DIALOG_DETAIL,
  dialog: true,
  // ...
})
@Component
export struct PrivacyDialogDetail {
  // ...
}
```

#### Displaying a Dialog Box for Confirmation

When a user returns from a specific page, the application requires the user to confirm the return operation on a dialog box. For example, when a user wants to exit the order payment page, a dialog box is displayed to ask for confirmation. The page exit logic is executed only after the user confirms. In this scenario, you can use a dialog-type page combined with a custom lifecycle to implement this feature. The procedure is as follows:

1. You need to develop a custom dialog box based on service requirements.
  ```
  @HMRouter({ pageUrl: 'PayCancel', dialog: true, animator:'PayCancelDialog' })
  @Component
  export struct PayCancel {
    // ...
    build() {
      Stack({ alignContent: Alignment.Center }) {
        ConfirmDialog({
          title: PayConstants.PAY_CANCEL_TITLE,
          content: PayConstants.PAY_CANCEL_CONTENT,
          leftButtonName: PayConstants.PAY_CANCEL_BUTTON1,
          rightButtonName: PayConstants.PAY_CANCEL_TITLE,
          leftButtonFunc: () => {
            HMRouterMgr.popAsync({
              navigationId: this.queryNavigationInfo()?.navigationId
            });
          },
          rightButtonFunc: () => {
            // ...
          }
        });
      }
      .width('100%')
      .height('100%')
      .position({
        x: '50%',
        y: '50%'
      })
      .markAnchor({
        x: '50%',
        y: '50%'
      });
    }
  }
  ```
2. Define the ExitPayLifecycle class to implement the IHMLifecycle API. Add the @HMLifecycle annotation to the ExitPayLifecycle class, set the lifecycleName to ExitPayLifecycle, and override the onBackPressed callback function in the class. When a user performs the return operation, the callback function is triggered, and the defined PayCancel dialog box pops up.
  ```
  @HMLifecycle({ lifecycleName: 'ExitPayLifecycle' })
  export class ExitPayLifecycle implements IHMLifecycle {
    public model: ObservedModel = new ObservedModel();
  
    onBackPressed(): boolean {
      HMRouterMgr.to('PayCancel')
        .withParam(this.model.pageUrl)
        .pushAsync();
      return true;
    }
  }
  ```
3. To bind the defined lifecycle to the payment page, you only need to pass in ExitPayLifecycle to the lifecycle parameter of the @HMRouter.
  ```
  @HMRouter({
    pageUrl: 'PayDialogContent',
    dialog: true,
    lifecycle: 'ExitPayDialog',
    interceptors: ['LoginCheckInterceptor']
  })
  @Component
  export struct PayDialogContent {
    // ...
  }
  ```

The figure below shows the effect.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c9/v3/26GVdWTdR-WqCaqit3xH8Q/en-us_image_0000002795564606.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130732Z&HW-CC-Expire=31536000000&HW-CC-Sign=A1ADCE10EEDE66CB590D1B8B35AFD0B791AAD638F8500B95BE744166662D981C)

#### Returning Twice to Exit the Application

In this scenario, when a user performs the return operation for the first time, a toast "Return again to exit the app" is displayed. When performs the return operation for the second time, the user exits the application successfully. The procedure is as follows:

1. Define a lifecycle class ExitAppLifecycle to implement the IHMLifecycle API.
2. Use the @HMLifecycle annotation to pass ExitAppLifecycle to the lifecycleName parameter.
3. Rewrite the onBackPressed() method (for reference only) to determine the duration between the last return operation and the current one. Then perform the return operation based on the following logic:
  1. If the duration between two return operations is greater than the configured value (1000 ms in this example), a dialog box is displayed and true is returned, indicating the default return logic is not executed.
  2. If the duration between two return operations is less than the configured value (1000 ms in this example), false is returned, indicating that the default return logic is executed and the user can exit the application.
    ```
    @HMLifecycle({ lifecycleName: 'ExitAppLifecycle' })
    export class ExitAppLifecycle implements IHMLifecycle {
      private lastTime: number = 0;
    
      onBackPressed(ctx: HMLifecycleContext): boolean {
        let time = new Date().getTime();
        if (time - this.lastTime > 1000) {
          this.lastTime = time;
          ctx.uiContext.getPromptAction().showToast({
            message: 'Go back and exit the application again',
            duration: 1000
          });
          return true;
        } else {
          return false;
        }
      }
    }
    ```
4. Associate the defined lifecycle class with the page. You only need to set lifecycle to the name of the lifecycle to be associated in the @HMRouter annotation.

The figure below shows the effect.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ab/v3/f11vu5_9Q5Sknrao1ShrPw/en-us_image_0000002824004647.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130732Z&HW-CC-Expire=31536000000&HW-CC-Sign=B3D093D118A634D0CA433C127F77985B9DBFCA7420E213FFC8B8DCC85721C488)

#### Transition Animation

#### Global Custom Transition Animation

- Define the global page transition effect. You only need to create an IHMAnimator.Effect instance and configure the direction, opacity, and scale parameters based on service requirements.
  ```
  const globalPageTransitionEffect: IHMAnimator.Effect = new IHMAnimator.Effect({
    direction: IHMAnimator.Direction.BOTTOM_TO_TOP,
    opacity: { opacity: 0.5 },
    scale: { x: 0.5, y: 0.2 }
  });
  ```
  After the definition is complete, import the instance to the **dialogAnimator** parameter of the **HMNavigation** component.
  ```
  HMNavigation({
    navigationId: 'mainNavigationId', homePageUrl: 'HomeContent', options: {
      dialogAnimator: globalPageTransitionEffect,
    }
  });
  ```
- Define the global dialog transition effect. Similarly, create an IHMAnimator.Effect instance based on service requirements. The sample code is as follows:
  ```
  const globalPageTransitionEffect: IHMAnimator.Effect = new IHMAnimator.Effect({
    direction: IHMAnimator.Direction.BOTTOM_TO_TOP,
    opacity: { opacity: 0.5 },
    scale: { x: 0.5, y: 0.2 }
  });
  ```
  Import the created instance as a parameter to **dialogAnimator**.
  ```
  HMNavigation({
    navigationId: 'mainNavigationId', homePageUrl: 'HomeContent', options: {
      dialogAnimator: globalPageTransitionEffect,
    }
  });
  ```

#### Setting Custom Transition for Specific Pages

You can customize the animation class and implement the **effect()** method in the **IHMAnimator** API. This method will pass the effect objects **enterHandle** and **exitHandle** as parameters. You can use the **start** or **finish** methods of the parameter objects to set the start and end states of the corresponding effect. The following common attributes are available as well:

- curve: Sets the animation speed curve. The value can be passed through the Curve enum. The default value is Curve.EaseInOut.
- duration: duration of the animation, in milliseconds.

The following sample code indicates that the entrance animation moves from bottom to the top of the screen at a linear speed for 400 ms and the exit animation moves from top to the bottom of the screen at a linear speed for 400 ms.

```
@HMAnimator({ animatorName: 'CustomAnimator' })
export class CustomAnimator implements IHMAnimator {
  effect(enterHandle: HMAnimatorHandle, exitHandle: HMAnimatorHandle): void {
    // to animator
    enterHandle.start((modifier: AttributeUpdater<NavDestinationAttribute>) => {
      modifier.attribute?.translate({ y: ANIMATOR_TRANSLATE_Y_START })
        .scale({ x: ANIMATOR_SCALE_X })
        .opacity(ANIMATOR_OPACITY_START);
    }).finish((modifier: AttributeUpdater<NavDestinationAttribute>) => {
      modifier.attribute?.translate({ y: ANIMATOR_TRANSLATE_Y_END })
        .scale({ x: 1 })
        .opacity(ANIMATOR_OPACITY_END);
    });
    enterHandle.duration = ANIMATOR_DURATION;
    enterHandle.curve = Curve.Linear;

    // cut animator
    exitHandle.start((modifier: AttributeUpdater<NavDestinationAttribute>) => {
      modifier.attribute?.translate({ y: ANIMATOR_TRANSLATE_Y_END })
        .scale({ x: 1 })
        .opacity(ANIMATOR_OPACITY_END);
    }).finish((modifier: AttributeUpdater<NavDestinationAttribute>) => {
      modifier.attribute?.translate({ y: ANIMATOR_TRANSLATE_Y_START })
        .scale({ x: ANIMATOR_SCALE_X })
        .opacity(ANIMATOR_OPACITY_START);
    });
    exitHandle.duration = ANIMATOR_DURATION;
    enterHandle.curve = Curve.Linear;
  }
}
```

After the custom animation is defined, the instance can be passed as the **animator** parameter of the new chainable page navigation API.

```
HMRouterMgr.to('ProductContent')
  .withAnimator(new CustomAnimator())
  .pushAsync();
```

The figure below shows the effect.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b4/v3/8r5L-o03S5K8N_ESO3Ea7g/en-us_image_0000002823964667.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130732Z&HW-CC-Expire=31536000000&HW-CC-Sign=B6E73634BBEBDE9428D9C9B70BF310BBF65FB9FCE590FC9EA4A4283B6AFE2A08)

#### Displaying Different Transition Animations in Different Situations

The same page may have different transition effects in different situations. Take the comment page transition in the video playback page as an example.

- When a short video is played in landscape mode, the comment page is displayed from right to left, and the video is moved to the left side and zoomed out.
- When a short video is played in portrait mode, the comment page is displayed from bottom to the top, and the video is moved to the top.

Assumed that the comment component is enabled. The entrance and exit animation of comment page is defined as follows when video playback page is in portrait mode:

```
@HMAnimator({ animatorName: 'myAnimator1' })
export class MyAnimator1 implements IHMAnimator {
  effect(enterHandle: HMAnimatorHandle, exitHandle: HMAnimatorHandle): void {
    enterHandle.start((modifier: AttributeUpdater<NavDestinationAttribute>) => {
      modifier.attribute?.translate({ y: ANIMATOR_TRANSLATE_START });
    }).finish((modifier: AttributeUpdater<NavDestinationAttribute>) => {
      modifier.attribute?.translate({ y: ANIMATOR_TRANSLATE_END });
    });

    exitHandle.start((modifier: AttributeUpdater<NavDestinationAttribute>) => {
      modifier.attribute?.translate({ y: ANIMATOR_TRANSLATE_END });
    }).finish((modifier: AttributeUpdater<NavDestinationAttribute>) => {
      modifier.attribute?.translate({ y: ANIMATOR_TRANSLATE_START });
    });
  }
}
```

The entrance and exit animation of comment page is defined as follows when video playback page is in landscape mode:

```
@HMAnimator({ animatorName: 'myAnimator2' })
export class MyAnimator2 implements IHMAnimator {
  effect(enterHandle: HMAnimatorHandle, exitHandle: HMAnimatorHandle): void {
    enterHandle.start((modifier: AttributeUpdater<NavDestinationAttribute>) => {
      modifier.attribute?.translate({ x: ANIMATOR_TRANSLATE_START, y: ANIMATOR_TRANSLATE_END });
    }).finish((modifier: AttributeUpdater<NavDestinationAttribute>) => {
      modifier.attribute?.translate({ x: 0 });
    });
    enterHandle.duration = ANIMATOR_DURATION;

    exitHandle.start((modifier: AttributeUpdater<NavDestinationAttribute>) => {
      modifier.attribute?.translate({ x: ANIMATOR_TRANSLATE_END });
    }).finish((modifier: AttributeUpdater<NavDestinationAttribute>) => {
      modifier.attribute?.translate({ x: ANIMATOR_TRANSLATE_START });
    });
    exitHandle.duration = ANIMATOR_DURATION;
  }
}
```

Finally, set animation effect based on the situation. For example, different **animator** values are used during page redirection based on whether the video is played in landscape mode.

```
@Component
export struct CommentInput {
  // ...

  build() {
    Row() {
      Image($r('app.media.icon_comments'))
        .width(IMAGE_WIDTH_AND_HEIGHT)
        .height(IMAGE_WIDTH_AND_HEIGHT)
        .margin({ right: IMAGE_MARGIN_RIGHT })
        .onClick(() => {
          if (this.isLandscape) {
            HMRouterMgr.to('liveComments')
              .withNavigation(this.queryNavigationInfo()?.navigationId)
              .withParam({commentRenderNode: ''})
              .withAnimator(new MyAnimator2())
              .onResult((paramInfo: PopInfo)=>{
                this.videoWidth = VIDEO_WIDTH_FULL;
              })
              .pushAsync();
            this.videoWidth = VIDEO_WIDTH_HALF;
          } else {
            HMRouterMgr.to('liveComments')
              .withNavigation(this.queryNavigationInfo()?.navigationId)
              .withParam({commentRenderNode: ''})
              .withAnimator(new MyAnimator1())
              .onResult((paramInfo: PopInfo)=>{
                this.videoHeight = VIDEO_HEIGHT_FULL;
              })
              .pushAsync();
            this.videoHeight = VIDEO_HEIGHT_MINI;
          }
        });
    };
  }
}
```

The figure below shows the effect.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/0e/v3/gZG_t2lASWGew3N7CKhw_Q/en-us_image_0000002795564612.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130732Z&HW-CC-Expire=31536000000&HW-CC-Sign=13FE9088CC36277EBA0B596D7C58F7AB5D841B3A112F6FDF79B80FEF0B589988)

#### Interactive Transition

When an application has a requirement for synchronizing an entrance/exit effect of a page with a gesture operation of a user, that is, when a finger of the user moves on the screen, the page moves with the gesture of the user. In the following sample code, you can control the animation playback progress by calling **interactive()** of the **IHMAnimator**; determine whether to move rightward to perform the page return operation using **actionStart**; update the animation progress using **updateProgress**; obtain the final state of the animation using **actionEnd** to determine whether to continue the animation and return to the previous page.

```
@HMAnimator({ animatorName: 'liveInteractiveAnimator' })
export class LiveInteractiveAnimator implements IHMAnimator {
  effect(enterHandle: HMAnimatorHandle, exitHandle: HMAnimatorHandle): void {
    // ...
  }

  interactive(handle: HMAnimatorHandle): void {
    handle.actionStart((event: GestureEvent) => {
      if (event.offsetX > 0) {
        HMRouterMgr.popAsync();
      }
      handle.startOffset = event.fingerList[0].localX;
    });
    handle.updateProgress((event, proxy, operation, startOffset) => {
      if (!proxy?.updateTransition || !startOffset) {
        return;
      }
      let offset = 0;
      if (event.fingerList[0]) {
        offset = Math.abs(event.fingerList[0].localX - startOffset);
      }
      if (offset < 0) {
        proxy?.updateTransition(0);
        return;
      }
      let rectWidth = event.target.area.width as number;
      let rate = offset / rectWidth;
      proxy?.updateTransition(rate);
    });
    handle.actionEnd((event, proxy, operation, startOffset) => {
      if (!startOffset) {
        return;
      }
      let rectWidth = event.target.area.width as number;
      let rate = 0;
      if (event.fingerList[0]) {
        rate = Math.abs(event.fingerList[0].localX - startOffset) / rectWidth;
      }
      if (rate > 0.4) {
        proxy?.finishTransition();
      } else {
        proxy?.cancelTransition?.();
      }
    });
  }
}
```

The figure below shows the effect.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4d/v3/zogPJdvnTGKJUW6zS7MEhQ/en-us_image_0000002795564616.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130732Z&HW-CC-Expire=31536000000&HW-CC-Sign=DAFA9609CF5283E7106A4750C4ACC055DD6DF0563D1EE6C7EF9863E4FE0007D9)

#### Data Loading

#### Data Request Preloading and Page Redirection in Parallel

In this scenario, you want to preload the network request and execute the network request in other threads without blocking the main thread. The code implementation is as follows:

1. Define the networkRequest function. You can use TaskPool to execute network requests in other threads and return request results.
  ```
  @Concurrent
  async function networkRequest(lifecycle: string): Promise<string> {
    // ...
  }
  ```
2. Define the lifecycle. In the onPrepare callback function, execute the corresponding network request function. The callback is triggered after the interceptor is executed and before the route stack is pushed.
  ```
  @HMLifecycle({ lifecycleName: 'requestLifecycle' })
  export class ExampleLifecycle implements IHMLifecycle {
    private requestModel: RequestModel = new RequestModel();
  
    onPrepare(): void {
      let task: taskpool.Task = new taskpool.Task(networkRequest, 'onPrepare');
      taskpool.execute(task).then((res: object) => {
      });
    }
  
    // ...
  }
  ```
3. Associate the lifecycle with the corresponding component. The lifecycleName is passed as the lifecycle parameter of the @HMRouter annotation to complete the association.

**Figure 2**Preloading process of data request 
![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9b/v3/KICEzCUDTWiQ87OF7jmKfw/en-us_image_0000002824004649.png?HW-CC-KV=V1&HW-CC-Date=20261205T130732Z&HW-CC-Expire=31536000000&HW-CC-Sign=1468C7CC7A277E041884F919784F53B9D01916AEB25732653CDE56C276A6629C)

#### Restoring Data After Page Re-opening

In this scenario, the browsing history (such as the scroll position) persists even after the page is closed. A typical case is the comments section of a short video: when a user opens it, scrolls to a point, and then closes it, the comments will remain at that same scroll position upon reopening. The code implementation is as follows:

1. Use BuilderNode to construct the comment component. In the makeNode function, if the comment component does not exist, create one; if it exists, return the component.
  ```
  @Builder
  function buildComment(liveComments: LiveCommentsProduct[]) {
    // ...
  }
  
  export class CommentNodeController extends NodeController {
    public commentList: BuilderNode<[LiveCommentsProduct[]]> | null = null;
    public commentListData: LiveCommentsProduct[] = new LiveCommentsModel().getLiveCommentsList();
  
    constructor() {
      super();
    }
  
    makeNode(context: UIContext): FrameNode | null {
      if (this.commentList === null) {
        this.nodeBuild(context);
      }
      return this.commentList!.getFrameNode();
    }
  
    nodeBuild(context: UIContext): void {
      this.commentList = new BuilderNode(context);
      if (this.commentList !== null) {
        this.commentList.build(wrapBuilder<[LiveCommentsProduct[]]>(buildComment), this.commentListData);
      }
    }
  
    dispose(): void {
      if (this.commentList !== null) {
        this.commentList.dispose();
      }
    }
  }
  ```
2. In the @HMLifecycle lifecycle, the instance of the CommentNodeController class is created and released along with the lifecycle of the video playback page, instead of the lifecycle of the comment page component. In this way, when a user is on the video playback page, the BuilderNode of the comment page component is stored in the memory. Therefore, when the user closes the comment page and reopens it, the browsing progress remains.
  ```
  @HMLifecycle({ lifecycleName: 'liveHomeLifecycle' })
  export class LiveHomeLifecycle implements IHMLifecycle {
    public commentRenderNode: CommentNodeController = new CommentNodeController();
    // ...
    onAppear(ctx: HMLifecycleContext): void {
      this.commentRenderNode.makeNode(ctx.uiContext);
    }
  
    onDisAppear(ctx: HMLifecycleContext): void {
      this.commentRenderNode.dispose();
    }
  }
  ```
3. Obtain the commentRenderNode within the lifecycle from the corresponding UI component and use NodeContainer to mount the commentRenderNode in the subsequent service logic.
  ```
  @Component
  export struct CommentInput {
    @StorageLink('changeVideoHeight') videoHeight: string | number = CommonConstants.FULL_PERCENT;
    commentRenderNode: CommentNodeController = new CommentNodeController();
  
    // ...
    }
  ```

**Figure 3**Data restoration process after page re-opening 
![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/86/v3/18y39COiTeyAMzC2TMnGMg/en-us_image_0000002824004645.png?HW-CC-KV=V1&HW-CC-Date=20261205T130732Z&HW-CC-Expire=31536000000&HW-CC-Sign=280A964E0E6AB104702C8F455CA1F09D5C1CEA89F40BDE7F23000320F705EEE3)

#### Maintenance and Debugging

#### Page Tracking Development

If you need to collect statistics on the page loading duration or other custom dotting data, you can use the lifecycle callbacks to perform dotting at the corresponding position. The following example shows how to collect statistics on the page stay duration. The implementation is as follows:

1. Define the PageDurationLifecycle class to implement the IHMLifecycle API.
2. Add the @HMLifecycle annotation to this class and set global to true to configure the lifecycle globally so that all pages will execute the same lifecycle.
3. Call onShown() to record the current timestamp. Call onHidden() to calculate the page stay duration.
  ```
  @HMLifecycle({ lifecycleName: 'PageDurationLifecycle', global: true })
  export class PageDurationLifecycle implements IHMLifecycle {
    private time: number = 0;
  
    onShown(): void {
      this.time = new Date().getTime();
    }
  
    onHidden(ctx: HMLifecycleContext): void {
      const duration = new Date().getTime() - this.time;
    }
  }
  ```

**Figure 4**Page tracking log

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/db/v3/i-tcLwt0TRS0Uy4TKUO-GA/en-us_image_0000002795564614.png?HW-CC-KV=V1&HW-CC-Date=20261205T130732Z&HW-CC-Expire=31536000000&HW-CC-Sign=2675B87B44A8C3666AE5C7AFA0B9BCD92E5B133B49B6EB455A081B98085F696C)

#### Sample Code

- HMRouter
