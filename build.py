import base64, json, glob, os
t=open('template.html').read()
lib=open('node_modules/lottie-web/build/player/lottie_light.min.js').read().replace('</script','<\\/script')
def uri(p): 
    m='image/jpeg' if p.endswith('.jpg') else 'image/svg+xml' if p.endswith('.svg') else 'image/png'
    return f"data:{m};base64,"+base64.b64encode(open(p,'rb').read()).decode()
art={n:uri(f'art/{f}') for n,f in {'bg':'bg.jpg','top':'top.png','pin':'pin.png','glow':'glow.png','bat':'bat.png','coin':'coin.svg','item1':'item1.png','item2':'item2.png','item3':'item3.png','item4':'item4.png','item6':'item6.png'}.items()}
lot={os.path.basename(p)[:-5]:json.load(open(p)) for p in glob.glob('lottie/*.json')}
out=t.replace('/*LOTTIE_LIB*/',lib).replace('/*ART*/',json.dumps(art)).replace('/*LOTTIES*/',json.dumps(lot,separators=(',',':')))
open('index.html','w').write(out); print(len(out)//1024,'KB')
