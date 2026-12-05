---
title: "Development Guide"
source: https://developer.huawei.com/consumer/en/doc/doccenter-celia/development-guide-0000001270004737
fileName: development-guide-0000001270004737
lang: en
section: "Development and testing > Celia > HUAWEI Ability Gallery > Instant Access Guide > App Ability Access Guide"
updated: "2023-10-13 00:35:57"
---
# Development Guide

For each app ability, a developer must provide a deep link. When a user taps the ability, the deep link is used to redirect the user to a specified page in the APK or RPK.

#### **1. Android Deep Link**

A deep link is implemented using a URI scheme.

#### **1.1 Deep Link Functions**

(1) A deep link can be used to open a specified app and transfer data to it. The app then displays detailed information on a specific content page based on the data.

(2) A deep link enables a user to directly open a specified page in an app.

(3) Apps are associated through deep links.

(4) Deep links improve user experience.

#### **1.2 Official Explanation**

When a clicked link or programmatic request invokes a web URI intent, the Android system tries each of the following actions, in sequential order, until the request succeeds:

(1) Opens the user's preferred app that can handle the URI, if one is designated.

(2) Opens the only available app that can handle the URI.

(3) Allows the user to select an app from a dialog box.

For details, please visit [https://developer.android.com/training/app-links/deep-linking](https://developer.android.com/training/app-links/deep-linking).

#### **2. URI Scheme**

URI Scheme

#### **2.1 Format**

scheme://host/path:port/path?query1=xxxx&query2=xxxx

**Example**: deeplinkapp://com.mytest.deeplink:8080/deeplinkDetail?param1=test

The format contains the **scheme**, **host**, **port**, **path**, and **query** parameters, which are set respectively to the following values in the preceding example:

**deeplinkapp**: scheme name.

**com.mytest.deeplink**: address domain to which the scheme applies.

**8080**: port number.

**deeplinkDetail**: scheme-specific page.

**param1**: parameter name to be transferred.

#### **3. Deep Link Development**

**Deep Link Development**

#### **3.1 Modifying the Manifest File**

Open the manifest file and add intent-filter for activities to be opened externally as follows:

```
<activity
      android:name=".******Activity">
        <intent-filter>
            <action android:name="android.intent.action.VIEW" />
            <category android:name="android.intent.category.DEFAULT" />
            <category android:name="android.intent.category.BROWSABLE" />
            <data
              android:scheme="****" 
              android:host="****"   
              android:port="****"   
              android:path="****"   
              />
        intent-filter>
 activity>
```

#### **3.2 Editing Code**

Add the logic processing code to the corresponding activity.

```
if (getIntent() != null && getIntent().getData() != null) 
{ 
Uri uri = getIntent().getData();
    if (uri != null) {
    // Set url to a complete URI.
    String url = uri.toString();
    // Set scheme.
    String scheme = uri.getScheme();
    // Set host.
    String host = uri.getHost();
    // Set port.
    int port = uri.getPort();
    // Set path.
    String path = uri.getPath();
    // Set query.
    String query = uri.getQuery();
    // Set parameters.
    String param1= uri.getQueryParameter("param1");
    }
}
```

#### **4. Deep Link Test**

**Deep Link Test**

#### **4.1 Running the adb Command**

$ adb shell am start -a android.intent.action.VIEW –d

**Example**: adb shell am start -a android.intent.action.VIEW –d deeplinkapp://com.mytest.deeplink:8080/deeplinkDetail?param1=test com.mytest.deeplink

#### **4.2 Opening the Web Page**

The following is a configuration example of a deep link in the deeplink.html file. Replace the deep link based on your requirements, copy the file to your phone, and open the file using a browser.

<a href="deeplinkapp://com.mytest.deeplink:8080/deeplinkDetail?param1=test">Open App</a>

#### **5. Method of Obtaining the Deep Link to a Page in an APK or RPK**

**Method of Obtaining the Deep Link to a Page in an APK or RPK**

#### **5.1 Obtaining the Deep Link to a Page in an APK (Native App)**

1. Confirm with the product manager or developer that a specific page in the app can be accessed through a deep link.
  Deep link format:
  [scheme]://[host]/[path]?[query]
2. Obtain the AndroidManifest file of the app and find the activity configuration of the corresponding page.
  Example:
  ```
  <activity
      android:name="com.example.android.GizmosActivity"
      android:label="@string/title_gizmos" >
      < intent-filter android:label="@string/filter_view_http_gizmos">
          < action android:name="android.intent.action.VIEW" />
          < category android:name="android.intent.category.DEFAULT" />
          < category android:name="android.intent.category.BROWSABLE" />
          < !-- Accepts URIs that begin with "http://www.example.com/gizmos” -->
          < !-- note that the leading "/" is required for pathPrefix-->
      < /intent-filter>
      < intent-filter android:label="@string/filter_view_example_gizmos">
          < action android:name="android.intent.action.VIEW" />
          < category android:name="android.intent.category.DEFAULT" />
          < category android:name="android.intent.category.BROWSABLE" />
          < !-- Accepts URIs that begin with "example://gizmos” -->
          < data android:scheme="example"
                android:host="testhost"
                android:pathPrefix="/gizmos" />
      < /intent-filter>
  < /activity>
  ```
3. Check data in the intent-filter section. Values of the scheme and host parameters are the same as those in the deep link.
4. In data, check the path specified by the path, pathPattern, or pathPrefix parameter. The parameters are respectively described as follows:
  **path**: complete path. If this parameter is configured, the app processes a path only when it is completely the same as that specified by this parameter.
  **pathPattern**: regular expression of a complete path. If this parameter is configured, the app processes a path only when it meets the regular expression specified by this parameter.
  **pathPrefix**: prefix of a complete path. If this parameter is configured, the app processes a path only when it is prefixed with the value of this parameter.
  The **query** parameter indicates a key-value pair to be transferred to the page. Multiple key-value pairs must be separated by ampersands (&).
  **Example**: name=zhangsan&age=26
  Based on the preceding example, the following deep link can be obtained: example://testhost/gizmospath? name=zhangsan&age=26.

#### **5.2 Obtaining the Deep Link to a Page in an RPK (Quick App)**

For details, please refer to [File Structure](https://developer.huawei.com/consumer/en/doc/development/quickApp-References/quickapp-filestructure-0000001074564510).

Add parameters to a deep link:

Users can be redirected from touch points like HUAWEI Assistant∙TODAY to quick apps through deep links or router.push. The target landing page directly displays no matter whether it has been opened. A simple swipe to the right on the screen or a tap on the back button can return to the touch point.

1. If the original link has only a package name but no specific page, add the query params ___PARAM_LAUNCH_FLAG___=clearTask, such as hap://app/com.freecharge.android.quickapp/?___PARAM_LAUNCH_FLAG___=clearTask
  Note: Do not miss either the slash (/) or question mark (?).
2. If the original link has a specified redirection directory but no redirection parameter, add the query params ___PARAM_LAUNCH_FLAG___=clearTask, such as hap://app/org.hap.govaffairs/views/HealthQrcode/Result?___PARAM_LAUNCH_FLAG___=clearTask
  Note: Do not miss the question mark (?).
3. If the original redirection link has both the redirection directory and parameters, add the query params ___PARAM_LAUNCH_FLAG___=clearTask, such as
  hap://app/com.wifi.quickapp.reader.free/Page/Go?path=read&bookid=70317&chapterid=15688960&___PARAM_LAUNCH_FLAG___=clearTask
  Note: Do not miss the ampersand (&).
