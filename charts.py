"""Editorial SVG charts for the Taza Dubai Affordability Index."""
import math
from xml.sax.saxutils import escape

NAVY, TEAL, RUST, MUTED, LINE = '#10284c','#007763','#b84a1f','#475e73','#d4dfe4'
MON = 'Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec'.split()


def label(month):
    return MON[int(month[5:])-1] + ' ' + month[:4]


class Chart:
    def __init__(self, section, title, note):
        self.items = ['<svg width="1120" height="658" viewBox="0 0 1120 658" '
                      'xmlns="http://www.w3.org/2000/svg" role="img" '
                      'font-family="Arial, Helvetica, sans-serif">',
                      f'<title>{escape(title)}</title><desc>{escape(note)}</desc>',
                      '<rect width="1120" height="658" fill="white"/>']
        self.rect(46,32,30,6,TEAL)
        self.text(90,42,section.upper(),17,TEAL,700)
        self.text(46,96,title,37,NAVY,700)
        self.text(46,135,note,22,MUTED)

    def rect(self,x,y,w,h,c):
        self.items.append(f'<rect x="{x:.2f}" y="{y:.2f}" width="{w:.2f}" height="{h:.2f}" fill="{c}"/>')

    def text(self,x,y,s,size=20,color=NAVY,weight=400,align='start'):
        self.items.append(f'<text x="{x:.2f}" y="{y:.2f}" text-anchor="{align}" '
                          f'font-size="{size}" font-weight="{weight}" fill="{color}">{escape(str(s))}</text>')

    def line(self,x1,y1,x2,y2,color=LINE,width=1,dash=''):
        attr = f' stroke-dasharray="{dash}"' if dash else ''
        self.items.append(f'<line x1="{x1:.2f}" x2="{x2:.2f}" y1="{y1:.2f}" y2="{y2:.2f}" '
                          f'stroke="{color}" stroke-width="{width}"{attr}/>')

    def series(self,points,color):
        pts = ' '.join(f'{x:.2f},{y:.2f}' for x,y in points)
        self.items.append(f'<polyline points="{pts}" stroke="{color}" fill="none" '
                          'stroke-linecap="round" stroke-linejoin="round" stroke-width="5"/>')
        for i,(x,y) in enumerate(points):
            r = 7 if i == len(points)-1 else 4
            self.items.append(f'<circle cx="{x:.2f}" cy="{y:.2f}" r="{r}" fill="{color}"/>')

    def finish(self,source):
        self.line(46,592,1074,592)
        self.text(46,631,'Taza · taza.ae',21,NAVY,700)
        self.text(1074,630,source,18,MUTED,400,'end')
        return '\n'.join(self.items+['</svg>',''])


def timeline(data, compare):
    if compare:
        keys = [('new_keep_up_pct','New leases',TEAL),('renew_keep_up_pct','Renewals',RUST)]
        data = [r for r in data if r[keys[0][0]] is not None][-24:]
        c = Chart('Dubai   /   Salary scenarios', 'How much of a pay rise keeps pace with rent?',
                  'Change in pay needed to keep rent at the same share of income as a year earlier.')
        target, suffix = 3, '%'
    else:
        keys = [('affordability_index','New lease',TEAL)]
        data = data[-24:]
        c = Chart('Taza Dubai Affordability Index', 'Can AED 18,000 a month cover a one-bedroom flat?',
                  'A budget of 30% of pay covers the modelled rent on a new lease at 100 points.')
        target, suffix = 100, ''
    for j,(k,name,col) in enumerate(keys):
        x = 48 + 275*j
        c.line(x,178,x+32,178,col,5)
        c.text(x+44,185,f"{name}   {data[-1][k]:.2f}{suffix}",21,col,700)
    c.line(612,178,654,178,NAVY,2,'6 4')
    c.text(668,185,'Illustrative 3% pay rise' if compare else '100 points · budget met exactly',20)
    values = [r[k] for k,_,_ in keys for r in data] + [target]
    step = next(s for s in (.25,.5,1,2,3,4,5,10,20,50,100,200) if max(values)-min(values)<=6*s)
    low = math.floor((min(values)-.05*step)/step)*step
    high = math.ceil((max(values)+.05*step)/step)*step
    x = lambda i: 112 + i/(len(data)-1)*908
    y = lambda val: 520 - (val-low)/(high-low)*295
    for j in range(1+round((high-low)/step)):
        val = low+j*step
        c.line(104,y(val),1030,y(val))
        c.text(90,y(val)+7,f'{val:g}{suffix}',19,MUTED,400,'end')
    c.line(104,y(target),1030,y(target),NAVY,2,'6 5')
    for j in range(6):
        i = round(j*(len(data)-1)/5)
        c.text(x(i),560,label(data[i]['month']),19,MUTED,400,'middle')
    for k,name,col in keys:
        c.series([(x(j),y(r[k])) for j,r in enumerate(data)],col)
    return c.finish('DDSE · Units, new and renewed · matching pay growth, year on year' if compare
                    else 'DDSE · Units, new leases  /  DLD · Ejari  /  Taza budget model')


def variants(rows):
    last = rows[-1]['month']
    chosen = {r['variant']:r['margin_aed_year'] for r in rows if r['month']==last}
    c = Chart('Dubai   /   Sample sensitivity', 'What changes when the lease sample changes?',
              f'{label(last)} · annual budget less modelled one-bedroom rent, in AED. Budget held at AED 64,800.')
    labels = [('person_tenants','Individual tenants only'),('base','All eligible leases'),('typical_floor_area','Floor area · 5th–95th pct.')]
    extent = max(1,max(abs(chosen[k]) for k,_ in labels))
    x0 = 680
    c.text(x0-20,206,'Shortfall',20,RUST,700,'end')
    c.text(x0+20,206,'Surplus',20,TEAL,700)
    for i,(key,name) in enumerate(labels):
        y = 267+i*96
        val = chosen[key]
        width = abs(val)/extent*228
        color = TEAL if val>=0 else RUST
        c.text(46,y+7,name,22,NAVY,700 if key=='base' else 400)
        c.rect(x0 if val>=0 else x0-width,y-21,width,42,color)
        c.text(x0+(width+14)*(1 if val>=0 else -1),y+8,f'{val:+,.0f}',24,color,700,'start' if val>=0 else 'end')
    c.line(x0,220,x0,497,NAVY,2)
    c.text(x0,523,'0',18,MUTED,400,'middle')
    c.text(46,562,'Each sample sets a different annual median. All follow the same monthly rent index.',21,MUTED)
    return c.finish('DLD · Ejari  /  Taza rent and salary study  /  DDSE · Units, new leases')


def quartiles(annual):
    c = Chart('Dubai   /   Registered new one-bedroom leases', 'A steady median hides two different moves',
              'Annual rent in AED, by contract start date. The line spans the middle half of leases.')
    scale = lambda amount: 300 + (amount - 35000)/55000*720
    for i in range(40000,90000,10000):
        x = scale(i)
        c.line(x,214,x,495)
        c.text(x,526,f'{i:,}',19,MUTED,400,'middle')
    data = [r for r in annual if r['size']=='1br']
    for j,r in enumerate(data):
        a,b,d = [int(r[k]) for k in ('p25_aed_year','median_aed_year','p75_aed_year')]
        y = 250+j*105
        c.text(46,y+7,'Year to ' + label(r['period_end'][:7]),21,NAVY,700)
        c.line(scale(a),y,scale(d),y,TEAL,7)
        for amt in (a,b,d):
            x = scale(amt)
            if amt==b:
                c.items.append(f'<circle cx="{x:.2f}" cy="{y}" r="10" fill="{RUST}" stroke="white" stroke-width="2"/>')
            else:
                c.line(x,y-10,x,y+10,TEAL,4)
            c.text(x,y-23,f'{amt:,}',21,RUST if amt==b else TEAL,700,'middle')
    c.text(46,567,'Orange marks the median. The endpoints show the lower and upper quartiles.',20,MUTED)
    return c.finish('Dubai Land Department · Ejari  /  Taza · annual rent tables')


def render(data, tests, annual):
    return {'chart.svg':timeline(data,False),'pay.svg':timeline(data,True),'sample.svg':variants(tests),
            'leases.svg':quartiles(annual)}
