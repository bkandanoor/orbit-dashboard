# Builds the Play bundle (unsigned): store/work/out/OrbitDashboard-store-unsigned.aab
# It copies the face, swaps brand names for generic words, then packages it.
import os, shutil, subprocess, sys
os.chdir(os.path.dirname(os.path.abspath(__file__)))
W = "store/work"
shutil.rmtree(W, ignore_errors=True); os.makedirs(W + "/out")
shutil.copytree("res", W + "/res"); shutil.copytree("store/root", W + "/root")
for f in ("render.py", "icons.py"): shutil.copy(f, W)
for f in ("AndroidManifest.xml", "build_aab.py"): shutil.copy("store/" + f, W)
s = open("gen.py", encoding="utf-8").read()
for a, b in (('"SPOTIFY"', '"MUSIC"'), ('"WHATSAPP"', '"CHAT"'), ('"Google Home"', '"Smart home"'),
             ('"opt_music":"Spotify"', '"opt_music":"Music"'), ('"opt_wa":"WhatsApp"', '"opt_wa":"Chat"')):
    s = s.replace(a, b)
open(W + "/gen.py", "w", encoding="utf-8").write(s)
for cmd in (["gen.py"], ["icons.py"], ["render.py", "res/drawable-nodpi/preview.png"], ["build_aab.py"]):
    subprocess.run([sys.executable] + cmd, cwd=W, check=True)
print("Built", W + "/out/OrbitDashboard-store-unsigned.aab")
