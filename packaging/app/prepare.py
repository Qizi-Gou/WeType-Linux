import json
import os
from pathlib import Path
import subprocess as sp
import sys

data = Path(os.environ['XDG_DATA_HOME']) / 'fcitx5-wetypex'
state = Path(os.environ['XDG_STATE_HOME'])
log = (state / 'setup.log').open('a')
setup = 'fcitx5-wetypex-setup'
voice = 'fcitx5-wetypex-voice'
offline = os.environ['WETYPE_TRIAL'] == 'offline'

def run(*args):
    return sp.run(args, stdout=log, stderr=sp.STDOUT).returncode == 0

def model_ready():
    result = sp.run([voice, 'model', 'status', '--model', 'wetype'], stdout=sp.PIPE, stderr=log)
    return result.returncode == 0 and json.loads(result.stdout).get('ready')

def progress(text, *cmd):
    ui = sp.Popen(['zenity','--progress','--pulsate','--auto-close','--no-cancel',
                   '--title=微信输入法组件准备','--width=460','--text='+text], stdin=sp.PIPE)
    try:
        return run(*cmd)
    finally:
        ui.stdin.close()
        ui.wait()

def main():
    core = (data/'runtime/manifest.txt').is_file()
    model = offline and not model_ready()
    consent = data/'wetype-linux-consent-v1'
    if not consent.exists() or not core or model:
        notice = ('本程序是非官方 WeTypeX 适配版。首次使用需从腾讯下载约 662 MB 的微信输入法原版组件。'
                  '离线语音另需约 103 MB。下载会校验文件，组件只保存在当前用户目录。\n\n'
                  '请先阅读微信输入法许可协议及隐私说明（https://z.weixin.qq.com/）。确认已阅读并同意后继续。')
        if sp.call(['zenity','--question','--no-markup','--width=480','--title=微信输入法组件许可',
                    '--text='+notice,'--ok-label=同意并继续','--cancel-label=退出','--default-cancel']):
            return 2
        data.mkdir(exist_ok=True,parents=True)
        consent.touch()
    if not core and not progress('下载、校验并安装微信输入法组件，请稍候…',setup,'--download','--accept-upstream-license'):
        # Retry only a native self-test crash, using already verified local archives.
        if 'engine validation failed (exit 139)' not in Path(log.name).read_text(errors='replace'):
            return 1
        if not progress('组件已下载，正在重新验证输入引擎…', setup, '--update'):
            return 1
    if model and not progress('下载并校验离线语音模型…',voice,'model','install','--model','wetype','--accept-upstream-license'):
        return 1
    if not run(setup,'--check') and not run(setup,'--check'):
        return 1
    return 0

if __name__ == '__main__':
    try:
        sys.exit(main())
    except Exception:
        import traceback
        traceback.print_exc(file=log)
        sys.exit(1)
