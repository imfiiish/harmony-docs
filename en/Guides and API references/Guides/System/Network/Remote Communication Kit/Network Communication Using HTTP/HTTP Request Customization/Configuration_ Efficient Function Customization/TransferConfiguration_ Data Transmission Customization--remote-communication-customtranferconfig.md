---
title: "TransferConfiguration: Data Transmission Customization"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/remote-communication-customtranferconfig
fileName: remote-communication-customtranferconfig
lang: en
section: "Guides and API references > Guides > System > Network > Remote Communication Kit > Network Communication Using HTTP > HTTP Request Customization > Configuration: Efficient Function Customization"
updated: "2026-12-02 11:53:32"
---
# TransferConfiguration: Data Transmission Customization

#### Use Cases

In the framework of Remote Communication Kit, you can use **TransferConfiguration** to implement dynamic adjustment and refined management on data transmission for HTTP requests. **TransferConfiguration** provides configuration options for key functions such as automatic redirection policies and timeout settings. You can configure these options flexibly to customize data transmission policies based on your service needs for a more efficient and reliable data transmission experience.

#### Constraints

The data transmission customization capability supports phones, 2-in-1 devices, tablets, and wearables. Starting from version 5.1.1(19), it is also supported on TVs.

#### Example

The following describes how to use **TransferConfiguration** in the scenario of retries upon timeout.

#### Retry upon Timeout

1. Import the required modules.
  ```
  import { rcp } from '@kit.RemoteCommunicationKit';
  import { BusinessError } from '@kit.BasicServicesKit';
  ```
2. Define session configurations.
  ```
  const sessionConfig: rcp.SessionConfiguration = {
    requestConfiguration: {
      transfer: {
        timeout: {
          connectMs: 3000,
          transferMs: 6000
        }
      }
    }
  };
  ```
3. Define an asynchronous function that uses recursion to implement retries. If a request fails, it will be retried up to the specified retry limit.
  ```
  async function retryRequest(session: rcp.Session, url: string, retryCount: number, attempt: number):
    Promise<rcp.Response> {
    try {
      const response = await session.get(url);
      return Promise.resolve(response);
    } catch (e) {
      if (e.code === 1007900006 || e.code === 1007900005 || e.code === 1007900007 || e.code === 1007900035) {
        if (attempt < retryCount) {
          return retryRequest(session, url, retryCount, attempt + 1);
        } else {
          return Promise.reject(e);
        }
      } else {
        return Promise.reject(e);
      }
    }
  }
  ```
4. Call the retryRequest method to implement the retry logic of network requests.
  ```
  // Create a session.
  const session = rcp.createSession(sessionConfig);
  // Define the URL. The following URL is only an example. You can replace the URL with the actual one.
  const URL = 'https://www.example.com';
  
  // Define the retry limit. In this case, the value is 3.
  const retryCount = 3;
  
  // Define the number of retries that have been performed. The initial value is 1.
  const attempt = 1;
  
  // Call the retryRequest function to send a network request. The input parameters include the request URL, retry limit, and number of retries that have been performed. The result returned by the retryRequest function is stored in the response variable.
  const response = retryRequest(session, URL, retryCount, attempt);
  // Call the then method to process the success response.
  response.then((res) => {
    console.info(`retryRequest result: ${res.statusCode.toString()}`);
    // ...
  }).catch((err: BusinessError) => {
    console.error(`retryRequest error code: ${err.code}, err data: ${err.data}`);
    // ...
  })
  ```
