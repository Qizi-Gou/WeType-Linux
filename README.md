# 微信输入法 Linux 版

适用于 **Ubuntu 24.04 · amd64 · GNOME Xorg** 的非官方桌面输入法，基于 [WeTypeX](https://github.com/MarshuMax/fcitx5-wetypex) 和 Fcitx 5。与腾讯没有隶属、授权或背书关系。

[下载 v1.3.0 安装包](https://github.com/Qizi-Gou/WeType-Linux/releases/download/v1.3.0/wetype-linux_1.3.0_amd64.deb) · [所有版本与校验文件](https://github.com/Qizi-Gou/WeType-Linux/releases)

## 安装与使用

在下载目录打开终端，运行以下命令。

```bash
sudo apt install ./wetype-linux_1.3.0_amd64.deb
```

1. 登录 Xorg 桌面，打开「微信输入法桌面版 1.3」，选择「启用桌面输入法」。首次使用需阅读并同意官方许可，联网下载约 662 MB 原版组件和约 103 MB 离线语音模型。
2. 保存工作，注销并重新登录。新安装默认单按 **Shift** 切换输入法，输入 `nihao`，在绿色候选框中按空格选中「你好」。
3. 再次打开应用进入设置。可选择语音输入方式，或与手机微信输入法配对后开启双向文字剪贴板同步。输入法会学习个人选词。

安装时会为专用 bubblewrap 添加 AppArmor 规则。启用桌面输入法时会备份当前用户的输入法设置。在线语音会将录音发送至服务方，剪贴板同步会传输复制的文字，请按需开启。安装包不包含官方运行组件、个人词库或配对数据。

## 版本提醒

自 1.3.0 起，在「升级和反馈」中可按自然月检查本仓库的正式版、手动检查或关闭提醒。下载需用户确认，包校验通过后交由系统安装器处理。详见[更新说明](packaging/README.md#每月更新提醒)。

## 候选条与字体

打开「设置 → 外观」，可实时预览字体、字号和候选序号。选好后点击「应用字体」。新版玉绿主题使用白色圆角候选条、绿底白字首选和独立的数字间距。升级后请注销重新登录，原有快捷键和自定义主题保留。数字字体由 Noto Sans Regular 修改而来，详见[字体许可](packaging/app/WeTypeJadeSpaced-LICENSE)。

## 本地扩展词库

从 1.0 升级后，请先注销并重新登录，让 Fcitx 5 加载新版插件。打开「微信输入法 · 本地扩展词库」，点击「添加内置专业词表」并保存。也可从安装目录 `/opt/wetype-linux/dictionaries/` 单独导入[三个词表](packaging/app/dictionaries)，共 229 条，涵盖 SLAM、视觉与眼镜、Linux 与研发。安装时不会覆盖个人词表。

在中文全拼模式下试试 `dypz`（点云配准）、`sjlcj`（视觉里程计）、`ctywc`（重投影误差）。微信首选保持不变，扩展词从第二位开始，首页已有的词会跳过。支持编辑、停用和撤销上次保存。扩展词只保存在本机，不参与设备同步或语音识别。[导入格式与限制](packaging/README.md#本地扩展词库)

## 恢复与卸载

先在应用中选择「恢复原输入法」，注销并重新登录，再执行 `sudo apt remove wetype-linux`。个人数据会保留。若已先卸载，请参阅[恢复说明](packaging/README.md)。

## 从源码打包

在 Ubuntu 24.04 amd64 上准备 Git、GCC/G++、Ninja、Python 3、patch 和 dpkg-dev，并启用 Ubuntu universe 软件源。以普通用户在仓库根目录执行 `./build-deb`。脚本将下载 [构建依赖](build-deps.txt) 到本地工作目录，通过 CMake 获取 libkqueue 和 curl，编译后应用剪贴板空闲优化补丁并打包。产物位于 `out/`。构建时无需下载微信输入法原版组件。

- [upstream](upstream/) 保留了 [WeTypeX c1c148f](https://github.com/MarshuMax/fcitx5-wetypex/tree/c1c148fa49b56ae9dfc5a92acfd9d82759c9e9ed) 源码并在 Fcitx 插件中加入本地扩展词库，省略 GitHub 工作流和仓库配置。
- [packaging](packaging/) 包含桌面服务、用户设置管理、沙箱规则及 DEB 封装脚本。
- [wetype-jade](wetype-jade/) 为候选框主题，[idle.patch](idle.patch) 使用 X11 剪贴板变更通知减少空闲轮询。

上游代码及第三方组件的许可与归属见 [LICENSE](LICENSE) 和 [NOTICE](NOTICE)。微信输入法原版程序、模型及相关服务由其权利人提供。
