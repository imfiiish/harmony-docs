---
title: "Testing a Function"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/cloudfoundation-test-function
fileName: cloudfoundation-test-function
lang: en
section: "Guides and API references > Guides > Application Services > Cloud Foundation Kit > Cloud Functions > Developing a Cloud Function"
updated: "2026-12-02 11:49:34"
---
# Testing a Function

This section uses the latest function version as an example to describe the test method. To test a released function version, go to the **Function code** tab page on the details page of the function version and test the function version based on method 2.

You can test the created function in AppGallery Connect to check whether the function code can run properly. Go to the test page in either of the following ways:

- Method 1: In the function list, click **Test** in the **Operation** column of a function, and test the function on the **Test function** page displayed on the right.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/09/v3/Lo3IbQRDQvKKr85WdwXvFw/en-us_image_0000002800270278.png?HW-CC-KV=V1&HW-CC-Date=20261205T130457Z&HW-CC-Expire=31536000000&HW-CC-Sign=A67F082A4BD4B1F5C4389A175BE0EF70B69CDA401DD6E904AA8B0E207F117A14)
- Method 2:
  1. In the function list, click the name of a function to go to the function details page.
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/21/v3/7u1eWv27SGOaBj2uXagktA/en-us_image_0000002800110346.png?HW-CC-KV=V1&HW-CC-Date=20261205T130457Z&HW-CC-Expire=31536000000&HW-CC-Sign=E3A0907C1AE8D2D3809733F06BB849196943D11D432DEEB11E234081FAFD021E)
  2. Click the **Function code** tab and click **Test**.
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d0/v3/3IWEBxI2Q0Gh7SM5xg8GFQ/en-us_image_0000002828550241.png?HW-CC-KV=V1&HW-CC-Date=20261205T130457Z&HW-CC-Expire=31536000000&HW-CC-Sign=8135D6D766A7FB4ADDDD7D5CA973B14344A269E1ACCFF5DF21C9C094994279DC)
  3. On the **Test function** page displayed on the right, test the function using the default test event, a new test event, or a saved test event.
    - Using the default test event: Click **Test** to test the function.
      ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ed/v3/gC4yGgRFS2Gmk7DjsZ29nA/en-us_image_0000002828670171.png?HW-CC-KV=V1&HW-CC-Date=20261205T130457Z&HW-CC-Expire=31536000000&HW-CC-Sign=CF0DA802B47FE4A889C3BDBCDBAD859AB360EEA3B5B252664FBD3DEFF39B5B1F)
    - Creating a new test event: To set the request body for calling the function, you can perform the following operations to set test parameters and save the configuration as a test event for future use:
      1. Enter JSON-format event parameters in the **Event** text box and click **Save**. In the **Information** dialog box displayed, enter an event name and click **OK**.
        The JSON object entered in the **Event** text box corresponds to the event format of the trigger and will be transparently transmitted to the function.
        ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a3/v3/_TA03Pb5R2ue9QuLNKJwqw/en-us_image_0000002800270280.png?HW-CC-KV=V1&HW-CC-Date=20261205T130457Z&HW-CC-Expire=31536000000&HW-CC-Sign=CACE54930DAC418D4ADB8433678EAFC07673DC2EAF45F094A5D344AEFBF53FE5)
      2. Click **Test**. The function will process the event and return the test result.
    - Using a saved test event
      1. On the **Test function** page, click ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ed/v3/BQAVomJVQOOAJbafQaW6Tw/en-us_image_0000002800110348.png?HW-CC-KV=V1&HW-CC-Date=20261205T130457Z&HW-CC-Expire=31536000000&HW-CC-Sign=38B905672E882F48496F47A1EA54A3125F2BFA652B3748BD382E63CBB12B2D92) to expand the list of saved test events, click **Load** on the right of a saved event, and click **Test**. The function will process the event and return the test result.
        ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f0/v3/NiVyR1PuT3SCkU91LehrwQ/en-us_image_0000002828550243.png?HW-CC-KV=V1&HW-CC-Date=20261205T130457Z&HW-CC-Expire=31536000000&HW-CC-Sign=A59C2C08EB7B88B242030630302F76B7D43DC075367B487B0D6589BA19EB851D)
      2. (Optional) Click **Delete** on the right of a saved event to delete it as needed.
        ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ee/v3/aiWyPrk_RvGcvpwLdlTNjg/en-us_image_0000002828670173.png?HW-CC-KV=V1&HW-CC-Date=20261205T130457Z&HW-CC-Expire=31536000000&HW-CC-Sign=2B5C74C595F2019481DFC56645729BD749A55E824BEEC52A36D40810D762BD81)
  4. Check the test result.
    - **Result**: displays the response result obtained after the test.
      ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9b/v3/VLXAiZ6WRl-pgYBHA9BGog/en-us_image_0000002800270282.png?HW-CC-KV=V1&HW-CC-Date=20261205T130457Z&HW-CC-Expire=31536000000&HW-CC-Sign=481A14A3D833B93D4D6DC455EC76332AFCB374AA6571A044BD26A2A3DD3B6DD3)
    - **Run logs**: displays logs generated by the logger API during function running. Logs of the DEBUG level or higher are supported. (The following is just an example.)
      ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7c/v3/e9xUVxb5SNOcylVzjbv_BQ/en-us_image_0000002800110350.png?HW-CC-KV=V1&HW-CC-Date=20261205T130457Z&HW-CC-Expire=31536000000&HW-CC-Sign=EF22112F23D21508433166960837FCE4E97E6A6357E01532CF62F8EF2A458A40)
    - **Summary**: displays information about the test request.
      - Request ID: ID of the test request, which is displayed as X-Trace-ID in background logs.
      - Duration: E2E duration for function execution.
      - Version: version of the tested function.
      ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ce/v3/Q6W292vPQfe2R4-hwPSyjg/en-us_image_0000002828550245.png?HW-CC-KV=V1&HW-CC-Date=20261205T130457Z&HW-CC-Expire=31536000000&HW-CC-Sign=DED0267EDCBAA4DCE5FA4F6724717D52200966656FBD6518C7034268733830E1)
  5. To modify entry point file code of a function whose **Code input type** is **Edit code inline** during the test, directly modify the code in the code editor on the **Function code** tab page and then click **Submit** at the bottom of the page. After the function is updated successfully, you can click **Test** to test the modified code.
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/54/v3/GdwETk91SIK8HlcG-VlSBA/en-us_image_0000002828670175.png?HW-CC-KV=V1&HW-CC-Date=20261205T130457Z&HW-CC-Expire=31536000000&HW-CC-Sign=32961A19DE347460CC645FAA7333B1F9676339A97EDB3B43C292F2DD40BE9A9E)
    To modify the code file of a function whose **Code input type** is **.zip file** during the test, you can modify the local code file, package the modified file, click ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/49/v3/7KisPTCaRdSuhu_Q_b8QgA/en-us_image_0000002800270284.png?HW-CC-KV=V1&HW-CC-Date=20261205T130457Z&HW-CC-Expire=31536000000&HW-CC-Sign=DB24DDD4AFC89C2B087F21A42CBDF8E9C8C4FDD8254206DC8D87DD2AC30B1D25) to upload the packaged file, and click **Submit** at the bottom of the page. After the function is updated successfully, you can click **Test** to test the modified code.
    If a large amount of code is modified and the function memory setting needs to be changed, you can select a value from the **Memory (MB)** drop-down list box, and then upload the function deployment package.
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/74/v3/J0lvMkvpTw-KbnyQHj1kLw/en-us_image_0000002800110352.png?HW-CC-KV=V1&HW-CC-Date=20261205T130457Z&HW-CC-Expire=31536000000&HW-CC-Sign=7F3C611864092D304655C5B00BE76A5598F8306F89391DDB7419EAC1D68D0AA6)
  6. After the function is tested successfully, click **Export** on the **Function code** tab page to export the function deployment package. The exported package is named in Function name_Function version.zip format. You can view the function structure and file content in the package.
