---
title: "FAQs About Imperative Nodes"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-arkui-framenode-faq
fileName: arkts-arkui-framenode-faq
lang: en
section: "Guides and API references > Guides > Application Framework > ArkUI > UI Debugging and Optimization > UI Development FAQs"
updated: "2026-12-02 11:51:14"
---
# FAQs About Imperative Nodes

This topic addresses common issues related to imperative nodes.

#### JS Crash Occurs When FrameNode Is Running

**Problem**

A [JS crash](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/jscrash-guidelines) occurs after [FrameNode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-arkui-framenode) is used in an improper way.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f2/v3/iaIwyF4jQw-TUBesX0IBAQ/en-us_image_0000002828669369.png?HW-CC-KV=V1&HW-CC-Date=20261205T130424Z&HW-CC-Expire=31536000000&HW-CC-Sign=944D3FFF07C08CB3585F51498529C7F668A09B53B25C669A7B6BC813594003C8)

**Solution**

Go to the error log as prompted, view the error cause, and rectify the fault. For details, see the code example below.

**Sample Code**

This example demonstrates a scenario where FrameNode throws a [dispose](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-arkui-framenode#dispose12) exception. After the sample code is executed, a JS crash error is reported. Refer to the animation below to jump to the specific error scenario. The error cause is that [getMeasuredSize](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-arkui-framenode#getmeasuredsize12) cannot be called after **dispose** is called. In this example, deleting the code related to **dispose** will allow the application to run normally.

```
import { NodeController, FrameNode } from '@kit.ArkUI';

// Implement a custom UI controller by extending NodeController.
class MyNodeController extends NodeController {
  makeNode(uiContext: UIContext): FrameNode | null {
    let node = new FrameNode(uiContext);
    node.dispose(); // Deleting this line will allow the application to run normally.
    node.getMeasuredSize();
    return node;
  }
}

@Entry
@Component
struct FrameNodeTypeTest {
  private myNodeController: MyNodeController = new MyNodeController();

  build() {
    Row() {
      Text('Hello')
      NodeContainer(this.myNodeController);
    }
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/0/v3/ztcW4AlKSfuzLmNgrATQyA/en-us_image_0000002800109552.png?HW-CC-KV=V1&HW-CC-Date=20261205T130424Z&HW-CC-Expire=31536000000&HW-CC-Sign=90E4B85FA34538BE0A49623EF3DC59861E2556F18B10ACB6162D85F463F958DE)

#### cppcrash Occurs After Calling disposeNode on ArkUI_NodeHandle Created on the Native Side

**Problem**

Before calling [disposeNode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-nativenodeapi-1#disposenode) on [ArkUI_NodeHandle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-node8h), the node-related resource objects (such as callbacks and captured references) are not cleared. As a result, there is a high probability that the program crashes after the node is detached from the tree. The crash cause is Use After Free.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f6/v3/7GtO_sxaRpWeg1H2g97VTQ/en-us_image_0000002828549445.png?HW-CC-KV=V1&HW-CC-Date=20261205T130424Z&HW-CC-Expire=31536000000&HW-CC-Sign=28E2E4A5C2C18DBA37094BC4046EEE870A6FBACDC870EEB2E3313022CC1E3A1B)

The following figure shows the typical fault log of this type of problem. The **Reason:Signal** field in the log is **SIGSEGV(SEGV_MAPERR)**, indicating that the crash address is not fixed and a wild pointer or null pointer dereference may occur. In this case, each stack frame in the crash stack is basically a system stack, such as the system functions **DetachFromMainTree** and **~FrameNode**. These system functions are mostly related to the **disposeNode** API and node destruction when the node is detached from the tree.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6/v3/zvpn3Fp6S12EZLgXEZ3CWQ/en-us_image_0000002828669371.png?HW-CC-KV=V1&HW-CC-Date=20261205T130424Z&HW-CC-Expire=31536000000&HW-CC-Sign=126B82C84003DDA9C9591F4651089126EB4BD65B598AC02B0554E33E67C75CE4)

**Solution**

Adjust the resource release sequence. Release the derived resources (objects created based on the node, callbacks, and captured references) of the node first, and then release the node.

The following is a cppcrash example. In the specific implementation, **BindNode** is called when creating an [XComponent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-xcomponent), passing the TS-side **XComponent** to the native side and creating an [OH_ArkUI_SurfaceCallback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-nativexcomponent-native-xcomponent-oh-arkui-surfacecallback). When the **XComponent** is detached from the tree, **UnbindNode** is called to reclaim related resources. **BindNode** creates an [OH_ArkUI_SurfaceHolder](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-nativexcomponent-native-xcomponent-oh-arkui-surfaceholder) object through the **XComponent** node and registers the [OH_ArkUI_SurfaceCallback_SetSurfaceDestroyedEvent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-interface-xcomponent-h#oh_arkui_surfacecallback_setsurfacedestroyedevent) event. In **UnbindNode**, because **dispose** of **XComponent** is executed before **dispose** of **OH_ArkUI_SurfaceHolder**, the already disposed **XComponent** node is used when the latter is released, thus triggering the cppcrash.

For the preceding example, in the **UnbindNode** function, move **disposeNode** to be executed before the end of the function to fix this issue.

```
void OnSurfaceDestroyedNative(OH_ArkUI_SurfaceHolder *holder)
{
    std::string *helloWorld = reinterpret_cast<std::string *>(OH_ArkUI_SurfaceHolder_GetUserData(holder));
    OH_LOG_Print(LOG_APP, LOG_INFO, 0xff00, "TestTag", "OnSurfaceDestroyed triggered, registered string is %{public}s",
                 helloWorld->c_str());
    delete helloWorld;
}

napi_value UnbindNode(napi_env env, napi_callback_info info)
{
    OH_LOG_Print(LOG_APP, LOG_INFO, 0xff00, "TestTag", "Remove XComponent and derived resources");
    size_t argc = 1;
    napi_value args[1] = {nullptr};
    napi_get_cb_info(env, info, &argc, args, nullptr, nullptr);
    if (!g_node1) {
        OH_LOG_Print(LOG_APP, LOG_ERROR, 0xff00, "TestTag", "NodeId does not exist error");
        return nullptr;
    }
    nodeAPI->disposeNode(g_node1); // Destroy the node before destroying SurfaceCallback and SurfaceHolder, which will cause a crash.
    g_node1 = nullptr;
    if (g_holder) {
        OH_LOG_Print(LOG_APP, LOG_INFO, 0xff00, "TestTag", "Start Dispose SurfaceCallback");
        OH_ArkUI_SurfaceHolder_RemoveSurfaceCallback(g_holder, g_callback); // Remove SurfaceCallback.
        OH_ArkUI_SurfaceCallback_Dispose(g_callback);                       // Destroy SurfaceCallback.
        g_callback = nullptr;
    }
    OH_ArkUI_SurfaceHolder_Dispose(g_holder); // Destroy SurfaceHolder.
    g_holder = nullptr;
    // Move nodeAPI->disposeNode(g_node1); to this position to fix the crash.
    
    return nullptr;
}

napi_value BindNode(napi_env env, napi_callback_info info)
{
    size_t argc = 2;
    napi_value args[2] = {nullptr};
    napi_get_cb_info(env, info, &argc, args, nullptr, nullptr);
    OH_ArkUI_GetNodeHandleFromNapiValue(env, args[1], &g_node1); // Obtain nodeHandle.
    g_holder = OH_ArkUI_SurfaceHolder_Create(g_node1);           // Obtain SurfaceHolder.
    g_callback = OH_ArkUI_SurfaceCallback_Create();              // Create SurfaceCallback.
    auto hello = new std::string("helloWorld");
    OH_ArkUI_SurfaceHolder_SetUserData(g_holder, hello); // Set std::string to SurfaceHolder.
    OH_ArkUI_SurfaceCallback_SetSurfaceDestroyedEvent(g_callback,
                                                      OnSurfaceDestroyedNative); // Register the OnSurfaceDestroyed callback.
    OH_ArkUI_SurfaceHolder_AddSurfaceCallback(g_holder, g_callback);             // Register SurfaceCallback.
    return nullptr;
}
```
