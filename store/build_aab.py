import subprocess,zipfile,shutil,os
run=lambda *a:subprocess.run(a,check=True)
shutil.rmtree("build",ignore_errors=True); os.mkdir("build")
run("aapt2","compile","--dir","res","-o","build/res.zip")
run("aapt2","link","--proto-format","-o","build/proto.apk","-I",os.environ.get("ANDROID_JAR") or os.path.join(os.environ["ANDROID_HOME"],"platforms","android-35","android.jar"),
    "--manifest","AndroidManifest.xml","--min-sdk-version","34","--target-sdk-version","35","build/res.zip")
ver=b"1.17.2"
tool=b"\x12"+bytes([len(ver)])+ver
with zipfile.ZipFile("build/proto.apk") as src, zipfile.ZipFile("out/OrbitDashboard-store-unsigned.aab","w",zipfile.ZIP_DEFLATED) as out:
    out.writestr("BundleConfig.pb",b"\x0a"+bytes([len(tool)])+tool)
    for n in src.namelist():
        dst="base/manifest/AndroidManifest.xml" if n=="AndroidManifest.xml" else "base/"+n
        out.writestr(dst,src.read(n))
    for f in os.listdir("root/licenses"):
        out.write("root/licenses/"+f,"base/root/licenses/"+f)
