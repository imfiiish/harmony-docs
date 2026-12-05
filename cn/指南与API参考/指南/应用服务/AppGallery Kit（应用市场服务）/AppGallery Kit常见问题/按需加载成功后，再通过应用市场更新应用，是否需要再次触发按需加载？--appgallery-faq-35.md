---
title: "按需加载成功后，再通过应用市场更新应用，是否需要再次触发按需加载？"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/appgallery-faq-35
fileName: appgallery-faq-35
lang: cn
section: "指南与API参考 > 指南 > 应用服务 > AppGallery Kit（应用市场服务） > AppGallery Kit常见问题"
updated: "2026-11-30 07:08:55"
---
# 按需加载成功后，再通过应用市场更新应用，是否需要再次触发按需加载？

不需要。

应用市场更新应用时，会对该应用所有已安装的模块做更新，包括基础模块和已安装动态模块。如果用户手动卸载了应用，再次从应用市场下载应用时，只会下载基础模块，动态模块依旧需要通过按需加载能力安装。
