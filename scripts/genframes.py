import gzip, re, sys, xml.etree.ElementTree as ET
SVG='http://www.w3.org/2000/svg'
ET.register_namespace('', SVG)
for p,u in [('xlink','http://www.w3.org/1999/xlink'),('sodipodi','http://sodipodi.sourceforge.net/DTD/sodipodi-0.dtd'),('inkscape','http://www.inkscape.org/namespaces/inkscape')]:
    ET.register_namespace(p,u)
import os
R=int(os.environ.get("R","18")); E=8
def frame(prefix,x0,y0,op,fill='currentColor',cls='ColorScheme-Background'):
    p=prefix+'-' if prefix else ''
    a=' class="%s" fill="%s" fill-opacity="%g"'%(cls,fill,op)
    X=[x0,x0+R,x0+R+E]; Y=[y0,y0+R,y0+R+E]; o=[]
    o.append('<path id="%stopleft" d="M%g %g A%g %g 0 0 1 %g %g V%g H%g Z"%s/>'%(p,X[0],Y[1],R,R,X[1],Y[0],Y[1],X[0],a))
    o.append('<path id="%stopright" d="M%g %g A%g %g 0 0 1 %g %g H%g Z"%s/>'%(p,X[2],Y[0],R,R,X[2]+R,Y[1],X[2],a))
    o.append('<path id="%sbottomleft" d="M%g %g H%g V%g A%g %g 0 0 1 %g %g Z"%s/>'%(p,X[0],Y[2],X[1],Y[2]+R,R,R,X[0],Y[2],a))
    o.append('<path id="%sbottomright" d="M%g %g H%g A%g %g 0 0 1 %g %g Z"%s/>'%(p,X[2],Y[2],X[2]+R,R,R,X[2],Y[2]+R,a))
    r=lambda n,x,y,w,h:'<rect id="%s%s" x="%g" y="%g" width="%g" height="%g"%s/>'%(p,n,x,y,w,h,a)
    o+=[r('top',X[1],Y[0],E,R),r('bottom',X[1],Y[2],E,R),r('left',X[0],Y[1],R,E),r('right',X[2],Y[1],R,E),r('center',X[1],Y[1],E,E)]
    return o
def process(src,dst,op,margin,thick=None):
    t=gzip.open(src).read() if src.endswith('z') else open(src,'rb').read()
    root=ET.fromstring(t)
    names=['topleft','top','topright','left','center','right','bottomleft','bottom','bottomright']
    kill=set(names)|{'mask-'+n for n in names}|{'hint-%s-%s'%(s,k) for s in ['top','bottom','left','right'] for k in ['margin','inset']}|{'thick-hint-%s-margin'%s for s in ['top','bottom','left','right']}|{'thick-center'}
    parent={c:p for p in root.iter() for c in p}
    for el in list(root.iter()):
        if el.get('id') in kill and el in parent:
            parent[el].remove(el)
    # find viewbox height to place new stuff below
    xs=[]
    W=float(re.sub('[^0-9.]','',root.get('width','400')) or 400); H=float(re.sub('[^0-9.]','',root.get('height','400')) or 400)
    y=H+20
    add=frame('',0,y,op)+frame('mask',80,y,1,'#000')
    # margin: um número (igual nos 4 lados) ou (laterais, cima/baixo)
    side, vert = margin if isinstance(margin, tuple) else (margin, margin)
    for k,s in enumerate(['top','bottom','left','right']):
        m = vert if s in ('top','bottom') else side
        add.append('<rect id="hint-%s-margin" x="%d" y="%g" width="%d" height="%d" fill="#f0f" fill-opacity="0"/>'%(s,160+k*12,y,m,m))
        if thick: add.append('<rect id="thick-hint-%s-margin" x="%d" y="%g" width="%d" height="%d" fill="#f0f" fill-opacity="0"/>'%(s,160+k*12,y+20,thick,thick))
    g=ET.fromstring('<g xmlns="%s">%s</g>'%(SVG,''.join(add)))
    for c in list(g): root.append(c)
    newH=y+2*R+E+10
    root.set('height',str(newH))
    vb=root.get('viewBox')
    if vb:
        v=vb.split(); root.set('viewBox','%s %s %s %g'%(v[0],v[1],v[2],newH))
    ET.ElementTree(root).write(dst,xml_declaration=True,encoding='utf-8')
D='/usr/share/plasma/desktoptheme/default/'; T=sys.argv[1]+'/'
process(D+'dialogs/background.svgz',T+'dialogs/background.svg',1.0,8)
process(D+'translucent/dialogs/background.svgz',T+'translucent/dialogs/background.svg',0.8,8)
# Dock: 8px em cima/embaixo e 1px nas laterais (os ícones já trazem folga lateral)
process(D+'widgets/panel-background.svgz',T+'widgets/panel-background.svg',1.0,(1,8),8)
process(D+'translucent/widgets/panel-background.svgz',T+'translucent/widgets/panel-background.svg',0.72,(1,8),8)
print('ok')
