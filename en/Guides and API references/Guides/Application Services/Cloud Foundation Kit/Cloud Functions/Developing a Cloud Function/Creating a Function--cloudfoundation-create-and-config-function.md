---
title: "Creating a Function"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/cloudfoundation-create-and-config-function
fileName: cloudfoundation-create-and-config-function
lang: en
section: "Guides and API references > Guides > Application Services > Cloud Foundation Kit > Cloud Functions > Developing a Cloud Function"
updated: "2026-12-02 11:49:30"
---
# Creating a Function

#### Creating a Function

After enabling the Cloud Functions service, you need to create a function in AppGallery Connect and add code to execute the function.

1. Sign in to [AppGallery Connect](https://developer.huawei.com/consumer/en/service/josp/agc/index.html) and click **Development and services**.
2. Click the project for which you want to create a cloud function.
3. Go to **Serverless** > **Cloud Functions**.
4. Click **New** on the **Functions** tab page.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/35/v3/szeL8nrrR_ilKRnm9_8oIg/en-us_image_0000002828550231.png?HW-CC-KV=V1&HW-CC-Date=20261205T130457Z&HW-CC-Expire=31536000000&HW-CC-Sign=5B2246A449080D62EF2A13A8F1466F26C51967E951AC94A1C70F2CC446865A4A)
5. On the **Create Function** page displayed on the right, set relevant parameters in the **Function configuration** > **Trigger** > **Function Code** > **Layer configuration** sequence as prompted.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2e/v3/QEDZUOjYS7WGfDq2HHYMCw/en-us_image_0000002828670161.png?HW-CC-KV=V1&HW-CC-Date=20261205T130457Z&HW-CC-Expire=31536000000&HW-CC-Sign=CFDE96A11AB204FD5A911F730B16C9864C770FE0CF115CCBF6F3E4E1F0146922)

#### Configuring a Function

1. On the **Function configuration** page, set **Function name**, **Trigger mode**, **Timeout interval**, and other function parameters.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/be/v3/51nwDjQ6QE2UuaOqnCplog/en-us_image_0000002800270270.png?HW-CC-KV=V1&HW-CC-Date=20261205T130457Z&HW-CC-Expire=31536000000&HW-CC-Sign=2BE5153D382215AD4DBB9DEC97B47CC5FD8072540D8D94F2141EE0363BCB4A4D)
  | Parameter | **Description** |
  | --- | --- |
  | Function name | Name of a function. |
  | Description | Description of a function. |
  | Trigger mode | Mode for triggering a function. Set this parameter to **Event**. This value indicates that the function will be called by a trigger. |
  | Timeout interval (s) | Maximum timeout interval for running a function, in seconds. If a function times out, it is considered to have failed by default. The value ranges from 1 to 1800. The value varies according to the call mode. - In synchronous call mode, the maximum value is **55** seconds. - In asynchronous call mode, the maximum value is **1800** seconds. |
  | Instance concurrency | Maximum number of concurrent function requests. The value ranges from 1 to 10000. |
  | Environment variables | Environment variables in key-value pairs. You can pass environment variables to the runtime environment of a function, allowing it to read and use them during execution. |
2. (Optional) Add environment variables in **Form** or **JSON** format as required. After adding environment variables, you can click **Export in JSON** to export an environment variable file in **Function name.json** format for future use.
  - The key of an environment variable must be unique, and **PROJECT_CREDENTIAL** and **AGC_** are system-level environment variables. Do not add environment variables that use **PROJECT_CREDENTIAL** or **AGC_** as the name or as a prefix.
  - A maximum of 1000 environment variables are allowed.
  - Form
    Click **Add** and enter the corresponding key and value. As shown in the figure below, **env1** and **test** indicate the key and value of the environment variable, respectively. You can click ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/63/v3/Koy1dlsMQmeGhWCn6WMxpQ/en-us_image_0000002800110338.png?HW-CC-KV=V1&HW-CC-Date=20261205T130457Z&HW-CC-Expire=31536000000&HW-CC-Sign=B2D1E092F5D9DF7F55231922768B774C092A012B55A4DBA0C40DB92A31EFF66C) to delete the environment variable.
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ae/v3/UIzPN0H1T1ewLE2N5LQhZA/en-us_image_0000002828550233.png?HW-CC-KV=V1&HW-CC-Date=20261205T130457Z&HW-CC-Expire=31536000000&HW-CC-Sign=5977FB5CB9115E93A0B7B1A32C0D96DC1C235EF441FAADCE937AE25EF1BC073E)
  - JSON
    Click **JSON** and enter environment variables in JSON key-value pairs in the text box. If many environment variables are added, you can click **format** to format and sort the environment variables for easy review.
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/42/v3/COzrnZYEQlS3qZtIiK-foA/en-us_image_0000002828670163.png?HW-CC-KV=V1&HW-CC-Date=20261205T130457Z&HW-CC-Expire=31536000000&HW-CC-Sign=757DCE64B39D57108E9A6C9D6E2D2B93F71D6C5BE19C70B4318C0ADABF4E6A54)
3. Click **Next**.

#### Configuring a Trigger

On the **Trigger** page, configure a trigger based on the function triggering scenario. In this scenario, an HTTP trigger is added. Retain the default values for **Trigger type** and **Method**, set **Authentication Type** and **Url Decode**, and click **Next**.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6c/v3/c8x6tGeXSb-X5ayhSM3ttw/en-us_image_0000002800270272.png?HW-CC-KV=V1&HW-CC-Date=20261205T130457Z&HW-CC-Expire=31536000000&HW-CC-Sign=6ECF43DD0EC94C7EC497724031153E4B859A7ABB57A66FEEA75E0E4573E97467)

| Parameter | Description |
| --- | --- |
| Trigger type | Type of the trigger. Set this parameter to **HTTP trigger**. |
| Method | Request method. Set this parameter to **POST**, which is currently the only supported method for HTTP triggers. |
| Authentication Type | Authentication type of the HTTP trigger to be added. - **API client authentication (applicable to clients)**: device-side gateway authentication, applicable only to function calls from the app client (that is, from a local app or project). - **API client authentication (applicable to Server)**: cloud-side gateway authentication, applicable only to function calls from the app server (that is, from Cloud Functions). |
| Url Decode | Indicates whether to use **URLDecoder** to decode the body of an HTTP-based function trigger request whose **contentType** is **application/x-www-form-urlencoded** before passing the body to the function. |

#### Configuring Function Code

On the **Function Code** page, set **Runtime**, **Memory**, **Code input type**, and other parameters, and click **Next**.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/30/v3/5J-BqulkTByBKTFGp7fVLw/en-us_image_0000002800110340.png?HW-CC-KV=V1&HW-CC-Date=20261205T130457Z&HW-CC-Expire=31536000000&HW-CC-Sign=D9843D59257C6A793B63FD8F4C39522794DE9C1FB223B4760A7FA7495F29174F)

| Parameter | **Description** |
| --- | --- |
| Runtime | Function container runtime environment. Select **nodejs 20.x** or **latest**, where **latest** indicates the latest version. |
| Memory (MB) | Size of the memory occupied by the function container, in MB. The options are **500**, **1000**, **2000**, and **4000**. |
| Code input type | The value can be **Edit code inline** (default) or **.zip file**. If you select **.zip file** for **Code input type** when creating a function, edit an entry point method file by referring to [Entry Point Method](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/cloudfoundation-develop-function-nodejs#entry-point-method). |
| Function entry | The value is in Entry point file name.Entry point method name format, for example, **handler.myHandler**. In this example, **handler** is the name of the entry point file and **myHandler** is the name of the entry point method. In the Node.js runtime environment, the entry point file must be stored in the root directory of the function deployment package. For details, please refer to [Preparing Your Function Deployment Package](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/cloudfoundation-develop-function-nodejs#preparing-your-function-deployment-package). |
| Code file | Code file that can be edited online or function deployment package to be uploaded. - If **Code input type** is set to **Edit code inline**, the **Create Function** page provides a web-based IDE, allowing you to edit function code online. The following will describe how to use a web-based IDE. - If **Code input type** is set to **.zip file**, click ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/81/v3/C_mOIi-JRI2MNXtW-9SfIQ/en-us_image_0000002828550235.png?HW-CC-KV=V1&HW-CC-Date=20261205T130457Z&HW-CC-Expire=31536000000&HW-CC-Sign=398F608A611C2892BC8F3B1E1DD45A6132468903F6BCEC5AAACFB2DB57D092E4) to upload a function deployment package or directly drag a ZIP file to the dotted box. |

**Web-based IDE**

If **Code input type** is set to **Edit code inline**, the **Create Function** page provides a web-based IDE, allowing you to edit function code online.

If you update function code or configurations when a function instance is running, the Cloud Functions background will carry out a rolling update of the function instance. Wait for about 10 to 20 seconds.

The web-based IDE contains the directory tree, code editor, and maximize icon. After the editing is complete, AppGallery Connect will generate a deployment package and upload it.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ae/v3/ONelh5aATCaySGuBtwiLzg/en-us_image_0000002828670165.png?HW-CC-KV=V1&HW-CC-Date=20261205T130457Z&HW-CC-Expire=31536000000&HW-CC-Sign=E107B6BFDF639E5F1BB0B3DB0E7666C5FC0E8799BC94FA2A63FC4A4137A2DD59)

| Component | Description |
| --- | --- |
| Directory tree | Supports the following capabilities: - Adding a folder: Select a file or folder and click ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4d/v3/hX9jCX6zRDKSPF7fWTGV_g/en-us_image_0000002800270274.png?HW-CC-KV=V1&HW-CC-Date=20261205T130457Z&HW-CC-Expire=31536000000&HW-CC-Sign=0937F7C63DB0575CE0CD2C3F5C93210E1A79CED4950C6637EF3A58D80BB799A3) in the upper right corner. If a folder is selected, a subfolder will be added. If a file is selected, a same-level folder will be added. - Adding a file: Select a file or folder and click ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b1/v3/-jibbAwISuu448a7-CViQw/en-us_image_0000002800110342.png?HW-CC-KV=V1&HW-CC-Date=20261205T130457Z&HW-CC-Expire=31536000000&HW-CC-Sign=1410D2BF7395A10D1F3BCCAD0D3791FBE8685FAD0128BAE01432EB5B2761E089) in the upper right corner. If a folder is selected, a file will be added. If a file is selected, a same-level file will be added. - Deleting a file or folder: Select a file or folder and click ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/92/v3/o2Rdvle2TYitaR0-X-IAhw/en-us_image_0000002828550237.png?HW-CC-KV=V1&HW-CC-Date=20261205T130457Z&HW-CC-Expire=31536000000&HW-CC-Sign=DEC68216B4D0D1BC54E711E5E826342E11A6892F1023018B29AA4B6483D775A0) on the right to delete it. The root directory cannot be deleted. - Renaming a file or folder: Double-click a file or folder, enter a new name, and press **Enter**. The name can contain only letters, digits, underscores (_), and hyphens (-). |
| Editor | Provides the following capabilities: - Syntax highlighting: highlights code based on the syntax of Node.js. - Syntax verification: displays error messages when a syntax error is found. - Code suggestion: automatically displays suggested code during coding. - Code autocomplete: autocompletes with suggested code. - Formatting: formats the code using **Ctrl+Shift+B**. - Shortcut keys: for example, **Ctrl+V**, **Ctrl+C**, **Ctrl+Z**, **Ctrl+X**, **Ctrl+F**, and **Ctrl+/**. |
| Maximize icon | You can click the maximize icon ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/15/v3/U5W2U9tnQP2PvKC1_1RwlQ/en-us_image_0000002828670167.png?HW-CC-KV=V1&HW-CC-Date=20261205T130457Z&HW-CC-Expire=31536000000&HW-CC-Sign=948BA445C0B798E907723F0B90DC1D61CB809BA8D464E81E98A54867C76A52D5) to enlarge the online editing area. To restore it, click ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/55/v3/EA3IED-YQRS-qkArrs8Jxw/en-us_image_0000002800270276.png?HW-CC-KV=V1&HW-CC-Date=20261205T130457Z&HW-CC-Expire=31536000000&HW-CC-Sign=ABF36D13D5E1090ED050860712FCED0D4E2BC5A4844A5912FDCC773D4C3869A6) or press **Esc**. |

#### Configuring a Layer

Layers allow you to publish and deploy common dependency libraries. By extracting the common libraries and dependencies that your function needs into a layer, you can bind this layer to your function and use the libraries within the function without including them in the function's code package. This can reduce the size of the function's code package, shorten deployment time, and avoid potential errors that may occur during dependency installation and packaging due to the use of the function code. For details about layer management, please refer to [Managing Layers](https://developer.huawei.com/consumer/en/doc/AppGallery-connect-Guides/agc-cloud-function-layer-0000001517762624).

If no layer has been created, skip the following steps and click **Create** at the bottom of the page to complete function definition. After creating a layer, you can configure the layer and bind it to the function on the function details page. If you have created a layer before creating a function, perform the following steps:

1. On the **Layer configuration** page, click **Bind layer**.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a6/v3/IhseBqfVRxyaMW8mnbunkg/en-us_image_0000002800110344.png?HW-CC-KV=V1&HW-CC-Date=20261205T130457Z&HW-CC-Expire=31536000000&HW-CC-Sign=2C31E4E24F85736E119361D583B429E25D51A89794CA86270098B7632564AC1D)
2. On the **Bind layer** page, set **Layer name** and **Version**, and click **OK**. Note that other parameters, such as **Layer scope**, will be automatically filled. A function can be bound to a maximum of five layers.
  When selecting a layer, the compatible runtime environment of the layer must match the function runtime environment. The system will automatically filter layers. If no layer is available, [create a layer](https://developer.huawei.com/consumer/en/doc/AppGallery-connect-Guides/agc-cloud-function-layer-0000001517762624#section11358162018572) with a runtime environment same as the function runtime environment and then bind it to the function.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6b/v3/HALMtIl8RpmpjMsl3UiV-Q/en-us_image_0000002828550239.png?HW-CC-KV=V1&HW-CC-Date=20261205T130457Z&HW-CC-Expire=31536000000&HW-CC-Sign=351BB4156D24CA1E1AC91C86E48632006EEFC681ADCD48ECDBA574955925116F)
  | Parameter | Description |
  | --- | --- |
  | Layer name | Name of a layer. If a layer with the specified name already exists, a new version will be automatically added to the existing layer. |
  | Version | Version of a layer. If a layer has multiple versions, select a version to bind to the function. |
  | Layer scope | Sharing scope of a layer. - Sharing Within Project - Sharing Within team |
  | Compatible runtime | Runtime environment used by the layer. Select **nodejs**. |
  | Layer description | Description of a layer, which can contain up to 1024 characters. |
3. View the bound layer on the **Layer configuration** page. To unbind a layer from the function, click **Unbind** in the **Action** column of the layer.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/be/v3/hqRmF4sTSjOJwnxZtCRA5w/en-us_image_0000002828670169.png?HW-CC-KV=V1&HW-CC-Date=20261205T130457Z&HW-CC-Expire=31536000000&HW-CC-Sign=3B8E4651216A229F06C8C7511B1B196E1BDBA79C7BC1F2F92251E2188C8CBA57)
4. Click **Create** to submit the function definition. During function creation, you can click **Previous** to go back to the **Function Code**, **Trigger**, or **Function configuration** page and modify the information. After completing all configurations, click **Create**.

#### More You May Need to Know

After configuring a function, you can [modify its advanced settings](https://developer.huawei.com/consumer/en/doc/AppGallery-connect-Guides/modify-function-advanced-config-0000001734287937).
