---
title: "About This Kit"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/cloudfoundation-introduction
fileName: cloudfoundation-introduction
lang: en
section: "Guides and API references > Guides > Application Services > Cloud Foundation Kit"
updated: "2026-12-02 11:48:09"
---
# About This Kit

Cloud Foundation Kit provides cloud services such as Cloud Functions, Cloud DB, and Cloud Storage for apps as needed. The cloud platform provides the servers and environments needed to run your app. This allows you to focus solely on the business logic of your app without worrying about the underlying infrastructure, such as servers, operating systems, and containers.

#### Advantages

- Low O&M costs
  You do not need to build or manage cloud resources, since Cloud Foundation Kit provides you with a series of capabilities, including function computing, databases, and storage.
- Auto-scaling and pay-as-you-go billing
  In both peak and off-peak scenarios, Cloud Foundation Kit supports auto-scaling and pay-as-you-go billing based on your request volume. This means you only pay for the resources you use, effectively improving resource utilization and reducing costs.
- Security and reliability
  Cloud Foundation Kit supports full-process encryption of data, triple authentication for apps, users, and services, and provides a role-based permission management mechanism to ensure the security of your and your users' data.
- Integrated device-cloud development
  DevEco Studio offers an integrated device-cloud development experience, enabling developers to collaboratively develop device-side and cloud-side code using a unified technology stack. This seamless transition allows frontend developers to become full-stack engineers with ease, significantly enhancing the efficiency of building HarmonyOS apps and atomic services while reducing development costs.

#### Typical Scenarios

#### Backend Development for Apps and Atomic Services

You can easily use Cloud Functions, Cloud DB, and Cloud Storage to simplify the development and O&M of apps and atomic services, so you can quickly build backend services for them.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/10/v3/5AF36YcRR7iQ-CGpkc-cVA/en-us_image_0000002800110330.png?HW-CC-KV=V1&HW-CC-Date=20261205T130457Z&HW-CC-Expire=31536000000&HW-CC-Sign=64AE9DD9A595096FBE039E4FE858C7002D19044C5FA3BB1C1C0C808581C33233)

#### Compute-Intensive Tasks

Cloud Foundation Kit automatically scales computing resources for compute-intensive tasks in your app during task startup and frees the resources up upon task completion, optimizing cost efficiency.

You can configure a cron trigger for a cloud function to execute tasks at a scheduled time, and use other services to call a cloud function to execute tasks.

For example, Cloud Foundation Kit can be used to perform data rendering and overlaying, including:

- Wrapping and processing raw data, for example, handling report data.
- Synchronizing data, including extraction, transformation, and loading.
- Processing videos or images, for example, generating videos or images with different resolutions.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/db/v3/gnkDDpmhTGCEvEpkl_e-7Q/en-us_image_0000002828550225.png?HW-CC-KV=V1&HW-CC-Date=20261205T130457Z&HW-CC-Expire=31536000000&HW-CC-Sign=E5DD3A159DBB3389A9D85EC3D8337E27AB540B3AC4E735D126CE113139E3E2D1)

#### Protocol Adaptation and Conversion

Cloud Foundation Kit speeds up your service rollout with our lightweight, flexible services that facilitate protocol adaptation and conversion and seamless third-party platform integration.

For example, functional modules such as data storage, authentication, message queues, push notifications, and scheduled tasks can be linked or transformed through cloud services at the integration layer.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2d/v3/18kPtbRHS26am8vPY8hEEw/en-us_image_0000002828670155.png?HW-CC-KV=V1&HW-CC-Date=20261205T130457Z&HW-CC-Expire=31536000000&HW-CC-Sign=11E264A951BBBEA8A9E4844F3610456F54EED2303C0DE8FD3AF51420BFD4F401)

#### Traffic Surge

In some special scenarios, traditional architectures may experience traffic surges. To ensure stable operation during peak hours, it is usually necessary to purchase high-performance, expensive servers and set up clusters for load balancing. However, when the business demand decreases, this leads to significant resource waste.

Cloud Foundation Kit can quickly and automatically scale out based on business traffic, minimizing the risk of system issues during peak hours. This allows apps to smoothly handle high-demand scenarios, such as flash sales and holiday events. When the traffic decreases, the elastic scaling feature supports automatic scale-in, freeing up idle resources and preventing waste.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ed/v3/v1unCv1dT_GRuoQ-FgdByA/en-us_image_0000002800270264.png?HW-CC-KV=V1&HW-CC-Date=20261205T130457Z&HW-CC-Expire=31536000000&HW-CC-Sign=20DFA92A8D8DF83F5CB14956659FEDED11D0B79E2DA517717C6384F934A5C8BF)

#### Constraints

#### Supported Devices

| Capability | Device |
| --- | --- |
| Cloud Functions | Phones, tablets, PCs/2-in-1 devices, wearables, and TVs |
| Cloud DB | Phones, tablets, PCs/2-in-1 devices, wearables, and TVs |
| Cloud Storage | Phones, tablets, PCs/2-in-1 devices, wearables, and TVs |

#### Supported Countries/Regions

For details, please refer to [Supported Countries/Regions](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/cloudfoundation-supported-regions).

#### Supported Signing Modes

Two signing modes are supported: [automatically signing an app associated with a registered app](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-signing-auto#section6333421192714) (DevEco Studio 6.0.0 Beta5 or later) and [signing an app manually](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-signing-manual).

#### Emulator Support

Since 6.0.0(20) Beta5, this kit has supported the Emulator, but there are some differences between real devices and the Emulator. For details, please refer to [Differences Between the Emulator and the Real Device](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-emulator-specification#section1227613205203).

#### Billing

Cloud Foundation Kit includes Cloud Functions, Cloud DB, and Cloud Storage. Huawei provides a free quota for each service for trial use. For details about the quota, see the quota description of each service.

- [Cloud Functions](https://developer.huawei.com/consumer/en/doc/AppGallery-connect-Guides/agc-cloud-function-price-0000001211271102)
- [Cloud DB](https://developer.huawei.com/consumer/en/doc/AppGallery-connect-Guides/agc-clouddb-price-0000001256815629)
- [Cloud Storage](https://developer.huawei.com/consumer/en/doc/AppGallery-connect-Guides/agc-cloudstorage-price-0000001253665999)
