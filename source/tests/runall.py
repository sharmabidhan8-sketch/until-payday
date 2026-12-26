import subprocess as sp, time
srv = [sp.Popen(['python3', '-m', 'http.server', '8123'], cwd='/home/user/until-payday', stdout=open('srv.log', 'w'), stderr=sp.STDOUT),
       sp.Popen(['python3', '-m', 'http.server', '8124'], cwd='art', stdout=sp.DEVNULL, stderr=sp.DEVNULL)]
time.sleep(1)
for grp in (['t-au.js', 't-site.js', 't-flow.js'], ['t-rm.js', 't-zero.js', 't-ex2.js']):  # three at a time: more than that starves the 3D
    ts = {t: sp.Popen(['timeout', '58', 'node', t], stdout=sp.PIPE, stderr=sp.STDOUT, text=True) for t in grp}
    for t, p in ts.items():
        print('==', t)
        for l in p.communicate()[0].splitlines():
            if 'GPU' in l: continue
            if t == 't-flow.js' and not any(k in l for k in ('ERR', 'FAIL', 'PE', 'wiped')): continue
            print(l[:330 if t == 't-au.js' else 140])
for s in srv: s.terminate()
log = open('srv.log').read()
print('server saw POST:', 'POST' in log, '| saw message text:', 'Cafe' in log)
