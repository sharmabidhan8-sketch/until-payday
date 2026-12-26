import subprocess as sp, time, os, sys
env={**os.environ,'OUT':'site-t/','FB':'{"url":"https://api.test"}'}
sp.run(['python3','css4.py'],check=True);sp.run(['python3','build4.py'],check=True,env=env)
em=sp.Popen(['node','dev.mjs'],cwd='srv',stdout=sp.PIPE,stderr=open('srv.err','w'),text=True)
print(em.stdout.readline().strip())
sv=sp.Popen(['python3','-m','http.server','8125'],cwd='site-t',stdout=sp.DEVNULL,stderr=sp.DEVNULL)
time.sleep(1)
try:print(sp.run(['timeout','75','node','t-acc.js'],capture_output=True,text=True).stdout[:8000])
finally:sv.terminate();em.terminate()
