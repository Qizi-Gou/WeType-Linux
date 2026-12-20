# 微信输入法 Linux 版

适用于 **Ubuntu 24.04 · amd64 · GNOME Xorg** 的非官方桌面输入法，基于 [WeTypeX](https://github.com/MarshuMax/fcitx5-wetypex) 和 Fcitx 5。与腾讯没有隶属、授权或背书关系。

[下载 v1.0.0 安装包](https://github.com/Qizi-Gou/WeType-Linux/releases/download/v1.0.0/wetype-linux_1.0.0_amd64.deb) · [所有版本与校验文件](https://github.com/Qizi-Gou/WeType-Linux/releases)

## 安装与使用

在下载目录打开终端，运行以下命令。

```bash
sudo apt install ./wetype-linux_1.0.0_amd64.deb
```

1. 登录 Xorg 桌面，打开「微信输入法桌面版 1.0」，选择「启用桌面输入法」。首次使用需阅读并同意官方许可，联网下载约 662 MB 原版组件和约 103 MB 离线语音模型。
2. 保存工作，注销并重新登录。用 **Ctrl + 空格** 切换输入法，输入 `nihao`，在绿色候选框中按空格选中「你好」。
3. 再次打开应用进入设置。可选择语音输入方式，或与手机微信输入法配对后开启双向文字剪贴板同步。输入法会学习个人选词。

安装时会为专用 bubblewrap 添加 AppArmor 规则。启用桌面输入法时会备份当前用户的输入法设置。在线语音会将录音发送至服务方，剪贴板同步会传输复制的文字，请按需开启。安装包不包含官方运行组件、个人词库或配对数据。

## 恢复与卸载

先在应用中选择「恢复原输入法」，注销并重新登录，再执行 `sudo apt remove wetype-linux`。个人数据会保留。若已先卸载，请参阅[恢复说明](packaging/README.md)。

## 从源码打包

在 Ubuntu 24.04 amd64 上准备 Git、GCC/G++、Ninja、Python 3、patch 和 dpkg-dev，并启用 Ubuntu universe 软件源。以普通用户在仓库根目录执行 `./build-deb`。脚本将下载 [构建依赖](build-deps.txt) 到本地工作目录，通过 CMake 获取 libkqueue 和 curl，编译后应用剪贴板空闲优化补丁并打包。产物位于 `out/`。构建时无需下载微信输入法原版组件。

- [upstream](upstream/) 保留了 [WeTypeX c1c148f](https://github.com/MarshuMax/fcitx5-wetypex/tree/c1c148fa49b56ae9dfc5a92acfd9d82759c9e9ed) 源码，省略 GitHub 工作流和仓库配置。
- [packaging](packaging/) 包含桌面服务、用户设置管理、沙箱规则及 DEB 封装脚本。
- [wetype-green](wetype-green/) 为候选框主题，[idle.patch](idle.patch) 使用 X11 剪贴板变更通知减少空闲轮询。

上游代码及第三方组件的许可与归属见 [LICENSE](LICENSE) 和 [NOTICE](NOTICE)。微信输入法原版程序、模型及相关服务由其权利人提供。
