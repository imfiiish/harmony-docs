---
title: "新增和增强特性"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-release-notes/os-new-feature-511-beta1
fileName: os-new-feature-511-beta1
lang: cn
section: "版本说明 > HarmonyOS版本 > 更多版本 > 历史版本 > 5.1.1(19) > OS平台能力"
updated: "2026-11-30 09:44:08"
---
# 新增和增强特性

#### ArkUI

- 弹窗能力增强。包括：
  - 进一步丰富弹窗在Native侧的能力，包括：设置自定义弹窗显示的顺序、边框宽度和边框颜色等。（API参考）
  - 支持通过侧滑手势关闭OverlayManager下的ComponentContent。（API参考）
  - 支持设置弹窗内容和蒙层显示的过渡效果。（API参考）
  - 支持设置弹窗是否获取焦点。（API参考）

- XComponent支持在Native侧获取XComponent节点实例、注册XComponent持有的Surface的生命周期回调和触摸、鼠标、按键等组件事件回调。（API参考）
- 新增LazyVGridLayout组件，用于实现懒加载的网格布局。（API参考）
- Tabs支持设置子组件的最大缓存个数和缓存模式。（API参考）
- List组件支持从末尾开始布局。（API参考）
- 丰富Swiper组件在Native侧的能力，包括：创建并设置数字导航指示器的样式、创建并设置导航箭头的样式等。（API参考）
- Swiper组件支持设置圆点导航点间距和导航点底部相对于Swiper的位置。（API参考）
- Navigation支持获取当前路由栈中的路由页面信息数组，并将数组更新为指定内容，实现路由转场。（API参考）
- 新增onNewParam回调，当栈中存在的NavDestination页面通过单实例方式移动到栈顶时，触发对应的生命周期。（API参考）
- 属性字符串和RichEditor支持设置段落间距。（API参考-属性字符串、API参考-RichEditor）
- 支持设置关键帧动画（keyframeAnimateTo）的期望帧率。（API参考-ArkTS、API参考-C）
- 支持在按键事件发生时获取NumLock/CapsLock/ScrollLock的状态。（API参考-ArkTS、API参考-C）
- 拖拽释放时，支持应用延迟返回处理结果。（API参考）
- 支持监听Pan手势的onActionStart事件，可获取触发Pan手势事件的相关信息。（API参考）
- 背景图支持通过NODE_BACKGROUND_IMAGE_RESIZABLE_WITH_SLICE属性，在拉伸时可调整大小。（API参考）
- 针对PC/2in1设备的窗口能力新增支持更改子窗口所属的父窗口。（API参考）
- 屏幕属性新增屏幕显示内容的显示模式枚举。该枚举在屏幕实例中传递。（API参考）

#### Performance Analysis Kit

- HiTraceMeter新增一批API，增强了HiTraceMeter的打点能力和日志能力。（指南）
- hitrace命令新增支持“--trace_level”参数，用于设置trace输出级别的阈值。（指南）

#### Camera Kit

新增支持查询和使用相机微距的能力。（[API参考](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/arkts-apis-camera-macro)）

#### CANN Kit

支持AscendC算子开发，可实现对NPU的编程。（[指南](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/cannkit-ascendc-operator-development)）

#### Core Speech Kit

文本转语音能力新增支持音色下载。（[API参考](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/hms-ai-texttospeech#texttospeechdownloadvoice)）

#### Device Security Kit

新增支持获取诈骗应用信息。（[指南](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/devicesecurity-selectfraudapp)、[API参考](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/devicesecurity-antifraudpicker-api#selectfraudapp)）

#### Enterprise Data Guard Kit

- 新增支持只写模式打开用户数据目录下的文件。（API参考）
- 新增支持设置文件自定义属性标签，方便应用对管控文件进行标识、分类。（API参考）

#### Graphics Accelerate Kit

新增支持应用通过自身下载器下载资源包。（[指南](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/graphics-accelerate-assetdownload-back-self)、[API参考](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/graphics-accelerate-assetdownloadmanager#appdownloadstatus)）

#### Health Service Kit

新增支持在Wearable设备中调用该Kit的能力。（[指南](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/health-wearable-app-dev)）

#### Map Kit

- 新增控制mark文字显隐能力。（指南、API参考）
- 新增支持地图logo顶部居中和底部居中两个布局位置。（API参考）
- 新增公交交通规划能力。（指南、API参考）
- 新增地图比例尺支持公英制切换能力。（指南、API参考）
- 新增室内图功能，提供室内地图和楼层选择的能力。（指南、API参考）

#### MDM Kit

新增支持设置Wi-Fi黑名单、白名单能力。（[API参考](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-enterprise-wifimanager#wifimanageraddallowedwifilist19)）

#### Payment Kit

- 新增支持实名信息验证、实名信息授权。（指南）
- 新增支持人脸核身实人验证。（指南）

#### Pen kit

新增支持应用监听手写笔双击/轻捏事件。（[API参考](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/pen-stylusinteraction)）

#### Scan Kit

码图生成能力新增支持2in1设备。（[指南](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/scan-introduction#支持的设备)）

#### Vision Kit

新增支持在未完成卡证识别退出的场景下，返回结果码信息。（[API参考](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/vision-card-recognition#cardrecognition)）

#### UI Design Kit

新增支持应用注册加载自定义Symbol能力。（[指南](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/ui-design-custom-symbol-res-register)、[API参考](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ui-design-symbolregister)）

#### 其他

从5.1.1(19) Release开始，支持TV设备的应用开发。除通用的底座基础能力外，涉及对TV设备提供支持的Kit包括但不限于：

AppGallery Kit、CANN Kit、Cloud Foundation Kit、Game Service Kit、IAP Kit、NearLink Kit、Push Kit、Remote Communication Kit、Scan Kit、Scenario Fusion Kit、Service Collaboration Kit、Share Kit、UI Design Kit、XEngine Kit
