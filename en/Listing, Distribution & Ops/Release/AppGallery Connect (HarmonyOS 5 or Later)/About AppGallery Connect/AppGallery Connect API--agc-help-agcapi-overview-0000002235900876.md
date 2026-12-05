---
title: "AppGallery Connect API"
source: https://developer.huawei.com/consumer/en/doc/doccenter-submission/agc-help-agcapi-overview-0000002235900876
fileName: agc-help-agcapi-overview-0000002235900876
lang: en
section: "Listing, Distribution & Ops > Release > AppGallery Connect (HarmonyOS 5 or Later) > About AppGallery Connect"
updated: "2026-04-07 09:12:06"
---
# AppGallery Connect API

You can sign in to AppGallery Connect to use its functions, and customize its capabilities through the AppGallery Connect API service. This allows you to automate processes and improve your work efficiency.

Before using the API service, you need to get authorization from AppGallery Connect. You can choose from different authorization methods based on your specific use case:

- Service Account: You can use this mode to implement authentication between server-to-server API calls, which is more secure than the API client mode.
  Service Accounts will replace API clients. When creating new credentials, create a Service Account instead of an API client, and switch your current API clients to Service Accounts as soon as possible.
- API client: Access APIs from your app with the permissions assigned to your API client role. Use this method when you need to connect your own IT system to AppGallery Connect.
- OAuth client: The OAuth client enables your app to provide various management services for users, who can be Huawei developers. Users can sign in to your app using HUAWEI IDs and access APIs according to the permissions assigned to their roles in the team. Use this method when you are developing a third-party IDE or development tool that needs to be connected to AppGallery Connect.
  The OAuth client method is available only to platform app developers, not common app developers.

For details, please refer to [AppGallery Connect API](https://developer.huawei.com/consumer/en/doc/doccenter-submission/agc-help-connect-api-0000002236015554).
