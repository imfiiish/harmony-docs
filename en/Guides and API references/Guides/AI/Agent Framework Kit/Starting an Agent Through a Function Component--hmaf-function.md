---
title: "Starting an Agent Through a Function Component"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/hmaf-function
fileName: hmaf-function
lang: en
section: "Guides and API references > Guides > AI > Agent Framework Kit"
updated: "2026-12-02 11:46:37"
---
# Starting an Agent Through a Function Component

#### Use Cases

- Function components include the icon component and button component. When no title is set, the icon component is displayed by default. When a title is set, the button component is displayed by default.
- Icon component: functions as a comprehensive entry. It contains no user intent and can serve as the main entry point for the in-app agent.
- Button component: allows the app to define a custom function description.

#### Preparations

- Develop an agent.
- Associate the agent with an app.
- Ensure that a HUAWEI ID is signed in on the device and that the device is connected to the Internet.

#### Development Procedure

1. In the **/src/main/ets/pages/Index.ets** file of the project root directory, import **FunctionComponent** and related classes.
  ```
  import { FunctionComponent, FunctionController } from '@kit.AgentFrameworkKit';
  import { BusinessError } from '@kit.BasicServicesKit';
  import { hilog } from '@kit.PerformanceAnalysisKit';
  import { common } from '@kit.AbilityKit';
  ```
2. (Optional) Call [isAgentSupport](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/hmaf-function-component#isagentsupport) to check whether the current agent ID is available before component loading. Load the component only when the agent ID is available and the agent function is supported.
  ```
    @State isAgentSupport: boolean = false;
    
    aboutToAppear() {
       this.checkAgentSupport()
    }
    async checkAgentSupport() {
      try {
        let context = this.getUIContext()?.getHostContext() as common.UIAbilityContext;
        this.isAgentSupport = await this.controller.isAgentSupport(context, this.agentId)
      } catch (err) {
        hilog.error(0x0001, 'AgentExample', `err code: ${err.code}, message: ${err.message}`)
      }
    }
  
    build() {
      Column() {
        if (this.isAgentSupport) {
          FunctionComponent({
            agentId: this.agentId,
            onError: (err: BusinessError) => {
              hilog.error(0x0001, 'AgentExample', `err: ${JSON.stringify(err)}, message: ${err.message}`);
            },
            options: {
                title: 'Intelligent creation',
                queryText: 'Create a pattern'
            }
          })
        }
      }
    }
  ```
3. Build a simple configuration page, import **FunctionComponent** to the page, and pass the required parameters. The **agentId** and **onError** parameters are mandatory. For details about other optional parameters, please refer to [FunctionComponent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/hmaf-function-component). For details about the Function component layout, please refer to [Component Layouts](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-layout-development).
  ```
  @Entry
  @Component
  export struct AgentExample {
    private controller: FunctionController = new FunctionController();
    private agentId: string = 'agentproxy65481da1fa2293a8482d45'; // Agent ID, which is specified by the Celia agent platform when the agent is created.
    build() {
      Column() {
        FunctionComponent({
          agentId: this.agentId,
          onError: (err: BusinessError) => {
            hilog.error(0x0001, 'AgentExample', `err: ${JSON.stringify(err)}, message: ${err.message}`);
          },
          options: {
            title: '',
            queryText: ''
          },
          controller: this.controller
        })
      }
    }
  }
  ```
4. Add a subscription event.
  ```
    aboutToAppear() {
       this.initListeners();
    }
    initListeners() {
      this.controller?.on('agentDialogOpened', this.onAgentOpenedCallback);
      this.controller?.on('agentDialogClosed', this.onAgentClosedCallback);
    }
    onAgentOpenedCallback = () => {
      hilog.info(0x0001, 'AgentExample', 'agent dialog opened callback');
    };
    onAgentClosedCallback = () => {
      hilog.info(0x0001, 'AgentExample', 'agent dialog closed callback');
    };
    aboutToDisappear() {
      this.controller?.off('agentDialogOpened');
      this.controller?.off('agentDialogClosed');
    }
    
    build() {
      Column() {
        FunctionComponent({
          agentId: this.agentId,
          onError: (err: BusinessError) => {
            hilog.error(0x0001, 'AgentExample', `err: ${JSON.stringify(err)}, message: ${err.message}`);
          },
          controller: this.controller
        })
      }
    }
  ```

#### Development Example

Tap the button to open the agent pop-up.

```
import { BusinessError } from '@kit.BasicServicesKit';
import { hilog } from '@kit.PerformanceAnalysisKit';

import {
  FunctionComponent,
  FunctionController
} from '@kit.AgentFrameworkKit';

@Entry
@Component
export struct AgentExample {
  private controller: FunctionController = new FunctionController();
  private agentId: string = 'agentproxy65481da1fa2293a8482d45';

  aboutToAppear() {
    this.initListeners();
  }
  initListeners() {
    this.controller?.on('agentDialogOpened', this.onAgentOpenedCallback);
    this.controller?.on('agentDialogClosed', this.onAgentClosedCallback);
  }
  onAgentOpenedCallback = () => {
    hilog.info(0x0001, 'AgentExample', 'agent dialog opened callback');
  };
  onAgentClosedCallback = () => {
    hilog.info(0x0001, 'AgentExample', 'agent dialog closed callback');
  };
  aboutToDisappear() {
    this.controller?.off('agentDialogOpened');
    this.controller?.off('agentDialogClosed');
  }
  
  build() {
    Column() {
      FunctionComponent({
        agentId: this.agentId,
        onError: (err: BusinessError) => {
          hilog.error(0x0001, 'AgentExample', `err: ${JSON.stringify(err)}, message: ${err.message}`);
        },
        options: {
          title: 'Intelligent creation',
          queryText: 'Create a scenario',
          isShowShadow: true
        },
        controller: this.controller
      })
    }
  }
}
```
