# WeType Linux 1.0.0
非官方 WeTypeX 桌面适配版，适用于 Ubuntu 24.04 amd64 GNOME Xorg。包含绿色候选框、个人词库学习、语音输入和跨设备文字同步，减少空闲时的剪贴板轮询。

在安装包所在目录执行 `sudo apt install ./wetype-linux_1.0.0_amd64.deb`。安装时为专用 bubblewrap 加载 AppArmor 规则。打开「微信输入法桌面版 1.0」，确认启用后注销并重新登录。Ctrl+空格切换。再次打开可进入设置、管理配对或选择语音服务。在线语音会发送录音给服务方。

首次使用需同意官方许可并联网下载约 662 MB 原版组件和约 103 MB 离线模型。沿用 0.1 的用户数据目录，检测到本项目开发版服务时复用其数据，请保留原目录。安装包不含原版组件、配对记录或个人词库。

卸载前再次打开应用，选择「恢复原输入法」，注销并重新登录，然后执行 `sudo apt remove wetype-linux`。若已先卸载，可用普通用户执行 `python3 ~/.local/share/wetype-linux/backup/recover.py --restore` 后重新登录。个人数据保留在本机。
