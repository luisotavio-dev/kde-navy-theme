import sys, re, xml.etree.ElementTree as ET
SVG='http://www.w3.org/2000/svg'; ET.register_namespace('',SVG)
for p,u in [('xlink','http://www.w3.org/1999/xlink'),('sodipodi','http://sodipodi.sourceforge.net/DTD/sodipodi-0.dtd'),('inkscape','http://www.inkscape.org/namespaces/inkscape')]: ET.register_namespace(p,u)
R=int(__import__("os").environ.get("R","18")); SH=10; A=0.14; MARGIN=int(sys.argv[2]); INSET=int(sys.argv[3])
C=R+SH
def shadow(x0,y0):
    o=['<defs>']
    # radial for corners: center at arc center
    st='<stop offset="%g" stop-color="#000" stop-opacity="0"/><stop offset="%g" stop-color="#000" stop-opacity="%g"/><stop offset="%g" stop-color="#000" stop-opacity="%g"/><stop offset="1" stop-color="#000" stop-opacity="0"/>'%(R/C-0.0001,R/C,A,(R+SH*0.35)/C,A*0.45)
    for n,(cx,cy) in {'tl':(C,C),'tr':(0,C),'bl':(C,0),'br':(0,0)}.items():
        o.append('<radialGradient id="sg%s" gradientUnits="userSpaceOnUse" cx="%g" cy="%g" r="%g">%s</radialGradient>'%(n,cx,cy,C,st))
    sl='<stop offset="%g" stop-color="#000" stop-opacity="0"/><stop offset="%g" stop-color="#000" stop-opacity="%g"/><stop offset="%g" stop-color="#000" stop-opacity="%g"/><stop offset="1" stop-color="#000" stop-opacity="0"/>'
    lin=sl%(R/C-0.0001,R/C,A,(R+SH*0.35)/C,A*0.45)
    for n,(x1,y1,x2,y2) in {'t':(0,C,0,0),'b':(0,0,0,C),'l':(C,0,0,0),'r':(0,0,C,0)}.items():
        o.append('<linearGradient id="sg%s" gradientUnits="userSpaceOnUse" x1="%g" y1="%g" x2="%g" y2="%g">%s</linearGradient>'%(n,x1,y1,x2,y2,lin))
    o.append('</defs>')
    E=4
    def el(i,x,y,w,h,g): return '<g id="shadow-%s" transform="translate(%g,%g)"><rect x="0" y="0" width="%g" height="%g" fill="url(#sg%s)"/></g>'%(i,x,y,w,h,g)
    o+=[el('topleft',x0,y0,C,C,'tl'),el('top',x0+C,y0,E,C,'t'),el('topright',x0+C+E,y0,C,C,'tr'),
        el('left',x0,y0+C,C,E,'l'),'<rect id="shadow-center" x="%g" y="%g" width="%g" height="%g" fill-opacity="0"/>'%(x0+C,y0+C,E,E),el('right',x0+C+E,y0+C,C,E,'r'),
        el('bottomleft',x0,y0+C+E,C,C,'bl'),el('bottom',x0+C,y0+C+E,E,C,'b'),el('bottomright',x0+C+E,y0+C+E,C,C,'br')]
    for k,s in enumerate(['top','bottom','left','right']):
        o.append('<rect id="shadow-hint-%s-margin" x="%d" y="%g" width="%d" height="%d" fill-opacity="0"/>'%(s,x0+80+k*40,y0,MARGIN,MARGIN))
        o.append('<rect id="shadow-hint-%s-inset" x="%d" y="%g" width="%d" height="%d" fill-opacity="0"/>'%(s,x0+80+k*40,y0+40,INSET,INSET))
    return o
for f in sys.argv[1].split(','):
    root=ET.parse(f).getroot()
    parent={c:p for p in root.iter() for c in p}
    for el in list(root.iter()):
        i=el.get('id') or ''
        if (i.startswith('shadow-') or i in ('sl','sr','st','sb')) and el in parent: parent[el].remove(el)
    H=float(re.sub('[^0-9.]','',root.get('height')))
    g=ET.fromstring('<g xmlns="%s">%s</g>'%(SVG,''.join(shadow(0,H+10))))
    for c in list(g): root.append(c)
    nh=H+10+2*C+10; root.set('height',str(nh))
    vb=root.get('viewBox')
    if vb: v=vb.split(); root.set('viewBox','%s %s %s %g'%(v[0],v[1],v[2],nh))
    ET.ElementTree(root).write(f,xml_declaration=True,encoding='utf-8')
print('ok')
