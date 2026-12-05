---
title: "Visual and Voice Access Solution"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/intents-voice-control-guide
fileName: intents-voice-control-guide
lang: en
section: "Guides and API references > Guides > AI > Intents Kit"
updated: "2026-12-02 11:46:39"
---
# Visual and Voice Access Solution

#### Overview

Starting from API version 26.0.1, HarmonyOS provides the visual and voice access capability. Visual and voice access is a voice interaction capability provided by HarmonyOS AI Voice. Users can directly control visible UI elements on the application UI by using voice commands. Visual and voice access requires that the application proactively register hot words and process execution callbacks, providing more accurate voice control experience.

The visual and voice access capability of HarmonyOS is classified into two solutions: system-level and access-based. You can select a proper solution based on the scenario.

| Solution | Implementation Method | Application scenario | Restrictions: |
| --- | --- | --- | --- |
| System-level visual and voice access | UI elements are automatically obtained based on ArkUI, and the hot word obtaining capability of Accessibility Kit is integrated. Therefore, no adaptation is required for the application. | Simple voice control of UI elements, such as general page navigation and basic control clicking | Accessibility Kit is mainly used to broadcast the UI content. It cannot meet the requirements of scenarios with service attributes and badge interaction, and does not support capabilities such as name aliases and custom broadcast phrases. |
| Visual and voice access (access-based) | The application proactively registers hot words and processes execution callbacks through Intents Kit. | Complex scenarios with service attributes, such as video/audio playback control, badge number selection, progress bar adjustment, and selector switching | The application needs to be accessed and adapted by itself. |

Compared with the system-level visual and voice access, the access-based visual and voice access has the following advantages:

- Badge interaction: The voice assistant displays a number on the UI. Users can select the corresponding element by saying the number, making the interaction more concise.
- Service attribute hot words: The application can customize the name and alias of a hot word, and supports fuzzy match, making voice recognition more accurate.
- Custom broadcast phrases: The application can return custom broadcast phrases based on the service logic, providing more user-friendly voice feedback.
- Scenario-based execution: Multiple service scenarios, such as video, audio, switch, progress bar, and selector, are supported, covering complex interaction requirements that cannot be met by the system-level visual and voice access.
- Real-time awareness: In conjunction with the full-duplex voice interaction, the application proactively notifies the voice assistant to update information when the UI changes, ensuring that the voice control is synchronized with the UI status.

#### Introduction

- Badge: A number displayed by the voice assistant on the UI. Users can select the corresponding element by saying the number.
- Hotword: UI element text that can be controlled by voice on the application UI, including name hotwords and badge index hotwords.
- Scene: service scene type to which a hotword belongs, such as video, audio, page, and switch. It is used to assist voice recognition and execution.
- Action: operation type performed on a hotword, such as open, close, run, delete, add, set, increase, and decrease.
- Control intent (SupportIntent): UI control instructions for scenes and actions, such as page turning, remote control direction, and sliding.

#### How to Develop

1. Initialization: After the user wakes up the voice assistant, the voice assistant establishes a connection with the application through Intents Kit.
2. Querying the support status: The voice assistant queries the application through Intents Kit whether the current page supports visual and voice control.
3. Badge allocation: The voice assistant requests the number of badges from the application through Intents Kit. After the application returns the number of controls to be displayed, the voice assistant allocates the badges and then instructs the application to display the badges through Intents Kit. The application returns the display result.
4. Obtaining hotword information: Intents Kit obtains hotword information from the application, and the application returns the hotword list and control intent.
5. Voice recognition and execution: After the user delivers a voice command, the voice assistant performs voice recognition and matching, and instructs the application to perform the operation through Intents Kit. The application first displays the execution effect, then executes the service logic, and finally returns the execution result.
6. When the UI changes: When the UI changes, the application notifies Intents Kit of the change through notifyChange, and Intents Kit obtains the badge and hotword information again.
7. Exit and cleanup: After the user exits the voice assistant, Intents Kit instructs the application to hide the badges and disconnects the connection. The application then clears the status.

#### API Description

For details about the APIs, please refer to [API Reference](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/intents-visible-voice-control-arkts-api).

| API Name | Description |
| --- | --- |
| bindAICallerHelper(listener: VisibleVoiceControlListener): void | Binds the visual and voice control listener to HdsNavDestination. |
| onConnect(callback: VisibleVoiceControlCallback): void | Callback when the voice assistant is connected to an application |
| onDisconnect(): void | Callback when the voice assistant is disconnected |
| onGetSupportStatus(): SupportStatus | Checks whether the current page supports visual and voice interaction. |
| onAllocateCornerMark(context: VisibleVoiceControlContext): CornerMarkAllocationResult | Requests the number of badges to be allocated. |
| onShowCornerMark(context: VisibleVoiceControlContext, cornerMark: CornerMarkInfo): ResultCode | Instructs the application to display a badge. |
| onHideCornerMark(context: VisibleVoiceControlContext): ResultCode | Instructs the application to hide a badge. |
| onGetVisibleInfo(context: VisibleVoiceControlContext): VisibleInfoResult | Obtains the information about the visual and voice interaction hot words on the screen. |
| onExecuteName(context: VisibleVoiceControlContext, request: ExecuteNameRequest): ExecuteResponse | Executes a voice command by name. |
| onExecuteIndex(context: VisibleVoiceControlContext, request: ExecuteIndexRequest): ExecuteResponse | Executes a voice command by badge index. |
| onExecuteSelect(context: VisibleVoiceControlContext, request: ExecuteSelectRequest): ExecuteResponse | Executes a voice command by selected focus. |
| onExecuteControl(context: VisibleVoiceControlContext, request: ExecuteControlRequest): ExecuteResponse | Executes a voice command by control intent. |
| notifyChange(changeType: ChangeType): Promise<void> | Notifying the Voice Assistant that the UI information has changed |
| showExecuteUi(point: Point): Promise<void> | Displaying the execution effect at a specified position |

#### Precautions

- Use extends to inherit the VisibleVoiceControlListener abstract class and implement all abstract methods. Do not use implements to implement the methods. (The base class depends on the message distribution mechanism, and the inheritance is required for the methods to take effect.)
- The bindAICallerHelper method of HdsNavDestination must be called to bind a listener to each page that supports the visible and voice interaction. Otherwise, the page cannot be identified by the voice assistant. Multiple pages can be bound to the same listener class. During construction, the page ID is passed to distinguish the processing logic.
- After a page is destroyed, the listener reference must be correctly cleared to avoid memory leakage.

#### Development Procedure

1. Import the required modules.
  ```
  import * as visibleVoiceControl from '@hms.ai.visibleVoiceControl';
  ```
2. Call the bindAICallerHelper method of HdsNavDestination to bind a listener to the page, so that the voice assistant can identify the page and establish a callback channel for visible and voice interaction.
  ```
  @Entry
  @Component
  struct Index {
    pageInfos: NavPathStack = new NavPathStack();
  
    // Instantiate the visible and voice control listener.
    private listener: MyVisibleVoiceControlListener = new MyVisibleVoiceControlListener();
  
    build() {
      HdsNavigation(this.pageInfos) {
        HdsNavDestination() {
          Column() {
            Button('pushPath', { stateEffect: true, type: ButtonType.Capsule })
              .onClick(() => {
                this.pageInfos.pushPath({ name: 'pageOne' });
              })
          }
        }
        .titleBar({ content: { title: { mainTitle: 'NavIndex' } } })
        .bindAICallerHelper(this.listener) // Bind the visible and voice control listener to HdsNavDestination. The voice assistant identifies the page and establishes a callback channel through this binding. When the page is destroyed, the listener is automatically unbound.
      }
    }
  }
  ```
3. Create a listener class that inherits from VisibleVoiceControlListener, and save the VisibleVoiceControlCallback object in the onConnect callback. You can use this object to call notifyChange to update the notification screen information or call showExecuteUi to display the execution effect.
  ```
  // Establish a connection. The voice assistant uses the onConnect callback to pass VisibleVoiceControlCallback to the app.
  onConnect(callback: visibleVoiceControl.VisibleVoiceControlCallback): void {
    this.callback = callback;
    // You can initialize the visible and voice control information here, for example, preparing the visible and voice control information for the foreground screen in advance.
    console.info('VisibleVoiceControl connected');
  }
  ```
4. The app returns whether the current screen supports visible and voice control through the onGetSupportStatus callback. The voice assistant determines whether to initiate the subsequent process based on the returned result.
  ```
  // Determine whether the current screen supports visible and voice control.
  onGetSupportStatus(): visibleVoiceControl.SupportStatus {
    return visibleVoiceControl.SupportStatus.SUPPORTED;
  }
  ```
5. Manage corner marks. Corner mark management includes two modes: the voice assistant allocates corner marks, and the application manages corner marks. The application selects a mode based on the value of markCount returned by onAllocateCornerMark.
  - If the value of markCount is greater than 0, the voice assistant allocates the corner mark index range in a unified manner. This mode is applicable to the scenario where multiple applications display corner marks at the same time to avoid numbering conflicts. After allocating corner marks, the voice assistant instructs the application to display the corner marks through onShowCornerMark.
  - If the value of markCount is 0, the application manages the display of corner marks by itself, and the voice assistant does not allocate the index range. The application needs to refresh the corner marks when the UI changes. When the voice assistant exits, the application triggers the callback (onHideCornerMark) for hiding the corner marks.
  The execution of onAllocateCornerMark, onShowCornerMark and onGetVisibleInfo has latency requirements. Do not perform time-consuming operations in these methods.
  ```
  // Method 1: The voice assistant allocates corner marks.
  onAllocateCornerMark(context: visibleVoiceControl.VisibleVoiceControlContext):
    visibleVoiceControl.CornerMarkAllocationResult {
    // Return the number of controls that require the voice assistant to allocate corner marks. Set this parameter dynamically based on the number of elements that can be controlled by voice on the actual UI.
    return {
      code: visibleVoiceControl.ResultCode.SUCCESS,
      markCount: 5
    };
  }
  
  onShowCornerMark(context: visibleVoiceControl.VisibleVoiceControlContext,
    cornerMark: visibleVoiceControl.CornerMarkInfo): visibleVoiceControl.ResultCode {
    // Display a badge for a control in a specified range.
    // The same badge value for the same control does not need to be updated to avoid flickering.
    return visibleVoiceControl.ResultCode.SUCCESS;
  }
  ```
  ```
  // Method 2: The application manages the badge by itself.
  onAllocateCornerMark(context: visibleVoiceControl.VisibleVoiceControlContext):
    visibleVoiceControl.CornerMarkAllocationResult {
    // If markCount is 0, the application manages the badge display by itself.
    return {
      code: visibleVoiceControl.ResultCode.SUCCESS,
      markCount: 0
    };
  }
  // The application needs to refresh the badge when the UI changes, until onHideCornerMark is called.
  ```
6. The application returns the hot word list and control intent of the current UI to the voice assistant through onGetVisibleInfo. For details about the mapping between scenarios and actions, see Scenario and Action Mapping.
  ```
  // Return the hot words in the visible and operable area of the current screen. Only the actual text in the visible and operable area is returned.
  onGetVisibleInfo(context: visibleVoiceControl.VisibleVoiceControlContext):
    visibleVoiceControl.VisibleInfoResult {
    const name1: visibleVoiceControl.HotwordName = { label: 'high definition Cinema', aliases: ['Cinema']};
    const name2: visibleVoiceControl.HotwordName = { label: ' Popular movies and TV shows'};
    const names: visibleVoiceControl.HotwordName[] = [name1, name2];
    const index1: visibleVoiceControl.HotwordIndex = { startIndex: 1, endIndex: 2 };
    const indices: visibleVoiceControl.HotwordIndex[] = [index1];
    const hotword: visibleVoiceControl.Hotword = {
      scene: visibleVoiceControl.SceneType.VIDEO,
      names: names,
      indices: indices
    };
    const visibleData: visibleVoiceControl.VisibleData = {
      hotwords: [hotword],
      supportIntents: [visibleVoiceControl.SupportIntent.NEXT_PAGE]
    };
    const result: visibleVoiceControl.VisibleInfoResult = {
      code: visibleVoiceControl.ResultCode.SUCCESS,
      visibleData: visibleData
    };
    return result;
  }
  ```
  The application can provide hot word aliases in the aliases field of HotwordName, so that the voice assistant supports fuzzy match and improves the speech recognition accuracy.
  ```
  createHotword(): visibleVoiceControl.Hotword {
    return {
      scene: visibleVoiceControl.SceneType.VIDEO,
      names: [
        { label: 'high definition cinema', aliases: ['cinema', 'Cinema'] }
      ],
      indices: []
    };
  }
  ```
  The application can also use the supportIntents field to declare the control intents supported by the current page. Control intents should not be reported as hot words in the hotwords field.
  ```
  onGetVisibleInfo(context: visibleVoiceControl.VisibleVoiceControlContext):
    visibleVoiceControl.VisibleInfoResult {
    return {
      code: visibleVoiceControl.ResultCode.SUCCESS,
      visibleData: {
        hotwords: [],
        supportIntents: [
          visibleVoiceControl.SupportIntent.PREVIOUS_PAGE,
          visibleVoiceControl.SupportIntent.NEXT_PAGE,
          visibleVoiceControl.SupportIntent.SLIDE_UP,
          visibleVoiceControl.SupportIntent.SLIDE_DOWN
        ]
      }
    };
  }
  
  onExecuteControl(context: visibleVoiceControl.VisibleVoiceControlContext,
    request: visibleVoiceControl.ExecuteControlRequest): visibleVoiceControl.ExecuteResponse {
    switch (request.intent) {
      case visibleVoiceControl.SupportIntent.NEXT_PAGE:
        //Process the next page.
        break;
      case visibleVoiceControl.SupportIntent.PREVIOUS_PAGE:
        // Process the previous page.
        break;
      default:
        return { code: visibleVoiceControl.ResultCode.UNSUPPORTED };
    }
    return { code: visibleVoiceControl.ResultCode.SUCCESS };
  }
  ```
7. After the voice assistant completes recognition, the voice assistant instructs the app to perform operations based on the matching result. The app needs to implement the onExecuteName, onExecuteIndex, onExecuteSelect and onExecuteControl callback functions. Before execution, the app can call showExecuteUi to display the execution animation at the specified position, execute the service logic, and return the execution result.
  ```
  // Execute the voice command based on the hot word name. The app displays the execution animation and then executes the service logic.
  onExecuteName(context: visibleVoiceControl.VisibleVoiceControlContext,
    request: visibleVoiceControl.ExecuteNameRequest): visibleVoiceControl.ExecuteResponse {
    console.info(`Execute name: ${request.name}, scene: ${request.scene}, action: ${request.action}`);
    // Display the execution animation before execution.
    if (this.callback) {
      // Example coordinate value, in vp. The value needs to be calculated based on the UI element position during actual development.
      this.callback.showExecuteUi({ x: 500, y: 800 });
    }
    // Execute the service logic.
    return {
      code: visibleVoiceControl.ResultCode.SUCCESS,
      speechText: `Playing ${request.name}`,
      playClickSound: true
    };
  }
  
  // Execute the voice command based on the badge index.
  onExecuteIndex(context: visibleVoiceControl.VisibleVoiceControlContext,
    request: visibleVoiceControl.ExecuteIndexRequest): visibleVoiceControl.ExecuteResponse {
    console.info(`Execute index: ${request.index}`);
    return {
      code: visibleVoiceControl.ResultCode.SUCCESS,
      playClickSound: true
    };
  }
  
  // Execute the voice command based on the selected item with the focus, for devices that support focus navigation (such as TV).
  onExecuteSelect(context: visibleVoiceControl.VisibleVoiceControlContext,
    request: visibleVoiceControl.ExecuteSelectRequest): visibleVoiceControl.ExecuteResponse {
    console.info('Execute select');
    return {
      code: visibleVoiceControl.ResultCode.SUCCESS,
      playClickSound: true
    };
  }
  ```
  - If a network request needs to be initiated in the callback, the network timeout or failure scenario must be handled. In this case, the ResultCode.FAILURE should be returned in a timely manner and a user-friendly speechText should be provided to the user.
  - A user may quickly and continuously issue multiple voice commands. The app should ensure that the next command is processed only after the previous command is executed, or reject the new command and return an appropriate status code during the execution.
8. When the voice assistant exits, is unbound, or crashes, the app should perform cleanup in the onDisconnect callback (for example, hiding the badge and resetting the UI status) to ensure that the UI status is consistent.
  ```
  // Called when the user exits the app, hiding all badges on the current page.
  onHideCornerMark(context: visibleVoiceControl.VisibleVoiceControlContext):
    visibleVoiceControl.ResultCode {
    return visibleVoiceControl.ResultCode.SUCCESS;
  }
  
  // Called when the voice assistant is unbound or crashes, clearing all visible and voice-enabled states.
  onDisconnect(): void {
    this.callback = null;
    // Perform disconnection cleanup, including removing badges and resetting the UI status, to prevent the badges from being permanently displayed due to voice assistant crashes.
    console.info('VisibleVoiceControl disconnected, cleanup');
  }
  ```
  The onDisconnect callback can also be received when the voice assistant crashes. The app needs to implement this API to clear all visible and voice-enabled states.
9. When the UI of the app changes (for example, the hot words or badges change), the app needs to proactively notify the voice assistant to update the information. If the UI loading takes a long time, the app needs to send a UI information update notification after the loading is complete to ensure that the complete UI information is obtained at a time.
  ```
  notifyChange(): void {
    // Notify the voice assistant when the UI content changes.
    this.callback?.notifyChange(visibleVoiceControl.ChangeType.WINDOW_UPDATE);
  
    // Notify the voice assistant when the focus changes.
    this.callback?.notifyChange(visibleVoiceControl.ChangeType.FOCUS_CHANGE);
  }
  ```
  Information during UI loading cannot be reported. Otherwise, the hot words may not take effect.

#### Voice Command Generalization

After the development is complete, you can perform self-verification by referring to the following sentence patterns. The voice assistant can generalize and understand users' voice commands. The app does not need to process all possible expressions. The syntax of a voice command is as follows:

**Sentence pattern 1:** [Verb prefix] [Verb] [Verb suffix] [Noun] [Modal particles]

- Example: Play the high definition cinema for me.

**Sentence pattern 2:** [Verb prefix] [Preposition] [Noun] [Noun suffix] [Verb] [Verb suffix] [Modal particles]

- Example: Please play the high definition cinema for me.

**Sentence pattern 3:** [Preposition] [Noun] [Noun suffix] [Verb prefix] [Verb] [Verb suffix] [Modal particles]

- Example: Please play the high definition cinema for me.

Relevant parameters need to be set as follows:

- (Optional) Verb prefix: Help me/I want/I need/Please/Please help me
- (Optional) Preposition: Please/Let
- (Optional) Modal particles: Ah/Wow/Please/Right?/Do you?

#### Scene and Action Mapping

When the app returns each hot word in onGetVisibleInfo, the scene field is used to specify the service scene type to which the hot word belongs. The voice assistant infers the action type based on the scene type and the verb in the user's voice command. During the execution of the callback methods onExecuteName and onExecuteIndex, the scene and action are sent back to the app, and the app executes the corresponding service logic. The mapping between scenes and actions is as follows:

| Scene | Supported Action | Description |
| --- | --- | --- |
| VIDEO | OPEN, RUN | Video Play Control |
| AUDIO | OPEN, RUN | Audio playback control |
| PAGE | OPEN | Navigation |
| NAVIGATION | RUN | Destination navigation |
| SWITCH | OPEN, CLOSE | Switching |
| SETTING_MODE | OPEN, SET | Setting list item switching |
| EXECUTOR | OPEN, CLOSE, RUN, DELETE, ADD, SET | Customized execution logic |
| COMMON | OPEN, CLOSE, RUN, DELETE, ADD, SET | Common UI elements |
| PROGRESS | SET, UP, DOWN | Progress bar adjustment |
| SELECTOR | SET | Multi-choice selection |
| SET_TEMPERATURE | SET, UP, DOWN | Temperature control |
| SET_LUMINANCE | SET, UP, DOWN | Brightness adjustment |
| SET_COLOR_TEMPERATURE | SET, UP, DOWN | Color temperature adjustment |
| SET_CURTAIN | SET, UP, DOWN | Curtain controls |
