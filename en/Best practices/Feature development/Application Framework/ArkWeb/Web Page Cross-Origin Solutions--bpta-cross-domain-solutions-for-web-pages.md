---
title: "Web Page Cross-Origin Solutions"
source: https://developer.huawei.com/consumer/en/doc/doccenter-feature-dev/bpta-cross-domain-solutions-for-web-pages
fileName: bpta-cross-domain-solutions-for-web-pages
lang: en
section: "Best practices > Feature development > Application Framework > ArkWeb"
updated: "2026-11-23 13:48:52"
---
# Web Page Cross-Origin Solutions

#### Overview

In web development, cross-origin resource sharing (CORS) is a security policy implemented by browsers to ensure user information security. It restricts resource interaction between web pages from different origins (with different protocols, domain names, or ports). For web apps that depend on multi-origin data interaction, an effective cross-origin solution is the key to ensuring normal service data transmission and interaction. It can reduce functionality blocking caused by cross-origin restrictions, prevent malicious websites from stealing user data or performing unauthorized operations through scripts, and improve app compatibility and user experience.

Based on actual apps, this topic describes the web page cross-origin solutions in the following scenarios:

- Cross-origin access to local resources: When a web page accesses local file system resources, cross-origin problems occur because the local file protocol is different from the web page protocol.
- Cross-origin request for remote resources: When a web page sends requests (such as API calling requests) to remote servers with different domain names, ports, or protocols, the requests are restricted due to different origins.
- Cookie setting for cross-origin requests: When identity credentials such as cookies need to be transferred during cross-origin requests, they cannot be carried or read due to browser security policy restrictions.
- Cross-origin access using custom protocols: When an app communicates with a local service or another app using a custom protocol (for example, app://), cross-origin interaction problems occur due to protocol differences.

#### Cross-Origin Access to Local Resources

#### When to Use

During web development and debugging, the local file system is often used to directly open HTML pages and access local resources such as scripts, styles, and images in the same directory. In this case, the browser determines that the request is cross-origin due to different protocols, which triggers security restrictions and causes resource loading failures.

The security restrictions of cross-origin access to local resources are as follows:

- AJAX (XMLHttpRequest/Fetch) cannot send requests to another local file, and a common CORS error occurs.
- If a file:// protocol page is embedded in another local file through <iframe>, the parent page cannot use JavaScript to read or operate the content inside the iframe.
- Web Workers may not be able to start from local files.
- Some HTML5 APIs, such as localStorage and sessionStorage, may be strictly restricted or even unavailable in some cases.
- In the CSS and JavaScript modules, using import, @import or <link rel="modulepreload"> to reference other local module files may fail.

The following walks you through how to solve the file protocol cross-origin problem that occurs when the WebView loads a local offline HTML5 package (which uses the **file://** protocol) and the offline HTML5 page initiates an HTTP request.

#### How to Implement

Use [setPathAllowingUniversalAccess()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-webview-webviewcontroller#setpathallowinguniversalaccess12) to set a path list, enabling access to local files via the file protocol. Once the path list is set, the file protocol can access only the resources in the list. In this case, the behavior of [fileAccess](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-basic-components-web-attributes#fileaccess) is overwritten by that of **setPathAllowingUniversalAccess()**.

#### How to Develop

The paths in the list set by [setPathAllowingUniversalAccess()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-webview-webviewcontroller#setpathallowinguniversalaccess12) should be in any of the following formats:

1. The app file directory is obtained through Context.filesDir(). The following are examples of its subdirectories:
  - /data/storage/el2/base/files/example
  - /data/storage/el2/base/haps/entry/files/example
2. The app resource directory is obtained through Context.resourceDir(). The following are examples of its subdirectories:
  - /data/storage/el1/bundle/entry/resources/resfile
  - /data/storage/el1/bundle/entry/resources/resfile/example

If a path is not in any of the preceding formats, the system throws error code 401 and determines that the path list fails to be set. If the path list is empty, the file protocol access scope complies with the rules set in [fileAccess](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-basic-components-web-attributes#fileaccess).

In this example, the local HTML5 page is stored in the **resfile** directory of the project. To solve the cross-origin HTTP request problem, you can call **setPathAllowingUniversalAccess()** to set the **resfile** directory and add the local HTML5 page and its referenced resource files to the path list that allows cross-origin access.

```
Web({ src: 'resource://resfile/LocalResource/dist/index.html', controller: this.controller })
  .onControllerAttached(() => {
    try {
      // Set the list of paths that allow cross-origin access
      this.controller.setPathAllowingUniversalAccess([
        this.uiContext.getHostContext()!.resourceDir + '/LocalResource',
      ])
    } catch (error) {
      Logger.error(`ErrorCode: ${(error as BusinessError).code}, Message: ${(error as BusinessError).message}`);
    }
  })
```

Before using **setPathAllowingUniversalAccess**, ensure that the path is trusted and isolated from user files.

#### Cross-Origin Requests for Remote Resources

#### When to Use

In a web app, when the front-end page sends a request to a remote server from a different origin to obtain data, the browser intercepts the response due to the same-origin policy, causing the request to fail. This scenario is common in the front-end and back-end separation architecture. For example, when the front-end app is deployed at **http://***a.com** and the back-end API is deployed at **http://***b.com** (with different domain names), or when a third-party service (such as **http://www.***thirdparty.com**) is called, remote cross-origin request problems are triggered.

#### How to Implement

To solve this problem, you can use the CORS mechanism or indirect proxy, which eliminates origin differences through server configuration or middle-layer forwarding.

- CORS: The server configures the response header to allow requests from a specific origin to access resources. Specifically, the server sets Access-Control-Allow-Origin to specify the allowed origins, Access-Control-Allow-Methods to specify the allowed request methods, and Access-Control-Allow-Headers to specify the allowed request headers so that the browser recognizes the validity of cross-origin requests. When a request is initiated in ArkWeb, no special configuration is required. You only need to correctly configure CORS on the server.
- Proxy request: In the WebView, set an interceptor to intercept cross-origin requests initiated by web pages and use RCP to send the requests to the target remote server. Since communication between RCP and remote server is not restricted by the browser, server responses can be received. However, cross-origin response headers still need to be configured to resolve cross-origin issues when results are sent back to the WebView.
  **Figure 1**Flowchart of the proxy request solution 
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/58/v3/8UeqTm2-TwGk2bwhYf5mcQ/en-us_image_0000002795404530.png?HW-CC-KV=V1&HW-CC-Date=20261205T130733Z&HW-CC-Expire=31536000000&HW-CC-Sign=06926C36246079692BF3774D1F46839C33C2B951D93350B9A56C035DACB233CC)

#### How to Develop

When accessing a remote server across origins, you are advised to configure cross-origin response headers, including key fields such as **Access-Control-Allow-Origin**, **Access-Control-Allow-Methods** and **Access-Control-Allow-Headers**, on the remote server. If this method is not applicable, you can configure proxy requests in the WebView and modify the response headers to ensure that the requests can be successfully sent. Select either of the two solutions.

Solution 1: CORS Configuration on the Server

Set **Access-Control-Allow-Origin**, **Access-Control-Allow-Methods** and **Access-Control-Allow-Headers** in the response header based on the actual development requirements. Note that when modifying **Access-Control-Allow-Origin** of the cross-origin header, you need to use the specific domain name and avoid using the wildcard (*).

```
appB.use(cors({
  origin: 'http://www.a.harmonyos:8080',
  methods: ['GET', 'POST', 'PUT', 'DELETE', 'OPTIONS'],
  allowedHeaders: ['Content-Type', 'Authorization'],
  credentials: true
}));
```

Solution 2: Proxy Request

1. You can use the onLoadIntercept(), onInterceptRequest(), and WebSchemeHandler.onRequestStart() methods to set a request interceptor in WebView. The following example describes how to implement the interception logic by using the WebSchemeHandler.onRequestStart() method.
  You can use the [setWebSchemeHandler()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-webview-webviewcontroller#setwebschemehandler12) method to configure an interceptor for the current **Web** component to intercept HTTP requests. After a request is intercepted, you can write the processing logic of the cross-origin request in the **onRequestStart()** callback of WebSchemeHandler. The callback must return **true** to notify the **Web** component that the request has been intercepted and the default request process does not need to be executed.
  ```
  Web({ src: 'http://www.a.harmonyos:8080/RemoteRequest/dist/index.html', controller: this.controller })
    .onControllerAttached(() => {
      try {
        // Using interceptor to intercept requests
        this.schemeHandler.onRequestStart((request: webview.WebSchemeHandlerRequest, resourceHandler: webview.WebResourceHandler) => {
          Logger.info('[schemeHandler] onRequestStart');
          if (request.getRequestUrl().includes('www.c.harmonyos')) {
            // Through proxy request server
            this.httpProxy.get(request.getRequestUrl(), resourceHandler, {
              mimeType: 'application/json',
              requestOrigin: 'http://www.a.harmonyos:8080'
            })
            return true;
          } else {
            return false;
          }
        })
  
        // Bind an interceptor to the HTTP protocol.
        this.controller.setWebSchemeHandler('http', this.schemeHandler);
      } catch (error) {
        Logger.error(`ErrorCode: ${(error as BusinessError).code}, Message: ${(error as BusinessError).message}`);
      }
    })
  ```
2. Use RCP as a proxy to implement cross-origin requests.
  ```
  export class HttpProxy {
    session?: rcp.Session;
  
    constructor(sessionConfiguration?: rcp.SessionConfiguration | undefined) {
      try {
        this.session = rcp.createSession(sessionConfiguration);
      } catch (error) {
        Logger.error(`ErrorCode: ${(error as BusinessError).code}, Message: ${(error as BusinessError).message}`);
      }
    }
  
    // ...
    public get(request: string, resourceHandler: webview.WebResourceHandler, options: HttpProxyOptions): void {
      try {
        this.session?.get(request).then((res) => {
          this.handleResponse(res, resourceHandler, options)
        }).catch((error: BusinessError) => {
          Logger.error(`ErrorCode: ${error.code}, Message: ${error.message}`);
        })
      } catch (error) {
        Logger.error(`ErrorCode: ${(error as BusinessError).code}, Message: ${(error as BusinessError).message}`);
      }
    }
  
    // ...
  }
  ```
3. Create a response header, and configure the cross-original response header to it. Add the new response header and the RCP request result to the resourceHandler of the interceptor to notify the Web component that the intercepted request has been completed.
  ```
  private handleResponse(res: rcp.Response, resourceHandler: webview.WebResourceHandler,
    options: HttpProxyOptions): void {
    let response = new webview.WebSchemeHandlerResponse();
    response.setStatus(200)
    response.setStatusText('OK')
    response.setMimeType(options.mimeType || 'application/json')
    response.setEncoding('utf-8')
    response.setNetErrorCode(WebNetErrorList.NET_OK)
    response.setHeaderByName('Access-Control-Allow-Origin', options.requestOrigin, true);
    response.setHeaderByName('Access-Control-Allow-Credentials', 'true', true);
    response.setHeaderByName('Access-Control-Allow-Methods', 'GET, POST, PUT, DELETE', true);
    response.setHeaderByName('Access-Control-Allow-Headers', 'Content-Type, Authorization', true);
    try {
      resourceHandler.didReceiveResponse(response);
      resourceHandler.didReceiveResponseBody(res.body);
      resourceHandler.didFinish();
    } catch (error) {
      Logger.error(`ErrorCode: ${(error as BusinessError).code}, Message: ${(error as BusinessError).message}`);
    }
  }
  ```

#### Cookie Setting for Cross-Origin Requests

#### When to Use

Due to security policies, the browser blocks the sending and receiving of cookies in cross-origin requests. For example, when a frontend request attempts to carry cookies from **www.***a.com** to **www.***b.com**, it gets blocked due to cross-origin restrictions, resulting in failure of cookie-based authentication. In ArkTS apps, cookie setting and transmission are also restricted in cross-origin requests.

#### How to Implement

The cookie setting for cross-origin requests should meet the requirements of both the frontend request configuration and the server response header, so that the security restrictions of the browser can be eliminated and cross-origin cookie transmission is allowed through explicit declaration.

- Frontend configuration: To send a cross-origin request, set credentials: 'include' (Fetch API) or withCredentials: true (XMLHttpRequest) to notify the browser that cookies are allowed.
- WebView configuration: Call the WebCookieManager.putAcceptCookieEnabled() API to allow cookies to be carried.
- Server configuration: The response header must contain Access-Control-Allow-Credentials: true to allow cookies to be carried in cross-origin requests. In addition, Access-Control-Allow-Origin cannot be a wildcard (*). You must specify specific frontend origins (for example, http://www.***a.com) to ensure controllable permissions.
- Cookie attribute: Set the cookie attribute to be carried based on service development requirements.

#### How to Develop

1. When the web frontend accesses the server, set withCredentials: true.
  ```
  const response = await axios.post('http://www.b.harmonyos:8080/api/getCookies', {}, {
    withCredentials: true
  });
  ```
2. In ArkWeb, use the related APIs of WebCookieManager to allow cookies to be carried, obtain cookies under domain name A, and set cookies to domain name B.
  ```
  webview.WebCookieManager.putAcceptCookieEnabled(true);
  webview.WebCookieManager.putAcceptThirdPartyCookieEnabled(true)
  let value = webview.WebCookieManager.fetchCookieSync('http://www.a.harmonyos');
  webview.WebCookieManager.configCookieSync('http://www.b.harmonyos',
    value + '; PATH=/; Max-Age=900000; HttpOnly; SameSite=Lax');
  ```
3. The server adds Access-Control-Allow-Credentials: true to the response header and sets Access-Control-Allow-Origin to a specific domain name (not a wildcard *).
  ```
  appB.use(cors({
    origin: 'http://www.a.harmonyos:8080',
    methods: ['GET', 'POST', 'PUT', 'DELETE', 'OPTIONS'],
    allowedHeaders: ['Content-Type', 'Authorization'],
    credentials: true
  }));
  ```

#### Cross-Origin Access Using Custom Protocols

#### When to Use

To avoid intercepting all requests, you can use a custom protocol to identify the requests that need to be forwarded. The following describes how to implement the cross-origin access by intercepting custom protocols (such as **app://**). The functionalities are as follows: Intercept custom protocol requests during page loading and replace them with local resource loading. Intercept the custom protocol requests initiated by the page button and invoke the system dialog box to display a message.

#### How to Implement

- Intercepting custom protocols and replacing them with local resource loading: Use WebSchemeHandler to intercept resources of custom protocols when the WebView loads page resources and return the obtained local resources.
- Intercepting custom protocols and invoking the system dialog box: Use WebSchemeHandler to intercept custom protocol APIs and invoke the system dialog box to display the message "Custom protocols have been intercepted."

#### How to Develop

1. Set an interceptor for the custom protocol app://.
  ```
  this.schemeHandler.onRequestStart((request: webview.WebSchemeHandlerRequest,
    resourceHandler: webview.WebResourceHandler) => {
  
    // ...
    return true;
  })
  
  // Bind an interceptor to the app protocol
  this.controller.setWebSchemeHandler('app', this.schemeHandler);
  ```
2. Intercept the custom protocol resources loaded by the WebView component, obtain the corresponding local resource file for replacement, and create a response header. Set the response header and obtained local resources to the resourceHandler of the interceptor.
  ```
  let pathArray = request.getRequestUrl().split('app://');
  let filePath = this.uiContext.getHostContext()!.resourceDir + '/CustomProtocol/dist/' +
  pathArray[pathArray.length-1];
  let file = fileIo.readTextSync(filePath);
  
  let response = new webview.WebSchemeHandlerResponse();
  response.setNetErrorCode(WebNetErrorList.NET_OK);
  response.setStatus(200);
  response.setStatusText('OK');
  response.setMimeType(getContentType(filePath));
  response.setEncoding('utf-8');
  
  // Convert to buffer type
  let buf = buffer.from(file)
  try {
    if (buf.length === 0) {
      resourceHandler.didFail(WebNetErrorList.ERR_FAILED);
    } else {
      resourceHandler.didReceiveResponse(response);
      resourceHandler.didReceiveResponseBody(buf.buffer);
      resourceHandler.didFinish();
    }
  } catch (error) {
    Logger.error(`[schemeHandler] ErrorCode: ${(error as BusinessError).code},  Message: ${(error as BusinessError).message}`);
  }
  ```
3. Intercept the custom protocol API, call the system dialog box to display a message indicating that the custom protocol has been intercepted, and return true to intercept the request.
  ```
  if (request.getRequestUrl().includes('openDialog')) {
    this.promptAction.showToast({
      message: $r('app.string.CustomProtocol_toast'),
      duration: 3000,
    })
    return true;
  }
  ```

#### Sample Code

- Cross-Origin Web Page Access Based on ArkWeb Interceptors and Cookie Management Capabilities
