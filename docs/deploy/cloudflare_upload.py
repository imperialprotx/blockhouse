"""usage: cfup.py <folder> <account> <upload jwt> <buckets json>. Sends files to Cloudflare, prints the completion token."""
import sys,json,os,hashlib,base64,subprocess,tempfile
D,acc,jwt,bk=sys.argv[1:5]
T={'.html':'text/html','.png':'image/png','.txt':'text/plain','.xml':'application/xml'}
H={hashlib.sha256(open(os.path.join(D,f),'rb').read()).hexdigest()[:32]:f for f in os.listdir(D)}
with tempfile.TemporaryDirectory() as t:
    for b in json.loads(bk):
        a=['curl','-sS','-m','60','-X','POST',f'https://api.cloudflare.com/client/v4/accounts/{acc}/workers/assets/upload?base64=true','-H','Authorization: Bearer '+jwt]
        for h in b:
            f=H[h];p=os.path.join(t,h);open(p,'wb').write(base64.b64encode(open(os.path.join(D,f),'rb').read()))
            a+=['-F',f'{h}=@{p};type={T[os.path.splitext(f)[1]]};filename={h}']
        r=json.loads(subprocess.run(a,capture_output=True,text=True).stdout)
        print([H[h] for h in b],r['success'],r.get('errors'))
        if (r.get('result') or {}).get('jwt'): print('DONE',r['result']['jwt'])
