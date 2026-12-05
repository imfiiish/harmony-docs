---
title: "FAQs"
source: https://developer.huawei.com/consumer/en/doc/doccenter-submission/agc-help-release-faq-0000002298937792
fileName: agc-help-release-faq-0000002298937792
lang: en
section: "Listing, Distribution & Ops > Release > AppGallery Connect (HarmonyOS 5 or Later) > Releasing an App"
updated: "2025-07-28 08:10:27"
---
# FAQs

#### How do I check my app release status? What statuses can an app have?

To check your app status, sign in to [AppGallery Connect](https://developer.huawei.com/consumer/en/service/josp/agc/index.html), click **Apps**, find your app, and check the value in the **Status** column.

Statuses that an app can have include:

- Draft: The app has been created but has not been submitted.
- Reviewing: The app has been submitted and is being reviewed by AppGallery.
- To modify: The app has been rejected and needs to be modified based on review comments.
- Releasing: The app has been approved for release, but the scheduled release time has not arrived yet.
- Released: The app has been approved and released on AppGallery.
- Canceled: The app release has been canceled.
- Removing: A removal request has been submitted for the app, and AppGallery is reviewing the request.
- Removed: The app has been removed from sale by AppGallery.
- Removed by developer: The app has been removed as requested by you.

#### What are the differences between an APP package and an HAP? Which format is needed for app release?

The HAP is used for local debugging, and the APP package is used for app release. To support running on different types of devices, an APP package can contain multiple HAPs.

#### Can an APP package be installed locally?

No. The APP package can only be used for app release. Even if it is signed using the debug certificate and debug profile, the APP package still cannot be installed.

#### What are the requirements for the size of an atomic service package?

- For an atomic service of the FA model:
  The size of each HAP is 10 MB at most.
- For an atomic service of the stage model:
  - The total size of all modules for a device type is 10 MB at most.
  - The size of each module of any type in your APP package cannot exceed 2 MB.
  - The total size of a module and the Harmony Shared Packages (HSPs) it depends on via the dependency mechanism is 2 MB at most.
    ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20250728161027.21569285833473482206733076057392:50001231000000:2800:65550FD27F118EBB076BE382FA7FF515C747217577FB7FDE81E2AF7006A8FF5D.png)
    **If an HSP is required by both an entry package and subpackages, it is only counted in the size of the entry package and not again in the subpackages.** For example, if an atomic service contains an **entry** package and subpackage 1, the **entry** package depends on HSP 1 and HSP 2, and subpackage 1 depends on HSP 1 and HSP 3, then the size of the **entry** package = **entry** package itself + HSP 1 + HSP 2, and the size of subpackage 1 = subpackage 1 itself + HSP 3.
