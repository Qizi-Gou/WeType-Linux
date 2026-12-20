import fcntl, json, os, shutil, subprocess as sp, sys
from pathlib import Path
from gi.repository import Gio, GLib

home = Path.home()
base = home/'.local/share/wetype-linux'
backup = base/'backup'
unit = 'wetype-desktop.service'
files = {'xinputrc':home/'.xinputrc', unit:home/'.config/systemd/user'/unit,
         'org.fcitx.Fcitx5.service':home/'.local/share/dbus-1/services/org.fcitx.Fcitx5.service'}
gtk = Gio.Settings.new('org.gnome.desktop.interface')
xs = Gio.Settings.new('org.gnome.settings-daemon.plugins.xsettings')
key = 'Gtk/IMModule'
marker = base/'use-lab'

def ctl(*args, check=True):
    return sp.run(['systemctl','--user',*args],check=check,capture_output=True).returncode == 0

def modules(value, override):
    opts = GLib.VariantDict.new(xs.get_value('overrides'))
    if override is None:
        opts.remove(key)
    else:
        opts.insert_value(key, GLib.Variant('s',override))
    if not gtk.set_string('gtk-im-module',value) or not xs.set_value('overrides',opts.end()):
        raise RuntimeError('无法写入 GNOME 输入法设置')
    Gio.Settings.sync()

def reload():
    ctl('daemon-reload')
    sp.run(['dbus-send','--session','--print-reply','--dest=org.freedesktop.DBus',
            '/', 'org.freedesktop.DBus.ReloadConfig'],stdout=sp.DEVNULL)

def restore():
    state = json.loads((backup/'state.json').read_text())
    for name,path in files.items():
        if path.exists() and path.read_bytes() != (backup/('new-'+name)).read_bytes() and (
                not (backup/name).exists() or path.read_bytes() != (backup/name).read_bytes()):
            raise RuntimeError(f'{path} 已另行修改，请先核对备份 {backup}')
    ctl('disable',unit,check=False)
    files['org.fcitx.Fcitx5.service'].unlink(missing_ok=True)
    ctl('stop',unit,check=False)
    for name,path in files.items():
        path.unlink(missing_ok=True)
        if (backup/name).exists():
            shutil.copy2(backup/name,path)
    modules(state['gtk'],state['override'])
    reload()
    if state['enabled']:
        ctl('enable',unit)
    if state['active']:
        ctl('start',unit)
    marker.unlink(missing_ok=True)
    shutil.rmtree(backup)

def enable():
    if backup.exists():
        raise RuntimeError('已有桌面备份，请先恢复')
    if any(p.is_symlink() for p in files.values()):
        raise RuntimeError('发现自定义配置软链接，已停止切换')
    dev = files[unit].exists() and 'tools/wetype-lab/desktop/daemon' in files[unit].read_text()
    marker.unlink(missing_ok=True)
    if dev:
        marker.touch()
    result = sp.call(['./prepare'])
    if result:
        marker.unlink(missing_ok=True)
        return False
    state = dict(gtk=gtk.get_string('gtk-im-module'),override=xs.get_value('overrides').unpack().get(key),
                 enabled=ctl('is-enabled',unit,check=False),active=ctl('is-active',unit,check=False))
    tmp = base/'backup.tmp'
    tmp.mkdir()
    for name,path in files.items():
        if path.exists():
            shutil.copy2(path,tmp/name)
        shutil.copy2(name,tmp/('new-'+name))
    shutil.copy2(__file__,tmp/'recover.py')
    (tmp/'state.json').write_text(json.dumps(state))
    tmp.rename(backup)
    try:
        if state['active']:
            ctl('stop',unit)
        for name,path in files.items():
            path.parent.mkdir(parents=True,exist_ok=True)
            path.unlink(missing_ok=True)
            shutil.copy2(name,path)
        modules('fcitx','fcitx')
        reload()
        ctl('enable','--now',unit)
    except Exception:
        restore()
        raise
    return True

def main():
    if os.geteuid()==0:
        raise RuntimeError('请使用普通桌面用户运行')
    base.mkdir(parents=True,exist_ok=True)
    lock = (base/'manage.lock').open('w')
    fcntl.flock(lock,fcntl.LOCK_EX|fcntl.LOCK_NB)
    if sys.argv[1:]==['--restore']:
        restore()
        return
    if backup.exists():
        rc = sp.run(['zenity','--question','--title=WeType Linux 1.0','--text=桌面输入法已启用。卸载前请先恢复原输入法。',
                     '--ok-label=打开设置','--extra-button=恢复原输入法','--cancel-label=关闭'],capture_output=True)
        if rc.stdout.strip()=='恢复原输入法'.encode():
            restore()
        elif rc.returncode==0:
            sp.Popen(['./settings'])
            return
        else:
            return
    else:
        if os.getenv('XDG_SESSION_TYPE')!='x11':
            raise RuntimeError('请登录 GNOME Xorg 会话后启用')
        if sp.call(['zenity','--question','--title=WeType Linux 1.0','--width=440',
                    '--text=将备份当前用户的输入法设置，启用 Fcitx5 和微信输入法设备同步服务。检测到开发版时沿用其本地词库和配对。再次打开可恢复。',
                    '--ok-label=启用桌面输入法','--cancel-label=取消','--default-cancel']):
            return
        if not enable():
            return
    sp.call(['zenity','--info','--text=切换完成。请保存工作，注销并重新登录，让所有应用生效。'])

if __name__=='__main__':
    try:
        main()
    except Exception as e:
        sp.call(['zenity','--error','--no-markup','--text='+str(e)])
        sys.exit(1)
