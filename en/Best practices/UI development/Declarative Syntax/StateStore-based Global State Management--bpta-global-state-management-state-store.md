---
title: "StateStore-based Global State Management"
source: https://developer.huawei.com/consumer/en/doc/doccenter-ui-dev/bpta-global-state-management-state-store
fileName: bpta-global-state-management-state-store
lang: en
section: "Best practices > UI development > Declarative Syntax"
updated: "2026-11-23 13:48:39"
---
# StateStore-based Global State Management

#### Overview

During page development with ArkUI, sharing state among multiple components is a common scenario. ArkUI provides decorators such as **@State** + **@Prop**/**@Link** and **@Provide** + **@Consume** to share state between parent and child components. However, these methods can lead to coupling of state data.

StateStore is a solution provided by ArkUI to decouple state from UI. It supports globally maintaining state and elegantly solves the problem of state sharing. By decoupling state from the UI, it allows multiple components to easily share and update the global state. By separating state management logic from component logic, it simplifies maintenance.

The following features are provided:

- Decouples state objects from the UI and supports global state operations.
- Updates state objects in subthreads.
- Supports preprocessing and postprocessing of state updates.

#### Status of State Management in ArkUI

A common pitfall when multiple components share the same state is that the state data must be passed and maintained through their common parent components.

The following figure is an example of the add and delete functions on a to-do list.

**Figure 1**Effect of the to-do list

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/24/v3/Nwq_XssnRFW2Z-0D-r9vXw/en-us_image_0000002795404896.png?HW-CC-KV=V1&HW-CC-Date=20261205T130732Z&HW-CC-Expire=31536000000&HW-CC-Sign=7BA380E72E4458E115786251275DCC24A63F4D653B139CE028ADF64067D6E9B9)

The **Add** and **Delete** buttons are located in separate sibling components. During development, the parent component needs to maintain a **listDatas** list and use the **@Link** decorator to implement bidirectional data synchronization. In this way, the states of sibling components can be synchronized. The logic of the delete function and that of the add function are processed by different child components. However, both components need to import the **listDatas** data, which is irrelevant to UI rendering, resulting in high coupling between the state and the UI. This makes state management complex, difficult to maintain, and hard to extend. The component structure is as follows.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f6/v3/6GuiayitRYS4-IGCMxo8GA/en-us_image_0000002795404892.png?HW-CC-KV=V1&HW-CC-Date=20261205T130732Z&HW-CC-Expire=31536000000&HW-CC-Sign=08E5106A2E67642FD90494C9847FB7209EB7D0372967C15C616594810648D888)

This is where StateStore comes into the picture. With StateStore, you can store the **listDatas** data in the global repository (**Store**). Components obtain data from **Store** for UI rendering and send events to **Store** for data update. In this way, the state update logic is managed in a centralized manner, and components do not need to import extra state data for logic processing, thereby implementing low coupling between the state and the UI. The component structure is as follows.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7d/v3/nc_ctG-pQHKhkcIZWBqXBA/en-us_image_0000002795564834.png?HW-CC-KV=V1&HW-CC-Date=20261205T130732Z&HW-CC-Expire=31536000000&HW-CC-Sign=74D2B8FD6363EF3A15CA3A1A857814E4C3B7D18286C9FA9A703E00595A6D2954)

#### How to Implement

StateStore implements global state management based on the ArkUI state management features ([@Observed and @ObjectLink Decorators: Observing Property Changes in Nested Class Objects](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-observed-and-objectlink) and [@ObservedV2 and @Trace Decorators: Observing Property Changes in Classes](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-new-observedv2-and-trace)). The UI distributes events, and the state management repository (**Store**) triggers the corresponding state update logic to decouple the state from the UI.

Steps:

1. The **@ObservedV2** decorator class implements data listening.

2. The Store manages observed objects in a centralized manner.

3. State changes trigger UI updates via the decorator.

**Figure 2****Working principle**

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a3/v3/bDSNNCP7T9qdpJOHUJXv5A/en-us_image_0000002823964891.png?HW-CC-KV=V1&HW-CC-Date=20261205T130732Z&HW-CC-Expire=31536000000&HW-CC-Sign=FC2A2466F510D5E51824F9DD26AC405AB00A1C5402534112C57461DFE3DE3252)

**Core concepts**

- View: view layer.
  **View** consists of various UI components and can respond to user operations. When a user interacts with the UI, **View** uses the **dispatch** method to distribute an **Action** event to trigger the state update process.
- Store: state management repository.
  As the core of state management, **Store** provides two key methods for the external: **getState()** and **dispatch(action)**. The **getState()** method allows external access to the current state information, while the **dispatch(action)** method is used to receive and process **Action** events from the UI.
- Reducer: state update logic processing function.
  **Reducer** is a function dedicated to state update logic. It updates the state based on the instructions carried by the passed **Action** events. Each **Action** event carries a specific instruction, and **Reducer** precisely modifies the state according to these instructions.
- Dispatch: event dispatch method.
  **Dispatch** acts as the bridge between the UI and **Store**, and it is the only way for the UI to trigger state updates. The UI calls the **Dispatch** method to send the **Action** object that encapsulates the event type to **Store** to trigger the subsequent state update process.
- Action: event description object.
  An **Action** is an object used to describe an event that occurs. It contains two important properties: **type** and **payload**. The **type** property identifies the type of event, while the **payload** property carries the specific data related to the event. With these properties, **Action** can completely describe an event and instruct **Reducer** to update the state.

**UI re-render principle**

The capability of UI re-rendering upon data changes depends on the data observation capability of **@Observed**/**@ObservedV2** on the system. StateStore does not take over the data-driven UI updates.

For details about the preceding concepts and basic usage, see [StateStore](https://gitcode.com/openharmony-sig/state_store/blob/master/README.md).

#### How to Develop

1. Defining service data
  Use **@Observed** or **@ObservedV2** to modify service data and generate an instance object.
2. Defining the state update logic function
  Define the state processing function **Reducer**, which is used to update data based on service logic.
3. Creating a state management repository
  To manage state updates in a centralized manner, you can use the **StateStore.createStore** method to create a state management repository (**Store** object). When the **createStore** method is called, to pass the object instance and service logic function of the service data to bind the corresponding initial state and **Reducer** to the **Store** object.
4. UI component initial rendering
  Within the component, call the **getState()** method of the **Store** object to obtain service data and write the UI structure based on this data. In this way, the component can be rendered based on the obtained data.
5. UI component re-render
  1. Create an Action event object.
    The purpose of this step is to tell the **Store** object what you want to do. For example, if you want to add a piece of data, create an **AddAction** event.
  2. Trigger the event on the UI.
    Once the event is defined, an operation is required to trigger it. Call the **dispatch(AddAction)** method to send the event to the **Store** object. Upon receiving the event, **Store** notifies the actual processor — **Reducer** — which processes the corresponding add logic based on the received **AddAction** event and updates the state data.
  3. Re-render the UI.
    After the logic of a **Reducer** function is triggered, the state is updated accordingly. With the observation capability of the **@Observed** or **@ObservedV2** decorator, the UI is re-rendered to reflect changes in the state.

#### Using StateStore to Decouple States from UIs

#### When to Use

During the development of complex apps, the strong coupling between states and UIs often results in bloated code and poor maintainability, especially when multiple components need to share states. By using StateStore, you can completely decouple state management logic from the UI, achieving centralized state management and updates, thereby simplifying code structure and improving maintainability.

This section uses the Notepad app as an example to describe how to achieve state sharing and updates across multiple components using StateStore while maintaining the simplicity of the UI layer.

**Figure 3****Effect**

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/cb/v3/3wXTrfoASQu5SDlCfY7osg/en-us_image_0000002795404898.png?HW-CC-KV=V1&HW-CC-Date=20261205T130732Z&HW-CC-Expire=31536000000&HW-CC-Sign=E979848F8467528A81788AC874716C6C0E2F848ED2D801C00223D6DE7F4AB0D1)

#### How to Develop

1. Define the page data.
  Use **@ObservedV2** to define the data **TodoList** and **TodoItem** required by the page.
  ```
  @ObservedV2
  export class TodoStoreModel {
    @Trace public todoList: TodoItemData[] = [];
    @Trace public isShow: boolean = false;
    public addTaskTextInputValue: string = '';
    // ...
  
    @Computed
    get uncompletedTodoList(): TodoItemData[] {
      return this.todoList.filter(item => !item.selected);
    }
  
    @Computed
    get completedTodoList(): TodoItemData[] {
      return this.todoList.filter(item => item.selected);
    }
  }
  ```
  ```
  @ObservedV2
  export class TodoItemData {
    public id: number = NUM_0;
    @Trace public taskDetail: string = '';
    @Trace public selected?: boolean;
    // ...
  
    constructor(taskDetail: string, selected?: boolean, id?: number) {
      this.id = id ? id : Date.now();
      this.taskDetail = taskDetail;
      this.selected = selected;
      // ...
    }
  
    // ...
  }
  ```
2. Create a state management repository.
  - Define the state update event type Action.
    ```
    export default class TodoListActions {
      public static getTodoList: Action = StateStore.createAction('getTodoList');
      public static addTodoList: Action = StateStore.createAction('addTodoList');
      public static deleteTodoItem: Action = StateStore.createAction('deleteTodoItem');
      public static updateTaskDetail: Action = StateStore.createAction('updateTaskDetail');
      public static completeTodoItem: Action = StateStore.createAction('completeTodoItem');
      // ...
    };
    ```
  - Define the state processing function TodoReducer.
    ```
    export const todoReducer: Reducer<TodoStoreModel> = (state: TodoStoreModel, action: Action) => {
      let globalContent = GlobalContext.getInstance();
      uiContext = globalContent.getUIContext();
      switch (action.type) {
        case TodoListActions.getTodoList.type:
          return async () => {
            state.todoList = (await RdbUtil.getInstance(uiContext?.getHostContext()!)).query();
          };
        case TodoListActions.addTodoList.type:
          if (state.addTaskTextInputValue === '') {
            uiContext!.getPromptAction().showToast({ message: $r('app.string.empty') });
            return null;
          }
          state.todoList.push(new TodoItemData(state.addTaskTextInputValue));
          state.isShow = false;
          state.addTaskTextInputValue = '';
          break;
        case TodoListActions.deleteTodoItem.type:
          // ...
          break;
        case TodoListActions.updateTaskDetail.type:
          // ...
          break;
        case TodoListActions.completeTodoItem.type:
          // ...
          break;
        // ...
      }
      return null;
    };
    ```
  - Create a state management repository.
    ```
    export const TODO_LIST_STORE_ID = 'todoListStore';
    
    export const todoStore: Store<TodoStoreModel> =
      StateStore.createStore(TODO_LIST_STORE_ID, new TodoStoreModel(), todoReducer, [logMiddleware]);
    ```
3. Handle operations on the UI.
  - Use getState() to obtain the state data in Store.
  - Use dispatch() to dispatch a state update event to refresh the UI.
  In the following example, in the **Index** component, the **getState()** method is used to obtain the state data and bind the state data to the UI. The **dispatch()** method is used to trigger a **GetTodoList** event to obtain full data and update the state. In the **TodoItem** child component, the **dispatch()** method is used to dispatch a **CompleteTodoItem** event to change the global state and set the current item to completed.
  ```
  @Entry
  @ComponentV2
  struct Index {
    @Local viewModel: TodoStoreModel = todoStore.getState();
    // ...
    aboutToAppear(): void {
      // The dispatch triggers a GetTodoList event to get the full data and update the status
      todoStore.dispatch(TodoListActions.getTodoList);
    }
  
    // ...
    build() {
      Column() {
        // ...
        if (this.viewModel.todoList.length > NUM_0) {
          List({ space: 12 }) {
            if (this.viewModel.uncompletedTodoList.length > NUM_0) {
              ListItemGroup({ header: this.todayGroupHeader(), space: 12 }) {
                ForEach(this.viewModel.uncompletedTodoList, (item: TodoItemData) => {
                  ListItem() {
                    TodoItem({ itemData: item });
                  };
                }, (item: TodoItemData) => item.id.toString());
              };
            }
            // ...
          }.width('100%')
          .height('100%')
          .layoutWeight(NUM_1);
  
          // ...
    }
  }
  ```
  ```
  @ComponentV2
  export struct TodoItem {
    @Param @Require itemData: TodoItemData;
    // ...
  
    build() {
      Row({ space: 8 }) {
        Checkbox({ name: 'checkbox1', group: 'checkboxGroup' })
          .select(this.itemData.selected)
          .shape(CheckBoxShape.CIRCLE)
          .onChange((_value) => {
            /*
             * The child component changes the global state by sending a CompleteTodoItem event through
             * the dispatch method,setting the current item to complete
             */
            todoStore.dispatch(TodoListActions.completeTodoItem.setPayload({ id: this.itemData.id, value: _value }));
          });
        // ...
      }
      // ...
    }
  }
  ```

By using StateStore, you can keep your UI layer clean and focused on the UI description and event distribution while state management is handled centrally and efficiently. When any operation is performed on the UI, it sends an **Action** event to **Store** to execute the specific logic through the dispatch operation triggered by an event. In this way, the UI is decoupled from the state.

#### Synchronizing Subthreads with the Database

#### When to Use

In HarmonyOS development, subthreads are not allowed to directly modify or operate the UI state. As a result, after a subthread completes complex task processing, additional logic is required to synchronize the task result to the main thread for state update.

To address this issue, StateStore provides the **SendableAction** mechanism, which allows you to dispatch **Action** events in subthreads in the same way as in the main thread, without having to worry about the state update logic.

This section describes how to send state update events in a subthread under the scenario of synchronizing a database in a subthread.

**Figure 4****Effect**

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6c/v3/RPsc-Z2hSsmlrLmyg5raNg/en-us_image_0000002823964887.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130732Z&HW-CC-Expire=31536000000&HW-CC-Sign=0D4F23F327FB65B180E2C38B95E0E488399FEE175330340FB1A4A17D899DD419)

In the preceding figure, when the user taps the database synchronization button. The subthread reads and writes data in the database, with a progress indicator showing the progress.

#### How to Develop

1. Define the data.
  ```
  @Sendable
  export class ToDoItemSendable implements lang.ISendable {
    public id: number;
    public detail: string;
    public selected: boolean;
    public state: number;
  
    constructor(id: number, detail: string, selected: boolean = false) {
      this.id = id;
      this.selected = selected;
      this.detail = detail;
      this.state = 0;
    }
  }
  ```
2. Define the subthread operation function and send SendableAction.
  Use the **StateStore.createSendableAction** method to define a **sendableAction** event, which functions the same as **Action**. In a subthread, use **sendData** of **taskpool** to send a **sendableAction** event.
  The **createSendableAction** method accepts the following parameters:
  - storeId: (mandatory) specifies the data warehouse to be operated by the current sendableAction event. The value is a string.
  - type: (mandatory) specifies the type of the current sendableAction event. This type must correspond to a logic event in Reducer. The value is a string.
  - payload?: (optional) specifies the parameters of the event. The value is an ESObject object.
    ```
    @Concurrent
    async function concurrentUpdateProgress(context: Context, data: ToDoItemSendable[]): Promise<void> {
      const NUM_0: number = 0;
      const NUM_MINUS_1: number = -1;
      const DOMAIN_LOG: number = 0X0000;
      try {
        let rdb = await RdbUtil.getInstance(context);
        const originalIds = rdb.getAllIds();
        const toAdd = data.filter(todo =>!originalIds.some(id => todo.id === id));
        const toUpdate = data.filter(todo => todo.state === NUM_0 && originalIds.indexOf(todo.id) > NUM_MINUS_1);
        const toDelete = originalIds.filter(id =>!data.some(todo => todo.id === id));
        // send setTotal event to set the total number of progress bars
        taskpool.Task.sendData(StateStore.createSendableAction(TODO_LIST_STORE_ID, TodoListActions.setTotal.type,
          toAdd.length + toUpdate.length + toDelete.length));
    
        const sleepTime: number = 500;
        for (const todo of toAdd) {
          rdb.inset(todo);
          await sleep(sleepTime);
          // send the update progress bar event updateProgress
          taskpool.Task.sendData(StateStore.createSendableAction(TODO_LIST_STORE_ID, TodoListActions.updateProgress.type,
            todo.id));
        }
        // ...
      } catch (err) {
        hilog.error(DOMAIN_LOG, 'TaskPoolUtil', `Failed to iconcurrentUpdateProgress. Code:${err.code}, message:${err.message}`);
      }
    }
    ```
3. After the main thread receives the event, trigger dispatch to modify the state data.
  The main thread uses **onReceiveData** to receive the **sendableAction** event sent by **sendData**, and then calls **StateStore.receiveSendableAction** to execute the event to instruct **Reducer** to modify the state.
  ```
  export async function syncDatabase(): Promise<void> {
    try {
      const todos: TodoItemData[] = todoStore.getState().todoList;
      const toBeSynced = todos.map(item => item.toDoItemSendable);
      let task: taskpool.Task = new taskpool.Task(concurrentUpdateProgress, uiContext?.getHostContext()!, toBeSynced);
      task.onReceiveData((data: SendableAction) => {
        // Use the receiveSendableAction method to trigger the Action sent by the child thread to refresh the state
        StateStore.receiveSendableAction(data);
      });
      await taskpool.execute(task);
      todoStore.dispatch(TodoListActions.clearProgress);
    } catch (error) {
      hilog.error(DOMAIN, 'TaskPoolUtil', `Failed to syncDatabase. code = ${error.code}, message = ${error.message}`);
    }
  }
  ```
4. Reducer defines the data operation logic.
  ```
  case TodoListActions.updateProgress.type:
    let item = state.syncTodoList.find(item => item.id === action.payload);
    item?.updateState(NUM_1);
    state.progress.value++;
    break;
  case TodoListActions.setTotal.type:
    state.syncTodoList = state.todoList.filter(item => item.state === NUM_0);
    state.progress.total = action.payload;
    break;
  ```
5. Perform UI rendering.
  ```
  @CustomDialog
  export struct AsyncProgressBuilder {
    controller: CustomDialogController;
    // ...
  
    build() {
      Column() {
        // ...
        Progress({
          value: todoStore.getState().progress.value,
          total: todoStore.getState().progress.total,
          type: ProgressType.Linear
        }).style({ enableSmoothEffect: true })
          .width('100%')
          .height(PROGRESS_HEIGHT);
      }
      // ...
    }
  }
  ```

#### State Update Log Tracepoints

#### When to Use

In state management, it is often necessary to perform additional operations before or after updating the state, such as logging state changes or verifying permissions. However, integrating these additional operations directly into the core state management logic can result in code that is cumbersome and difficult to maintain.

To address this issue, middleware emerges. Middleware is a flexible extension mechanism that allows custom logic to be inserted into the process between the dispatching of an action and the processing of that action by **Reducer**, thereby decoupling general functionalities from the core state management logic.

This section describes how to use middleware to extend state management functionality through log tracepoints.

**Figure 5****Effect** 
![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c6/v3/WPmbDwCySPWs9mhOxw-7OA/en-us_image_0000002795564840.png?HW-CC-KV=V1&HW-CC-Date=20261205T130732Z&HW-CC-Expire=31536000000&HW-CC-Sign=2300AABBB876E53253CC126DF488ED40EF00943208D5ABE27B5D1ECD4664E549)

**Figure 6****Middleware execution process**

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1a/v3/AKq2hBCrR3awhjeD1Xr-UA/en-us_image_0000002823964885.png?HW-CC-KV=V1&HW-CC-Date=20261205T130732Z&HW-CC-Expire=31536000000&HW-CC-Sign=060ECC4D9E25387A268A444D2AD8A7C113EA47C403A5C31DCF9967B5C88FD36C)

#### How to Develop

1. Define the middleware.
  Implement the **beforeAction** and **afterAction** hook methods based on service logic requirements to execute customized logic before and after state update.
  ```
  export class MiddlewareInstance<T> extends Middleware<T> {
    public beforeAction: MiddlewareFuncType<T>;
    public afterAction: MiddlewareFuncType<T>;
  
    constructor(beforeAction: MiddlewareFuncType<T>, afterAction: MiddlewareFuncType<T>) {
      super();
      this.beforeAction = beforeAction;
      this.afterAction = afterAction;
    }
  }
  
  const DOMAIN: number = 0x0000;
  export const logMiddleware = new MiddlewareInstance<TodoStoreModel>((state: TodoStoreModel, action: Action) => {
    hilog.info(DOMAIN, 'StateStoreSample', `logMiddleware-before1: ${JSON.stringify(state.todoList)}, ${action.type}`);
    return MiddlewareStatus.NEXT;
  }, (state: TodoStoreModel) => {
    hilog.info(DOMAIN, 'StateStoreSample', `logMiddleware-after: ${JSON.stringify(state.todoList)}`);
    return MiddlewareStatus.NEXT;
  });
  ```
2. Use the middleware.
  ```
  export const TODO_LIST_STORE_ID = 'todoListStore';
  
  export const todoStore: Store<TodoStoreModel> =
    StateStore.createStore(TODO_LIST_STORE_ID, new TodoStoreModel(), todoReducer, [logMiddleware]);
  ```

After the LogMiddleware is registered in **Store**, the **beforeAction** logic of the LogMiddleware is triggered to print logs before any state update logic is executed. After any state update logic is executed, the **afterAction** logic is triggered to print logs.

#### Sample Code

- Global State Management Based on StateStore
