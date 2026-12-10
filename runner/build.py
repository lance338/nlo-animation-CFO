import base64, json, glob, os
t=open('template.html').read()
lib=open('../node_modules/lottie-web/build/player/lottie_light.min.js').read().replace('</script','<\\/script')
def uri(p):
    m='image/jpeg' if p.endswith('.jpg') else 'image/webp' if p.endswith('.webp') else 'image/svg+xml' if p.endswith('.svg') else 'image/png'
    return f"data:{m};base64,"+base64.b64encode(open(p,'rb').read()).decode()
art={os.path.splitext(os.path.basename(p))[0]:uri(p) for p in sorted(glob.glob('art/*')) if not p.endswith('.json')}
tpl=open('art/templates.json').read()
slots=json.load(open('sounds/sounds.json'))
snd=json.dumps({'slots':slots,'data':{o['id']:base64.b64encode(open('sounds/'+o['file'],'rb').read()).decode() for s in slots for o in s['opts']}})
lot={os.path.basename(p)[:-5]:json.load(open(p)) for p in glob.glob('lottie/*.json')}
out=t.replace('/*LOTTIE_LIB*/',lib).replace('/*ART*/',json.dumps(art)).replace('/*TPL*/',tpl).replace('/*SND*/',snd).replace('/*LOTTIES*/',json.dumps(lot,separators=(',',':')))
open('index.html','w').write(out); print(len(out)//1024,'KB')
