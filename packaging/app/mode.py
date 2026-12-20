import json,os,pathlib
p=pathlib.Path(os.environ['XDG_CONFIG_HOME'])/'fcitx5/wetypex.json'
d=json.loads(p.read_text())
d.update(default_language='chinese',shift_switch=False,ctrl_switch=False,standalone=False,voice_provider=d.get("voice_provider","local"),voice_smart_polish=True,voice_copy_to_clipboard=False,auto_update=False)
tmp=p.with_suffix('.tmp')
tmp.write_text(json.dumps(d,ensure_ascii=False))
tmp.replace(p)
