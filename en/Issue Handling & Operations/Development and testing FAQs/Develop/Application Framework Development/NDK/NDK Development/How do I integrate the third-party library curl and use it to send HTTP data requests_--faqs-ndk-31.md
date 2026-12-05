---
title: "How do I integrate the third-party library curl and use it to send HTTP data requests?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-ndk-31
fileName: faqs-ndk-31
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > Application Framework Development > NDK > NDK Development"
updated: "2026-11-11 07:46:01"
---
# How do I integrate the third-party library curl and use it to send HTTP data requests?

You can port curl to HarmonyOS and use libcurl (C++ library of curl) in your development. For details about how to port curl to HarmonyOS, see **Reference**.

The procedure is as follows:

1. Place the curl library (libcurl.so) in the entry/libs/arm64-v8a/ directory of the native project, and place the include directory that contains the header files generated after the porting in the entry/src/main/cpp directory.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2c/v3/H8Tx1mreTTebHyniTOh4XQ/en-us_image_0000002592364296.png?HW-CC-KV=V1&HW-CC-Date=20261205T130707Z&HW-CC-Expire=31536000000&HW-CC-Sign=F949082414E971AAC3C9E72366357BB310C2E6B45CC0A2BBEA138B701ADFD63B)
2. In the CMakeLists.txt file, link the curl library.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/27/v3/Can39-lxR5igHT7s1CnPzA/en-us_image_0000002592204378.png?HW-CC-KV=V1&HW-CC-Date=20261205T130707Z&HW-CC-Expire=31536000000&HW-CC-Sign=77098337893CFE47182CF069BE6B1A7D81C381769F24D32C5C202C4870FE841C)
3. Include the header file curl.h to the .cpp file.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4f/v3/nCkvjlMnQqCs3Woeup2Q_g/en-us_image_0000002622843815.png?HW-CC-KV=V1&HW-CC-Date=20261205T130707Z&HW-CC-Expire=31536000000&HW-CC-Sign=B4FD085F5839CE4C6D9A15AFCFEB421C8D24FB13727F062196D3935B1CA9DD81)
  Sample code:
  ```
  #include "curl/curl.h"
  
  // ...
  
  // Get request and post request data response functions
  size_t ReqReply(void *ptr, size_t size, size_t nmemb, void *userdata) {
      string *str = reinterpret_cast<string *>(userdata);
      (*str).append((char *)ptr, size * nmemb);
      return size * nmemb;
  }
  
  // http GET Request configuration
  CURLcode CurlGetReq(const std::string &url, std::string &response) {
      // Curl initialization
      CURL *curl = curl_easy_init();
      // Curl return value
      CURLcode res;
      if (curl) {
          // Set the request header for Curl
          struct curl_slist *headers = NULL;
          headers = curl_slist_append(headers, "Content-Type:application/json");
          curl_easy_setopt(curl, CURLOPT_HTTPHEADER, headers);
  
          // Set the URL address for the request
          curl_easy_setopt(curl, CURLOPT_URL, url.c_str());
  
          // Receive response header data, 0 represents not receiving, 1 represents receiving
          curl_easy_setopt(curl, CURLOPT_HEADER, 1);
  
          // Set data receiving function
          curl_easy_setopt(curl, CURLOPT_WRITEFUNCTION, ReqReply);
          curl_easy_setopt(curl, CURLOPT_WRITEDATA, (void *)&response);
  
          // Set to not use any signal/alarm handlers
          curl_easy_setopt(curl, CURLOPT_NOSIGNAL, 1);
  
          // Set timeout period
          curl_easy_setopt(curl, CURLOPT_CONNECTTIMEOUT, 10);
          curl_easy_setopt(curl, CURLOPT_TIMEOUT, 10);
  
          // Open request
          res = curl_easy_perform(curl);
      }
      // Release curl
      curl_easy_cleanup(curl);
      return res;
  }
  
  
  static napi_value NatReq(napi_env env, napi_callback_info info) {
      string getUrlStr = "http://app.huawei.com";
      string getResponseStr;
      auto res = CurlGetReq(getUrlStr, getResponseStr);
      if (res == CURLE_OK) {
          OH_LOG_Print(LOG_APP, LOG_INFO, 0xFF00, "pure", "response: \n%{public}s", getResponseStr.c_str());
      }
  
      // ...
  }
  ```

Result:

The website information obtained is consistent with that obtained using the curl commands in the device.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7a/v3/QDw3unu1T-OwF5IRL4Q3tg/en-us_image_0000002592364298.png?HW-CC-KV=V1&HW-CC-Date=20261205T130707Z&HW-CC-Expire=31536000000&HW-CC-Sign=81364B9A0F6F3D50B28A7399A9ED0998DCFC1621175F24E8D17AAEFD6FEAEDDD)

**Reference**

[Building an NDK Project with CMake](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/build-with-ndk-cmake)

[Using the lycium Tool to Quickly Compile Third-Party Libraries](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/toolchain-lycium-build-project)
