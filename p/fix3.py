s=open('cast2.py').read()
s=s.replace('and thin, clean, double lines of red and cyan light run along their edges."','and thin, clean, double lines of red and cyan light run along their edges. Thin black and white cables run through it like nerves and puppet strings. This is serious, cold psychological horror, like a nightmare on a broken screen: never funny, never cute, never a costume, never simply an animal head on a human body."',1)
s=s.replace("ids['real/'+i]","ids['real/'+i.replace('_b','')]")
open('cast2.py','w').write(s)
