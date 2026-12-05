---
title: "后台软件资源使用"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-architecture/standard-background-software
fileName: standard-background-software
lang: cn
section: "开发与测试 > 方案设计 > 应用体验建议 > 应用功耗体验建议 > 后台场景"
updated: "2026-11-27 03:12:01"
---
# 后台软件资源使用

#### 后台上传下载合理使用

|  |  |
| --- | --- |
| 描述 | 应用需要上传下载时，应使用系统上传下载服务，不要申请长时任务。 |
| 类型 | 规则 |
| 适用设备 | 手机、平板 |
| 应用形态适用性 | 鸿蒙应用，鸿蒙元服务 |
| 说明 | [后台上传下载合理使用](https://developer.huawei.com/consumer/cn/doc/doccenter-app-quality/bpta-reasonable-request-use) |

#### 后台音频播放合理使用

|  |  |
| --- | --- |
| 描述 | 申请音频播放长时任务的应用退到后台后，请勿存在“不写入音频数据”或者“写入静音数据”等恶意行为。 |
| 类型 | 规则 |
| 适用设备 | 手机、平板、智能穿戴、轻量级智能穿戴 |
| 应用形态适用性 | 鸿蒙应用，鸿蒙元服务 |
| 说明 | [后台音频播放合理使用](https://developer.huawei.com/consumer/cn/doc/doccenter-app-quality/bpta-reasonable-audio-playback-use) |

#### 后台定位导航服务合理使用

|  |  |
| --- | --- |
| 描述 | 申请定位长时任务的应用在导航时应设置正确的应用场景。 |
| 类型 | 规则 |
| 适用设备 | 手机、平板、智能穿戴、轻量级智能穿戴 |
| 应用形态适用性 | 鸿蒙应用，鸿蒙元服务 |
| 说明 | [后台定位导航服务合理使用](https://developer.huawei.com/consumer/cn/doc/doccenter-app-quality/bpta-reasonable-position-navigation-use) |

#### 后台系统资源合理使用

|  |  |
| --- | --- |
| 描述 | 无长时任务的应用退后台，应将对应资源释放，不得直接或者间接持阻止系统休眠的锁。 |
| 类型 | 规则 |
| 适用设备 | 手机、平板、智能穿戴、轻量级智能穿戴 |
| 应用形态适用性 | 鸿蒙应用，鸿蒙元服务 |
| 说明 | [后台系统资源合理使用](https://developer.huawei.com/consumer/cn/doc/doccenter-app-quality/bpta-reasonable-system-use) |
