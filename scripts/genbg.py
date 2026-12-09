import sys
R=18; E=8; M=10   # radius, edge/center tile, content margin
def frame(prefix, x0, y0, op, cls='ColorScheme-Background', fill='currentColor'):
    p=prefix+'-' if prefix else ''
    a=lambda: ' class="%s" fill="%s" fill-opacity="%g"'%(cls,fill,op)
    o=[]
    X=[x0, x0+R, x0+R+E]; Y=[y0, y0+R, y0+R+E]
    # corners as quarter circles
    o.append('<path id="%stopleft" d="M%g %g A%g %g 0 0 1 %g %g V%g H%g Z"%s/>'%(p,X[0],Y[1],R,R,X[1],Y[0],Y[1],X[0],a()))
    o.append('<path id="%stopright" d="M%g %g A%g %g 0 0 1 %g %g H%g Z"%s/>'%(p,X[2],Y[0],R,R,X[2]+R,Y[1],X[2],a()))
    o.append('<path id="%sbottomleft" d="M%g %g H%g V%g A%g %g 0 0 1 %g %g Z"%s/>'%(p,X[0],Y[2],X[1],Y[2]+R,R,R,X[0],Y[2],a()))
    o.append('<path id="%sbottomright" d="M%g %g H%g A%g %g 0 0 1 %g %g Z"%s/>'%(p,X[2],Y[2],X[2]+R,R,R,X[2],Y[2]+R,a()))
    r=lambda n,x,y,w,h: '<rect id="%s%s" x="%g" y="%g" width="%g" height="%g"%s/>'%(p,n,x,y,w,h,a())
    o+= [r('top',X[1],Y[0],E,R), r('bottom',X[1],Y[2],E,R), r('left',X[0],Y[1],R,E), r('right',X[2],Y[1],R,E), r('center',X[1],Y[1],E,E)]
    return o
def build(op):
    o=['<svg xmlns="http://www.w3.org/2000/svg" width="200" height="200">',
       '<style id="current-color-scheme" type="text/css">.ColorScheme-Background{color:#20232a}</style>']
    o+=frame('',0,0,op)
    o+=frame('mask',60,0,1,'ColorScheme-Background','#000')
    for k,n in enumerate(['top','bottom','left','right']):
        o.append('<rect id="hint-%s-margin" x="%d" y="120" width="%d" height="%d" fill="#f0f" fill-opacity="0"/>'%(n,k*15,M,M))
    o.append('</svg>')
    return '\n'.join(o)
open(sys.argv[1],'w').write(build(1.0))
open(sys.argv[2],'w').write(build(0.78))
