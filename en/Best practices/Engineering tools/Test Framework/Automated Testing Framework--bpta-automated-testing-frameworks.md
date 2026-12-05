---
title: "Automated Testing Framework"
source: https://developer.huawei.com/consumer/en/doc/doccenter-engineering-tools/bpta-automated-testing-frameworks
fileName: bpta-automated-testing-frameworks
lang: en
section: "Best practices > Engineering tools > Test Framework"
updated: "2026-11-23 13:54:22"
---
# Automated Testing Framework

#### Overview

The [automated testing framework](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkxtest-guidelines) is a comprehensive client-side testing system designed for multi-device, full-scenario verification. Built on DevEco Studio (IDE) and Hvigor (build system), it integrates capabilities such as UI testing ([@ohos.UiTest](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-uitest)) and unit testing ([@ohos/hypium](https://ohpm.openharmony.cn/#/en/detail/@ohos%2Fhypium)). Through standardized project structure, coding specifications, and execution workflows, the framework enables you to achieve efficient, high-quality verification.

This framework covers the [unit testing framework](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/unittest-guidelines), [UI testing framework](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/uitest-guidelines), and [white-box performance testing framework](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/perftest-guideline).

- Unit testing framework: Serves as the foundation of the automated testing framework to define test cases and verify execution results. Both UI test scripts and performance test scripts need to be developed based on this framework.
- UI testing framework: Calls the UiTest APIs to locate UI elements and simulate user interactions.
- White-box performance testing framework: Calls the PerfTest APIs to collect and measure core performance metrics when specified logic in the app under test is executed.

This topic introduces the implementation of the unit testing and UI testing frameworks, aiming to help you understand and master the development workflow and implementation details of the automated testing framework. The key steps are as follows:

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c6/v3/m9MYrzbyScmI85crrwvG0Q/en-us_image_0000002795404016.png?HW-CC-KV=V1&HW-CC-Date=20261205T130733Z&HW-CC-Expire=31536000000&HW-CC-Sign=9D3F3171D653A92A912335CFA96F5820460887BE6B20D74E89A56F740D91FFE5)

#### Scenario Case

#### When to Use

This section details the development workflow and implementation of the automated testing framework, focusing on unit testing and UI testing. You can apply these automated testing approaches to your apps according to specific service scenarios.

#### How to Implement

- Unit Testing
  The unit testing framework uses mocking to isolate the code under test from external dependencies. This allows for fast, isolated, and repeatable verification of app logic (such as utility functions or services) without needing to launch the entire app. This section utilizes the following features of this framework to implement unit tests.
  | Feature | Description | Usage Scenario |
  | --- | --- | --- |
  | [Basic process](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/unittest-guidelines#basic-process) | Provides basic process APIs like **describe** and **it** to define test suites and test cases, and allows you to set preconditions and cleanup conditions for them. | Defining test suites and cases that require preconditions before execution or cleanup afterwards, such as setting up and clearing timers. |
  | [Assertion](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/unittest-guidelines#assertion) | Uses assertion APIs such as **assertEqual** to verify whether an actual value matches the expected value. | Verifying if a function operates correctly. |
  | [Mock](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/unittest-guidelines#mock) | Mocks functions of custom objects. | Mocking functions that depend on external resources or complex logic, such as relying on the return value of a network request. |
  | [Data-driven testing](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/unittest-guidelines#data-driven-capability) | Executes a test suite or case multiple times with different data. | Executing multiple test cases or suites that share parameters of the same type, such as during stress testing. |

- UI Testing
  This approach employs the UI testing framework's APIs to inject simulated input events (such as taps or swipes) to specific coordinates or components, automating UI interaction and verification. This section provides the following implementation solutions for different UI testing scenarios.
  | Scenario | How to Implement |
  | --- | --- |
  | Finding a component | Create an [On](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-uitest#on9) object, describe the target component by [id](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-uitest#id9) or [type](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-uitest#type9), and then use [findComponent()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-uitest#findcomponent9) to locate the component based on its property requirements. |
  | Simulating text input | Use [inputText()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-uitest#inputtext9) to simulate text input. |
  | Simulating a tap | Use the **click** property in [Component](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-uitest#component9) or [Driver](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-uitest#driver9) to simulate a tap. |
  | Simulating a touchscreen swipe | Use the [swipe()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-uitest#swipe9) method to simulate swiping on a carousel. |
  | Waiting for page loading | Use [waitForIdle()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-uitest#waitforidle9) to wait until all components on the current UI become idle before proceeding to the next operation. |
  The UI testing flowchart is as follows:
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/66/v3/owneaRCPSgKiGFkvLIRZYA/en-us_image_0000002795563958.png?HW-CC-KV=V1&HW-CC-Date=20261205T130733Z&HW-CC-Expire=31536000000&HW-CC-Sign=BCD7966EFB32D64FB28E5C8A468AD9E947887F89FF87BF2F43CC5E88517AA64B)

#### How to Develop

1. Set up the DevEco Studio environment.
  Since test scripts are written in DevEco Studio, you first need to download [DevEco Studio](https://developer.huawei.com/consumer/en/download/) and complete the [environment setup](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/hdc#environment-setup).
2. Download and Install Hypium.
  Hypium is the testing framework for OpenHarmony. It provides the functionality to develop and execute test cases, and to display their execution results. Hypium is used for testing the APIs and UIs of apps built for the OpenHarmony platform. Open your test project in DevEco Studio and configure it using either of the following methods:
  This sample uses @ohos/hypium (V1.0.24). To use the latest version, see [@ohos/hypium](https://ohpm.openharmony.cn/#/en/detail/@ohos%2Fhypium).
  - Method 1: Download @ohos/hypium via the ohpm command.
    ```
    ohpm install @ohos/hypium@1.0.24 --save-dev
    ```
  - Method 2: In your app project's oh-package.json5 file, specify the version number in devDependencies. Then, click Sync Now at the top of the editor window to apply the configuration change and synchronize the project. After this, you can use the framework features of the specified version.
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/fb/v3/1oDEWseiQl-I2COfdMkyKQ/en-us_image_0000002823964003.png?HW-CC-KV=V1&HW-CC-Date=20261205T130733Z&HW-CC-Expire=31536000000&HW-CC-Sign=D00905BE72B60FAC666CB51722FF6EDEA99BC393B0366C0F472EB9AF5F002043)
3. Create a test script.
  Import the required [unit testing framework capabilities](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/unittest-guidelines#using-jsunit-capabilities) and dependent APIs in other test scripts, and [develop the unit test script](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/unittest-guidelines#writing-a-unit-test-script). For details, see [Creating an ArkTS Test Case](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-instrument-test#section36049271219).
  Start the page under test and verify that the page displayed on the device is the expected one. The flowchart is as follows:
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f1/v3/57xsCQIlTzamEwqUE-zLVw/en-us_image_0000002795404014.png?HW-CC-KV=V1&HW-CC-Date=20261205T130733Z&HW-CC-Expire=31536000000&HW-CC-Sign=469A276A0815442193A702E8A8BA1B15F6A7B4AE814138C3B74A620A6A813F3D)
  In automated testing, the **it** function from the [basic workflow capabilities](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/unittest-guidelines#basic-process) is commonly used to define a test case, with its parameters listed in the following table.
  | Parameter | Type | Mandatory (Yes/No) | Description |
  | --- | --- | --- | --- |
  | testCaseName | string | Yes | Name of a test case, used to identify the test case. |
  | attribute | TestType \| Size \| Level | Yes | Test type, used to categorize the test case. |
  | func | Function | Yes | Asynchronous function (**async**) containing the specific logic of the test case. |
  After creating a test case with **it**, obtain the app's bundle name via [AbilityDelegatorRegistry](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-ability-abilitydelegatorregistry). Then, construct a **Want** object and call [startAbility()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-application-abilitydelegator#startability9) to launch the app. After the app is loaded, call [getCurrentTopAbility()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-application-abilitydelegator#getcurrenttopability9) to obtain the foreground page displayed on the device, and use [expect()](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/unittest-guidelines#basic-process) and [assertEqual()](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/unittest-guidelines#assertion) to assert whether the current page is the expected launch page.
  ```
  const delegator: abilityDelegatorRegistry.AbilityDelegator = abilityDelegatorRegistry.getAbilityDelegator();
  
  export default function UITest() {
    describe('UITest', () => {
  
      /**
       * Start the application to be tested.
       */
      it('startApp', Level.LEVEL3, async (done: Function) => {
        hilog.info(0x0000, 'testTag', '%{public}s', "UITest: TestUiExample begin");
        // Initialize the Driver object.
        const driver = Driver.create();
        const bundleName = abilityDelegatorRegistry.getArguments().bundleName;
        // Specify the bundle name and ability name of the application to be tested.
        const want: Want = {
          bundleName: bundleName,
          abilityName: 'EntryAbility'
        }
        // Start the application to be tested.
        await delegator.startAbility(want);
        // Wait until the application starts.
        await driver.waitForIdle(4000, 5000);
        const ability: UIAbility = await delegator.getCurrentTopAbility();
        hilog.info(0x0000, 'testTag', '%{public}s', "get top ability");
        // Ensure that the top ability of the application is the specified ability.
        expect(ability.context.abilityInfo.name).assertEqual('EntryAbility');
        done();
      })
      // ...
    })
  }
  ```
4. Develop unit test cases.
  - Basic process
    Use [beforeAll()](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/unittest-guidelines#basic-process) to define preconditions and [afterAll()](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/unittest-guidelines#basic-process) to define cleanup conditions. Preconditions execute once before all test cases start, and cleanup conditions execute once after all test cases finish.
    ```
    let success = -1;
    let timeout = 0;
    
    beforeAll(() => {
      // Preset increment action before all test cases of the test suite start.
      success++;
      // Set a timer before all test cases of the test suite start.
      timeout = setTimeout(() => {
        hilog.info(0x0000, 'testTag', '%{public}s', 'setTimeout');
      }, 1000);
    })
    
    beforeEach(() => {
      // Preset increment action before each test case of the test suite starts.
      success++;
    })
    
    afterEach(() => {
      hilog.info(0x0000, 'testTag', '%{public}s', `success: ${success}`);
    })
    
    afterAll(() => {
      hilog.info(0x0000, 'testTag', '%{public}s', 'AfterAll executed');
      hilog.info(0x0000, 'testTag', '%{public}s', `success: ${success}`);
      // Clear the timer after all test cases of the test suite end.
      clearTimeout(timeout);
    })
    ```
  - Assertion
    Use [assertUndefined()](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/unittest-guidelines#assertion) to check if a value is **undefined**, and use [assertEqual()](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/unittest-guidelines#assertion) to verify if an actual value meets the expected value.
    ```
    it('inputAccountLength', 0, () => {
      let inputAccountLength = CommonConstants.INPUT_ACCOUNT_LENGTH;
      // Check if INPUT_ACCOUNT_LENGTH is not undefined.
      expect(inputAccountLength).not().assertUndefined();
      expect(inputAccountLength).assertEqual(11);
    })
    ```
    Verify that the length and data type of the return value from a custom function in the **mainViewModel** class meet expectations.
    ```
    it('getFirstGridData', 0, () => {
      const firstGridData = mainViewModel.getFirstGridData();
      // Verify if the return value of getFirstGridData is eight.
      expect(firstGridData.length).assertEqual(8);
      // Verify if the type of firstGridData[0] is 'ItemData'.
      expect(firstGridData[0] instanceof ItemData).assertTrue();
    })
    ```
  - Mock
    Mock the **getSwiperImages()** function in the **mainViewModel** class and set the return value of the function after being mocked. After the test case execution, restore the mocked object's instance.
    ```
    it('getSwiperImages', 0, () => {
      const swiperImages = mainViewModel.getSwiperImages();
      expect(swiperImages).assertInstanceOf('Array');
      expect(swiperImages.length).assertEqual(4);
      // Mock the getSwiperImages function of the mainViewModel class.
      let mocker = new MockKit();
      let getSwiperImages = mocker.mockFunc(mainViewModel, mainViewModel.getSwiperImages);
      // The result '[]' is returned when the function is called with any arguments passed in.
      when(getSwiperImages)(ArgumentMatchers.any).afterReturn([]);
      expect(mainViewModel.getSwiperImages()).assertInstanceOf('Array');
      expect(mainViewModel.getSwiperImages().length).assertEqual(0);
      // Restore the mocked object instances.
      mocker.clear(mainViewModel);
      // Verify if the mocked object instances are restored.
      expect(mainViewModel.getSwiperImages().length).assertEqual(4);
    })
    ```
  - Data-driven testing
    Data-driven testing requires ability capabilities. For details, see [Defining Custom Ability and Resources](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-instrument-test#section760061533). Example file content can be viewed in the corresponding module's **build/{productName}/intermediates/src/ohosTest** directory after [test case execution](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-instrument-test#section14415226122419).
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e3/v3/AUSs1f1kQpiHzztCme5iJQ/en-us_image_0000002823964001.png?HW-CC-KV=V1&HW-CC-Date=20261205T130733Z&HW-CC-Expire=31536000000&HW-CC-Sign=86C7CE0D4C8ABE627EC88DD0E72CD103E250CD327717B9E792D4DB0355264E8B)
    After defining the ability, add configuration fields such as **mainElement**, **pages**, and **abilities** in the **module.json5** file. For details about the fields, see [module.json5 Configuration File](https://developer.huawei.com/consumer/en/doc/doccenter-getting-started/module-configuration-file).
    ```
    {
      "module": {
        "name": "entry_test",
        "type": "feature",
        "description": "$string:module_test_desc",
        "mainElement": "TestAbility",            // Corresponds to the ability name in the abilities section below.
        "deviceTypes": [
          "phone"
        ],
        "deliveryWithInstall": true,
        "installationFree": false,
        "pages": "$profile:test_pages",          // Corresponds to the test_pages.json file under resources > base > profile.
        "abilities": [                           // Configuration of the ability to add.
          {
            "name": "TestAbility",
            "srcEntry": "./ets/testability/TestAbility.ets",
            "description": "$string:TestAbility_desc",
            "icon": "$media:icon",
            "label": "$string:TestAbility_label",
            "exported": true,
            "startWindowIcon": "$media:icon",
            "startWindowBackground": "$color:start_window_background"
          }
        ]
      }
    }
    ```
    The **resources** directory under **build/{productName}/intermediates/src/ohosTest** does not include icon files; you need to add them manually.
    The data-driven capability determines how many times a test case runs and the parameters passed for each run, based on the test data configuration. This functionality relies on the **data.json** configuration file.
    ```
    {
      "suites": [
        {
          "describe": [
            "MainViewModelTest"
          ],
          "stress": 1,
          "items": [
            {
              "it": "testDataDriverAsync",
              "stress": 2,
              "params": [
                {
                  "name": "tom",
                  "value": 5
                },
                {
                  "name": "jerry",
                  "value": 4
                }
              ]
            },
            {
              "it": "testDataDriver",
              "stress": 3
            }
          ]
        }
      ]
    }
    ```
    For the stage model, import **data.json** into the **TestAbility.ets** file under the **TestAbility** directory within the test project and set the parameters before the execution of **Hypium.hypiumTest()**.
    ```
    export default class TestAbility extends UIAbility {
      abilityDelegator: abilityDelegatorRegistry.AbilityDelegator;
    
      constructor() {
        super();
        this.abilityDelegator = abilityDelegatorRegistry.getAbilityDelegator();
      }
    
      onCreate(want: Want, launchParam: AbilityConstant.LaunchParam) {
        hilog.info(0x0000, 'testTag', '%{public}s', 'TestAbility onCreate');
        hilog.info(0x0000, 'testTag', '%{public}s', 'want param:' + JSON.stringify(want) ?? '');
        hilog.info(0x0000, 'testTag', '%{public}s', 'launchParam:' + JSON.stringify(launchParam) ?? '');
        let abilityDelegatorArguments: abilityDelegatorRegistry.AbilityDelegatorArgs;
        abilityDelegatorArguments = abilityDelegatorRegistry.getArguments();
        hilog.info(0x0000, 'testTag', '%{public}s', 'start run testcase!!!');
        // Set the data before Hypium.hypiumTest() is executed.
        Hypium.setData(data);
        Hypium.hypiumTest(this.abilityDelegator, abilityDelegatorArguments, testsuite);
      }
    
      // ...
    }
    ```
    Define test cases within the test suite (**MainViewModelTest**) configured in the **data.json** file. The test case names must match the **it** names under **items** in the configuration.
    ```
    interface ParmObj {
      name: string,
      value: number
    }
    
    export default function MainViewModelTest() {
      describe('MainViewModelTest', () => {
        // ...
        it('testDataDriverAsync', 0, async (done: Function, data: ParmObj) => {
          // Use data object to receive parameters passed from data.json.
          hilog.info(0x0000, 'testTag', '%{public}s', `name: ${data.name}`);
          hilog.info(0x0000, 'testTag', '%{public}s', `value: ${data.value}`);
          // The name passed in data.json is either 'tom' or 'jerry'.
          expect(data.name === 'tom' || data.name === 'jerry').assertTrue();
          // Check if the actual value and the expected value '4' are within the allowable error range '1'.
          expect(data.value).assertClose(4, 1);
          done();
        });
        // ...
      })
    }
    ```
5. Develop UI test cases.
  In the UI testing framework, you can use [UiTest](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-uitest) APIs to simulate operations like tap, double-tap, long-press, and swipe to verify UI behavior in your app.
  - Simulating text input
    Match the target component using an [On](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-uitest#on9) object, then simulate text input using [inputText()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-uitest#inputtext9).
    ```
    it('accountInputText', TestType.FUNCTION, async () => {
      let driver = Driver.create();
      // Match TextInput component by id.
      let on = ON.id('account');
      let accountInput = await driver.findComponent(on);
      await accountInput.inputText('123456');
      let account = await accountInput.getText();
      expect(account).assertEqual('123456');
    })
    ```
  - Simulating a touchscreen gesture
    Use [click()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-uitest#click9-1) to simulate a touchscreen tap to dismiss the keyboard. Then, find the **Button** component using [findComponent()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-uitest#findcomponent9) and click it to perform a login action.
    ```
    it('loginButton', TestType.FUNCTION, async () => {
      let driver = Driver.create();
      // Click the location of the confirm button in the input method to collapse the input method.
      await driver.click(1196, 2511);
      await driver.waitForIdle(2000, 3000);
      // Check if the button is displayed.
      let loginButton = await driver.findComponent(ON.type('Button'));
      await loginButton.click();
      // Wait the application for loading to the main page.
      await driver.waitForIdle(4000, 5000);
    })
    ```
    After the **Swiper** component is loaded, use [swipe()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-uitest#swipe9) to simulate a swipe.
    ```
    it('swiper', TestType.FUNCTION, async () => {
      let driver = Driver.create();
      // Wait the Swiper component for displaying in the current page.
      await driver.waitForComponent(ON.type('Swiper'), 2000);
      // Check if the Swiper component exists.
      await driver.assertComponentExist(ON.type('Swiper'));
      await driver.waitForIdle(1000, 2000);
      // Swipe the carousel from right to left.
      await driver.swipe(1100, 700, 100, 700, 3000);
      // Wait for the swipe operation to complete.
      await driver.waitForIdle(1000, 2000);
      await driver.swipe(1100, 700, 100, 700, 3000);
      await driver.waitForIdle(1000, 2000);
    })
    ```
  - Waiting for page loading
    After using [swipe()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-uitest#swipe9) to switch pages, use [waitForIdle()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-uitest#waitforidle9) and [waitForComponent()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-uitest#waitforcomponent9) to wait for a **Toggle** component to appear, determining if the page navigation is complete.
    ```
    it('setting', TestType.FUNCTION, async () => {
      let driver = Driver.create();
      await driver.swipe(1100, 1500, 100, 1500, 3000);
      await driver.waitForIdle(1000, 2000);
      // Match the Toggle component in the ListItem component.
      let on = ON.type('Toggle').within(ON.type('ListItem'));
      await driver.waitForComponent(on, 2000);
      await driver.assertComponentExist(on);
      // ...
    })
    ```
6. Run the test script.
  After connecting to a target test device (such as a phone) or an emulator, run the test script by clicking the corresponding button in DevEco Studio or via the CLI. For details, see [Running Test Scripts in DevEco Studio](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/unittest-guidelines#running-test-scripts-in-deveco-studio) and [Running Test Scripts in the CLI](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/unittest-guidelines#running-test-scripts-in-the-cli).

#### Implementation Result

The result of implementing automated testing is shown in the following figure:

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/45/v3/djyplpfTRxCK20lOyG602Q/en-us_image_0000002823964005.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130733Z&HW-CC-Expire=31536000000&HW-CC-Sign=793C3787B7DC23161386051570448BB4E5B695424577B306ACC395D1AA7A903A)

#### FAQs

#### How to Handle Custom Types That assertInstanceOf Cannot Verify?

**Symptom**

When [assertInstanceOf()](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/unittest-guidelines#assertion) is used to verify a custom data type, the error message "Error in getFirstGridData, [object Object] is [object Object]not ItemData" is displayed during script execution.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5c/v3/yvjAiso0QRSYjCMTwzaGdQ/en-us_image_0000002795404012.png?HW-CC-KV=V1&HW-CC-Date=20261205T130733Z&HW-CC-Expire=31536000000&HW-CC-Sign=82A9449737DF4595D385F7774805DBD3555BC3A635AAB6035B545AD66B2AF53E)

**Possible Causes**

When [assertInstanceOf()](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/unittest-guidelines#assertion) is used for type assertion, it converts objects to strings for comparison. The custom data type is converted to **[object Object]**, causing a mismatch with the expected type.

**Solution**

Perform an **instanceof** type check within [expect()](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/unittest-guidelines#basic-process) and use [assertTrue()](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/unittest-guidelines#assertion) for verification. The modified sample code is as follows:

```
expect(firstGridData[0] instanceof ItemData).assertTrue();
```

#### How to Fix inputText Failures for Letters or Special Characters During UI Testing?

**Symptom**

When [inputText()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-uitest#inputtext9) is used to input text to the **TextInput** component, only digits can be input; letters and special characters cannot be input.

**Possible Causes**

The input box type is **InputType.Number**. The numeric input mode allows only digits (0-9).

**Solution**

Modify the [input box type](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-common-components-text-input#setting-the-input-box-type) to **InputType.USER_NAME**, or to another appropriate type based on your service requirements, before conducting the test.

#### How to Resolve Unresponsive First Interactions with Components During UI Testing?

**Symptom**

When [swipe()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-uitest#swipe9) is used on the **Swiper** component, the first swipe fails to take effect, but subsequent swipes work as expected.

**Possible Causes**

The relevant component has not finished loading when the UI operation API is called.

**Solution**

Use [waitForComponent()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-uitest#waitforcomponent9) to wait for the component to finish loading before performing the UI operation.

#### Summary

The automated testing framework is a core element in building an efficient, stable, maintainable, and scalable testing system. Using this framework for app testing allows test cases to execute automatically without manual intervention, helping to reduce testing effort. When a test case fails, DevEco Studio enables you to quickly identify and pinpoint issues in the automated tests, helping reduce defects in your app before release.

This topic explains how to implement automated testing by using the basic process and assertion capabilities of the unit testing framework, along with the **UiTest** APIs of the UI testing framework.

If you need to perform performance tests on app logic, see [PerfTest User Guide](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/perftest-guideline).

#### Sample Code

- [Implementing Unit Tests and UI Tests Based on the Automated Testing Framework](https://gitcode.com/HarmonyOS_Samples/ArkTSComponentsTest)
