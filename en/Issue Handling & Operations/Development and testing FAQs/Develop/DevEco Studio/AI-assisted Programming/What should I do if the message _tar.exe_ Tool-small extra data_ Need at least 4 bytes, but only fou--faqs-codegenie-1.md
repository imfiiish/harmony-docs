---
title: "What should I do if the message 'tar.exe: Tool-small extra data: Need at least 4 bytes, but only found 1 bytes' is displayed when the application UI generates a plug-in and decompresses the .apk file?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-codegenie-1
fileName: faqs-codegenie-1
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > DevEco Studio > AI-assisted Programming"
updated: "2026-05-15 01:46:18"
---
# What should I do if the message "tar.exe: Tool-small extra data: Need at least 4 bytes, but only found 1 bytes" is displayed when the application UI generates a plug-in and decompresses the .apk file?

**Symptom**

When the application UI generation plug-in is used in the Windows environment, after the configuration items (Install Package Path, SDK Path, and Git Bash Path) are selected and **Next** is clicked, the message "tar.exe: Tool-small extra data: Need at least 4 bytes, but only found 1 bytes" is displayed on the execution terminal of the application UI generation plug-in.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/fb/v3/4QtJ8Q9ESpSzNkebV-izzw/en-us_image_0000002541924407.png?HW-CC-KV=V1&HW-CC-Date=20261205T130725Z&HW-CC-Expire=31536000000&HW-CC-Sign=15188B4C8B69A931CE343571B1851EAC474414026924FDF755AEF2C9AB76343D)

**Possible Causes**

The built-in **C:/Windows/System32/tar.exe** of the Windows operating system does not support APK file decompression.

**Solution**

1. Ensure that the system is installed with a tool that can decompress APK files. (APK files are compressed in ZIP format by default. That is, ensure that the system is installed with a tool that can decompress ZIP files.)

2. Open the "C:/Users/*user name*/AppData/Local/Huawei/*DevEco Studio cache directory*/ui-generation/sim-sdk" directory. Replace *user name* in the path with the user name used on the computer, and replace *DevEco Studio cache directory* with the cache directory of the DevEco Studio version in use. For example, if the current DevEco Studio version name starts with **DevEco Studio6.1.xx**, replace *DevEco Studio cache directory* with **DevEcoStudio6.1**.

3. Modify the "C:/Users/

user name

/AppData/Local/Huawei/

DevEco Studio cache directory

/ui-generation/sim-sdk/apk_unzip_all.sh" file and replace the decompression tool

/c/Windows/System32/tar

with the decompression tool installed. Replace the contents in the file with the following contents:

```
if [ "${uu_names: 0: 5}" == "MINGW" ] || [ "${uu_names: 0: 6}" == "CYGWIN" ];then
    mkdir -p $unzipfile
    #/c/Windows/System32/tar -xf $dir_or_file -C $unzipfile
    # Use the installed decompression tool to replace the tar command.
    unzip -q $dir_or_file -d $unzipfile
else
    unzip -q $dir_or_file -d $unzipfile
fi
```

4. After the replacement is complete, clear the historical conversion cache "C:/Users/*user name*/AppData/Local/Huawei/*DevEco Studio cache directory*/ui-generation/build" and execute the conversion logic again. Check whether the conversion logic can be successfully executed.
