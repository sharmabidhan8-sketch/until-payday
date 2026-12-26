import subprocess as sp, time, os, urllib.request, sys
env={**os.environ,'OUT':'site-t/','FB':'{"key":"demo-key","project":"demo-payday"}'}
sp.run(['python3','css4.py'],check=True);sp.run(['python3','build4.py'],check=True,env=env)
js=open('site-t/app.js').read()
sp.run(['node','--check','--input-type=module'],input=js,text=True,check=True) if False else None
em=sp.Popen(['npx','firebase','emulators:start','--project','demo-payday','--only','auth,firestore'],cwd='emu',stdout=open('emu.log','w'),stderr=sp.STDOUT,start_new_session=True)
sv=sp.Popen(['python3','-m','http.server','8125'],cwd='site-t',stdout=sp.DEVNULL,stderr=sp.DEVNULL)
o=urllib.request.build_opener(urllib.request.ProxyHandler({}))
for i in range(50):
    try:o.open('http://127.0.0.1:8080/',timeout=2);o.open('http://127.0.0.1:9099/',timeout=2);break
    except Exception:time.sleep(.6)
print('up',i)
try:print(sp.run(['timeout','75','node',sys.argv[1] if len(sys.argv)>1 else 't-acc.js'],capture_output=True,text=True).stdout[:7000])
finally:sv.terminate();os.killpg(em.pid,15)
