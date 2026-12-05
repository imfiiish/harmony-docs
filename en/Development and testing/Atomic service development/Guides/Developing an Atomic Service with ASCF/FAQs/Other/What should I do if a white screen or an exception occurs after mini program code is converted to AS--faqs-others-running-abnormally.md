---
title: "What should I do if a white screen or an exception occurs after mini program code is converted to ASCF code?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-atomic-service/faqs-others-running-abnormally
fileName: faqs-others-running-abnormally
lang: en
section: "Development and testing > Atomic service development > Guides > Developing an Atomic Service with ASCF > FAQs > Other"
updated: "2026-11-19 02:50:14"
---
# What should I do if a white screen or an exception occurs after mini program code is converted to ASCF code?

**Symptom**

An exception or a white screen occurs after mini program code is converted to ASCF code or when ASCF APIs are called through a third-party framework.

**Possible causes**

Some APIs available in mini programs are not supported by ASCF. Calling these unsupported APIs can lead to runtime errors.

**Solution**

- Solution 1: Adapt the APIs to those supported by ASCF or temporarily comment out the logic based on the **transform.log** file or the positions indicated by TODO comments in the code.
- Solution 2: Use HiLog to view error logs and in the **app.js** file, mock the unsupported APIs with simple functions at the top of the file to avoid runtime errors. You can implement the mock operation based on service scenarios and requirements. Then, unmock the APIs after they are supported by ASCF.
  - To quickly view error logs using HiLog:
    1. Run the project.
    2. Click **Log** at the bottom of DevEco Studio.
      ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/38/v3/780Fi4QjRYWLy3PQxZ-2bA/en-us_image_0000002818315067.png?HW-CC-KV=V1&HW-CC-Date=20261205T130651Z&HW-CC-Expire=31536000000&HW-CC-Sign=E3BC9E88AA5DE9F037C6F5AEB77B4CC4DC1CFCF45A4F76DE5791BD1B4305C0A5)
    3. Type **JSVM** in the search box and check the code based on the error information. For example, check **height** based on the error information "Cannot read properties of undefined (reading 'height')".
      ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/18/v3/HhLFgu6eTXSl52obWGp-ZA/en-us_image_0000002789195666.png?HW-CC-KV=V1&HW-CC-Date=20261205T130651Z&HW-CC-Expire=31536000000&HW-CC-Sign=90ECCDCC12EBB408DE21B554065AC0D8287EF0BEAD2738BEF0721566C4A4A153)
  - The sample code for mock is as follows:
    ```
    const __wxConfig = {};
    const mockFn =
      (name, def = {}) =>
      () => {
        console.warn(`mocking has.${name}`);
        return def;
      };
    has.createAnimation = mockFn('createAnimation');
    has.nextTick = (fn) => setTimeout(fn, 0);
    has.openPrivacyContract = mockFn('openPrivacyContract');
    has.onNeedPrivacyAuthorization = mockFn('onNeedPrivacyAuthorization');
    has.setClipboardData = mockFn('setClipboardData');
    has.stopBeaconDiscovery = mockFn('stopBeaconDiscovery');
    has.onBeaconServiceChange = mockFn('onBeaconServiceChange');
    has.startBeaconDiscovery = mockFn('startBeaconDiscovery');
    has.onBeaconUpdate = mockFn('onBeaconUpdate');
    has.getUserProfile = mockFn('getUserProfile');
    has.navigateToMiniProgram = mockFn('navigateToMiniProgram', (opts) =>
      has.navigateToAtomicService(opts)
    );
    has.getUpdateManager = mockFn('getUpdateManager', () => ({
      onUpdateReady() {},
    }));
    has.getMenuButtonBoundingClientRect = mockFn(
      'getMenuButtonBoundingClientRect',() => ({
        width: 273,
        height: 122,
        top: 155,
        right: 1229,
        bottom: 277,
        left: 956,
        dpi: 540,
      })
    );
    has.getBackgroundAudioManager = mockFn('getBackgroundAudioManager', () => ({
      paused: true,
      currentTime: 0,
      onPlay() {},
      onStop() {},
      onPause() {},
      onTimeUpdate() {},
      stop() {},
      onEnded() {},
      onError() {},
      onNext() {},
      onPrev() {},
      play() {},
      pause() {},
      stop() {},
    }));
    has.hideToast = mockFn('hideToast');
    has.getUserInfo = mockFn('getUserInfo', (opts) => opts?.success?.({}));
    has.getAccountInfoSync = mockFn('getAccountInfoSync', () => ({
      miniProgram: { appId: 'xx' },
    }));
    ```
