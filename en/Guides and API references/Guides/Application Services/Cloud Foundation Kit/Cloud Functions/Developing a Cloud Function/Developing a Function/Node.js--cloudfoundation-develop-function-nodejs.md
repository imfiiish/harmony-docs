---
title: "Node.js"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/cloudfoundation-develop-function-nodejs
fileName: cloudfoundation-develop-function-nodejs
lang: en
section: "Guides and API references > Guides > Application Services > Cloud Foundation Kit > Cloud Functions > Developing a Cloud Function > Developing a Function"
updated: "2026-12-02 11:49:37"
---
# Node.js

#### Constraints

This feature supports phones and tablets by default. Starting from version 5.1.0(18), support for wearables is added. From version 5.1.1(19), TVs are also supported. From version 6.1.0(23), PCs/2-in-1 devices are supported as well.

#### Entry Point Method

Define an entry point method as follows:

```
module.exports.myHandler = function(event, context, callback, logger)
```

- **myHandler**: entry point method name.
- **event**: JSON event object passed by the caller. For details, please refer to [event Object](https://developer.huawei.com/consumer/en/doc/AppGallery-connect-Guides/agc-cloudfunction-trigger-event-0000001620581529).
- **context**: function context, which encapsulates the log API, callback API, environment variable **env**, and more.
- **callback**: event handling result.
- **logger**: API for recording logs.

**callback(object)** must be called explicitly to send the event handling result (any object that is compatible with **JSON.stringify**) to AppGallery Connect, which will then convert the result into a JSON string and send it back to the caller. The function finishes execution after the callback has completed.

For complete sample code of a cloud function (Node.js 20.x), please refer to [Sample Function](#sample-function).

#### Recording Logs

You can call the **logger** API in your code to record logs. The API has been globally defined in the backend using **global.logger**. Currently, the following levels are supported:

- logger.debug()
- logger.error()
- logger.warn()
- logger.info()

#### Obtaining Environment Variables

You can use **context.env.key** in the code to access environment variables. The following is an example of obtaining the environment variable **env1**:

```
let env1 = context.env.env1;
```

If the environment variable is not set, **undefined** is returned.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f0/v3/aqllLzw1TbOdjlCEmRn-Zg/en-us_image_0000002800270268.png?HW-CC-KV=V1&HW-CC-Date=20261205T130457Z&HW-CC-Expire=31536000000&HW-CC-Sign=D37529E045A76060304A5B346F876721C2764C329F1DE68509DC9CF9DF79EF40)

#### Troubleshooting

You can define your function code to capture an exception, encapsulate the captured exception into an **error** object, and send the **error** object to the caller. The exception captured by the system during function execution is also encapsulated into an **error** object and then sent back to the caller. The **error** object is defined as follows:

```
let error = {
    code: xxxxxx,
    message: "xxxxxxxx"
};
```

In the preceding information, **code** indicates the result code and **message** indicates the result code description.

The sample code is as follows:

```
try {
    logger.info(JSON.stringify(event));
    let result = { message: "success" };
    callback(result);
} catch (err) {
    let error = {
        code: 400,
        message: err.message
    };
    callback(error);
}
```

#### Sample Function

The following is a sample function:

The return value type of the **myHandler()** entry point method in the sample code is for reference only. You can define it as needed.

```
let myHandler = function (event, context, callback, logger) {

    let env1 = context.env.env1;
    logger.info("Test info log");
    logger.warn("Test warn log");
    logger.debug("Test debug log");
    logger.error("Test error log");

    logger.info("--------Start-------");
    try {
        let startTime = new Date().getTime();
        let endTime = startTime;
        let interval = 0;
        startTime = process.uptime() * 1000;

        logger.info("request: " + JSON.stringify(event.request));
        logger.info("env1: " + env1);

        endTime = process.uptime() * 1000;
        interval = endTime - startTime;
        logger.info("intervalTime: " + interval);
        logger.info("--------Finished-------");

        let res = new context.HTTPResponse(context.env, {
            "res-type": "context.env",
            "faas-content-type": "json"
        }, "application/json", "200");
        res.body = { "intervalTime": interval };
        callback(res);
    } catch (error) {
        logger.error("--------Error-------");
        logger.error("error: " + error);
        callback(error);
    }
};

module.exports.myHandler = myHandler;
```

#### Preparing Your Function Deployment Package

The Node.js deployment package you upload must use the following structure. The code file (**handler.js** in this example) of the handler must be in the root directory of the ZIP package, and the dependencies must be placed in the **node_modules** directory.

```
my-function.zip
  |---- handler.js
  |---- node_modules
    |----async
    |----async-listener
```

You can run commands of the npm tool to install and manage dependencies. For example, run the **npm install xxx** command (no restriction on the execution path) to automatically install dependency **xxx** to the **node_modules** folder in the root directory.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ef/v3/xEMjgmPTTLWy-UjrpUCvHA/en-us_image_0000002800110336.png?HW-CC-KV=V1&HW-CC-Date=20261205T130457Z&HW-CC-Expire=31536000000&HW-CC-Sign=FF7CA8B7E292561D8B1A305D7A41C6F533AAA5AA02A16BC1D2962B839BFBB7C6)
