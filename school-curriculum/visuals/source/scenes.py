"""Draw original isometric classroom models and short, single-play GIFs."""
from dataclasses import dataclass
from pathlib import Path
from random import Random

from PIL import Image, ImageColor, ImageDraw, ImageFont

SIZE = (672, 416)
FONT = '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
INK = '#153640'
SKIN = ('#7c462e', '#b67448', '#ce9564')
MARKS = ((2.05, 3.75), (5.35, 3.75), (8.65, 3.75))

@dataclass(frozen=True)
class Case:
    site: str
    terrain: str
    objects: tuple[str, str, str]
    labels: tuple[str, str, str]
    reading: str


CASES = {
    1: Case('Bahamas · ferry dock', 'coast', ('boat', 'records', 'desk'),
        ('Ferry trip', 'Time records', 'Delay estimate'),
        'Find the ferry, the pile of trip records and the dispatcher’s desk. Earlier delays can shape the estimate for the next trip. The printed timetable stays fixed.'),
    2: Case('Dominica · hillside rain gauge', 'hill', ('gauge', 'records', 'bars'),
        ('Measure rain', 'Record a value', 'Plot the rows'),
        'The gauge feeds a record sheet and the measured rows feed the plot. A blank row leaves a gap. A measured zero belongs on the plot.'),
    3: Case('Trinidad and Tobago · fruit packing', 'yard', ('fruit', 'camera', 'sorter'),
        ('Keep the fruit fixed', 'Change the light', 'Compare flags'),
        'Follow the fruit from the crate past the camera to the sorting tray. Changing the light can change the reading while the fruit stays the same.'),
    4: Case('Jamaica · hotel notice desk', 'town', ('notice', 'desk', 'stamp'),
        ('Read the dated notice', 'Check the reply', 'Verify or refer'),
        'Start at the noticeboard. Bring the draft to the desk and check its details against the source before a member of staff shares it.'),
    5: Case('Saint Kitts and Nevis · water service', 'town', ('phone', 'counter', 'tank'),
        ('Make a request', 'Review the case', 'Arrange delivery'),
        'The phone and in-person counter give residents two ways to reach the same queue. Staff can check a disputed delivery before it reaches the truck.'),
    6: Case('Saint Vincent and the Grenadines · school route', 'road', ('van', 'barrier', 'desk'),
        ('Trace the trip', 'Check the closed road', 'Ask a dispatcher'),
        'The barrier marks a road closure. Trace when the rule would send the school van’s case to the dispatcher and ask what a missed closure would cost.'),
    7: Case('Puerto Rico and Dominican Republic · freight', 'coast', ('crates', 'clock', 'desk'),
        ('Available freight records', 'Decision time', 'Dispatcher review'),
        'The clock separates the information staff have at dispatch from later arrival records. A score must use the fields available before the decision.'),
    8: Case('Belize, Guyana and Suriname · river monitoring', 'river', ('gauge', 'pump', 'scatter'),
        ('Measure rainfall', 'Read river and pump logs', 'Plot matched rows'),
        'Compare observations from the same site and period. Rain can affect both river height and pump use, so a pattern in the plot needs an explanation.'),
    9: Case('Belize and Saint Lucia · field inspection', 'field', ('leaves', 'split', 'sorter'),
        ('Record leaf features', 'Hold out a batch', 'Score on reserved leaves'),
        'Separate whole batches before fitting the leaf rule. Use the same reserved leaves to test the classifier and the majority-label rule.'),
    10: Case('Haiti and Guadeloupe · service calls', 'town', ('phone', 'matrix', 'counter'),
        ('Take a call', 'Count the four outcomes', 'Review queues by group'),
        'Cross the actual urgency with the model flag. Staff need the counts behind each rate before they decide whose calls get missed.'),
    11: Case('Dominican Republic and Curaçao · visitor notices', 'town', ('notice', 'translate', 'stamp'),
        ('Open the dated notice', 'Compare both replies', 'Check the same fact'),
        'The two reply boards answer equivalent questions. Check both against the same source fact and record when a reply should refer to staff.'),
    12: Case('Barbados · school water loss', 'school', ('tap', 'records', 'compare'),
        ('Read the school meter', 'Reserve the test period', 'Compare with the manual check'),
        'Use the meter records to set up a simple manual check and a candidate method. Score both on the same reserved period.'),
    13: Case('Turks and Caicos · visitor routing', 'coast', ('route', 'network', 'desk'),
        ('Draw the journey links', 'Trace the model score', 'Hand off the decision'),
        'The route links show how stops connect. Follow data into the model, then follow its score to the person who reviews the route choice.'),
    14: Case('Cayman Islands · marine alerts', 'coast', ('buoy', 'matrix', 'bars'),
        ('Count observed events', 'Cross alerts with events', 'Explain a rate'),
        'A buoy can send a score to an alert rule. Count actual events and issued alerts separately to see why precision and recall can differ.'),
    15: Case('Guyana and French Guiana · river transport', 'river', ('boat', 'split', 'stamp'),
        ('Group trips by vessel', 'Choose on validation', 'Open the test once'),
        'The coloured trays keep related trips together. Choose the rule using validation results while the test tray stays closed.'),
    16: Case('Trinidad and Tobago and Panama · service desks', 'town', ('counter', 'compare', 'phone'),
        ('Read a service decision', 'Compare group outcomes', 'Send an appeal for review'),
        'The customer receives a decision. Check who bears the errors and trace how staff can correct a decision after an appeal.'),
    17: Case('Aruba and Bonaire · guest information', 'lab', ('tokens', 'network', 'notice'),
        ('Split the text into tokens', 'Weight values with attention', 'Verify the answer'),
        'The token blocks feed a model layer. Follow the output to the dated notice to check a generated claim before it reaches a visitor.'),
    18: Case('Colombia, Jamaica and Saint Martin · trial review', 'coast', ('crates', 'compare', 'switch'),
        ('Prepare the trial record', 'Compare sites and errors', 'Rehearse the fallback'),
        'Keep the baseline and model results side by side. The switch represents the agreement to fall back to the manual process if the trial crosses its stop condition.'),
    19: Case('Bahamas and Barbados · repeat ferry trips', 'coast', ('fleet', 'bars', 'switch'),
        ('Group trips by vessel', 'Check weekly counts', 'Follow the review rule'),
        'Repeated trips from the same vessel travel together in the resample. Check the weekly denominator before deciding whether the review rule has been met.'),
}

PALETTES = {
    'coast': ('#afe3e8', '#f5ecce', '#4eb8ca', '#2198ad', '#dfbe88', '#9a7951'),
    'hill':  ('#b9e2dc', '#fcf3cb', '#7fc394', '#62a87c', '#a3c16c', '#507d59'),
    'yard':  ('#c7e1f0', '#fbebcf', '#b4cdda', '#9dbecf', '#e8be87', '#93675b'),
    'town':  ('#bfdde7', '#fce7cf', '#90c4bc', '#75b4ad', '#dabd94', '#956f5a'),
    'road':  ('#bfe2e3', '#f6eccd', '#86c594', '#69ad7d', '#d7c697', '#786b5b'),
    'river': ('#b9dde6', '#e1ebcf', '#8dc6b1', '#78b8a3', '#acbf83', '#66806a'),
    'field': ('#d1e7d3', '#fff1c8', '#91c599', '#74b483', '#c8bc81', '#6e8257'),
    'school':('#c9dfee', '#f4e8d4', '#a9cdbf', '#93bcaf', '#d0bc99', '#826c61'),
    'lab':   ('#c8dbef', '#ece4f3', '#b2c5db', '#9cb4ce', '#cbbdd9', '#7e648a'),
}
STAGE = ('#da713d', '#007770', '#533f83')

def shade(color, factor):
    return tuple(max(0, min(255, round(c * factor))) for c in ImageColor.getrgb(color))

def project(x, y, z=0):
    return round(305 + (x-y)*24), round(110 + (x+y)*12 - z*23)

class Diorama:
    def __init__(self, case, seed):
        sky, ground, base, side, path, trim = PALETTES[case.terrain]
        self.random = Random(seed)
        self.boxes = []
        self.case = case
        self.im = Image.new('RGB', SIZE)
        self.draw = ImageDraw.Draw(self.im)
        top, bottom = ImageColor.getrgb(sky), ImageColor.getrgb(ground)
        for y in range(SIZE[1]):
            mix = y / (SIZE[1]-1)
            self.draw.line((0,y,SIZE[0],y), fill=tuple(round(a+(b-a)*mix) for a,b in zip(top,bottom)))
        self.draw.ellipse((72, 223, 600, 375), fill=shade(ground,.94))
        self.tile_floor(base, side, path, trim)
        self.backdrop(case.terrain)
        self.finish()
        for i, (x,y) in enumerate(MARKS):
            self.draw_box(x-.93,y-.78,0,1.86,1.68,.19,STAGE[i])
            self.draw_box(x-.8,y-.66,.19,1.6,1.4,.10,'#f2e2c6')
            self.prop(case.objects[i], x,y,.29)
            self.finish(stacked=True)
        self.person(2.28,5.95,'#fad16b',1)
        self.person(8.95,5.66,'#318c93',0)
        self.finish(stacked=True)

    def draw_box(self, x,y,z,w,d,h,color):
        a,b,c,e = (project(*p) for p in ((x,y,z+h),(x+w,y,z+h),(x+w,y+d,z+h),(x,y+d,z+h)))
        r,s,t = (project(*p) for p in ((x+w,y,z),(x+w,y+d,z),(x,y+d,z)))
        self.draw.polygon([b,c,s,r], fill=shade(color,.66))
        self.draw.polygon([e,c,s,t], fill=shade(color,.83))
        self.draw.polygon([a,b,c,e], fill=shade(color,1.08))

    def box(self, *piece):
        self.boxes.append(piece)

    def tile_floor(self, base, side, path, trim):
        for x in range(11):
            for y in range(8):
                self.draw_box(x,y,-.55,1,1,.55,shade_as_hex(side, .93 + ((x+y)%3)*.03))
        for x in range(11):
            for y in range(8):
                land = y < 2 or y >= 5 or self.case.terrain not in ('coast','river')
                decorate = path if (y == 4 or y == 5) and land else base
                surface = shade(decorate,.92+self.random.randrange(0,16)/100)
                pts = [project(x,y),project(x+1,y),project(x+1,y+1),project(x,y+1)]
                self.draw.polygon(pts,fill=surface)
                if not land and (x+y)%3==0:
                    self.draw.line([project(x+.2,y+.7,.01), project(x+.58,y+.7,.01)], fill='#a1e0e2',width=2)
        for x in range(11):
            self.draw.line([project(x,8,-.05),project(x+1,8,-.05)],fill=shade(trim,.82),width=2)

    def house(self, x,y,color):
        self.box(x,y,0,1.62,1.3,1.52,color)
        self.box(x-.10,y-.10,1.52,1.82,1.50,.2,'#a7533a')
        self.box(x+.12,y+.08,1.72,1.4,1.16,.22,'#ca6b4d')
        self.box(x+.35,y+.25,1.94,.94,.80,.16,'#e88a65')
        for dx in (.18,.97):
            self.box(x+dx,y+1.3,.76,.40,.03,.48,'#214d58')
            self.box(x+dx,y+1.33,.92,.40,.015,.065,'#d7f0db')
        self.box(x+.63,y+1.30,.06,.34,.03,.58,'#374e56')

    def tree(self, x,y,z=0, h=.95):
        self.box(x+.1,y+.05,z,.24,.24,h,'#875532')
        self.box(x-.32,y-.27,z+h,.9,.88,.26,'#429967')
        self.box(x-.18,y-.15,z+h+.26,.63,.66,.28,'#6bab54')
        self.box(x+.04,y+.05,z+h+.54,.22,.24,.15,'#91b968')

    def backdrop(self, name):
        if name in ('hill','field','river'):
            for i in range(6):
                height = .32 + (i % 3) * .32
                self.box(.25 + i*1.65,.17,0,1.32,1.34,height,'#729658')
                self.tree(.84+i*1.65,.92,height,.79)
            if name == 'field':
                for i in range(5):
                    self.box(1+i*1.8,6.96,0,1.28,.55,.14,'#836249')
                    for j in (.1,.5,.9):
                        self.box(1+i*1.8+j,7.06,.14,.23,.28,.37,'#388e56')
        elif name == 'lab':
            for i in range(4):
                self.box(.6+i*2.65,.24,0,1.92,1.16,.73,'#8085a7')
                self.box(.72+i*2.65,.35,.74,1.6,.08,.79,'#244b69')
                self.box(.87+i*2.65,.45,.86,1.28,.025,.48,'#70c9cc')
        else:
            for i,c in enumerate(('#f3b357','#e97567','#8ec9bc','#f5cf7a')):
                self.house(.5+i*2.6,.20,c)
            self.tree(.45,6.4)
            self.tree(10.62,5.88)
        if name == 'road':
            for x in range(11):
                self.box(x,5.0,0,1,.68,.025,'#677581')
                self.box(x+.22,5.30,.025,.45,.065,.015,'#ffe69e')
        if name == 'school':
            self.box(5.05,.1,2.10,1.14,.12,.27,'#ffe7b2')

    def person(self, x,y,shirt,skin):
        self.box(x-.19,y-.14,0,.15,.34,.39,'#30435f')
        self.box(x+.07,y-.14,0,.15,.34,.39,'#30435f')
        self.box(x-.24,y-.16,.39,.50,.36,.43,shirt)
        self.box(x-.41,y-.05,.43,.15,.26,.38,SKIN[skin])
        self.box(x+.27,y-.05,.43,.15,.26,.38,SKIN[skin])
        self.box(x-.17,y-.12,.82,.35,.31,.34,SKIN[skin])
        self.box(x-.2,y-.16,1.12,.42,.38,.15,'#342638')
        self.box(x-.115,y+.198,.955,.058,.016,.048,'#232c3a')
        self.box(x+.07,y+.198,.955,.058,.016,.048,'#232c3a')

    def prop(self, key, x, y, z):
        def block(a,b,c,w,d,h,t):
            self.box(x+a,y+b,z+c,w,d,h,t)
        def pair(label_a='#ee8f55', label_b='#5db3a6'):
            for i,color in enumerate((label_a,label_b)):
                block(-.58+i*.65,-.38,0,.54,.81,.44,color)
                block(-.52+i*.65,-.31,.44,.42,.14,.12,'#f6e9bb')
        teal, gold, blue = '#1f7e83','#edb748','#367ba1'
        paper = '#f8e9be'
        if key in ('boat','fleet','van'):
            color = '#e67c53' if key != 'van' else gold
            block(-.76,-.40,0,1.52,.78,.25,color)
            block(-.68,-.36,.25,1.36,.70,.14,paper)
            block(-.37,-.26,.39,.78,.54,.47,teal)
            block(-.46,-.32,.85,.94,.67,.14,paper)
            if key == 'fleet':
                block(.30,.37,.04,.58,.38,.25,blue)
                block(.36,.4,.30,.37,.31,.25,paper)
            if key == 'van':
                for off in (-.52,.4):
                    block(off,.39,-.04,.21,.16,.22,INK)
        elif key in ('gauge','buoy','tap','pump'):
            block(-.43,-.38,0,.86,.77,.13,blue)
            block(-.12,-.1,.13,.23,.22,.76,teal)
            block(-.33,-.27,.82,.64,.55,.30,paper)
            block(-.25,-.21,1.12,.49,.41,.12,blue)
            if key == 'pump':
                block(-.56,-.45,0,1.12,.9,.59,'#dd8060')
            if key == 'tap':
                block(.1,-.1,.67,.49,.21,.18,teal)
                block(.43,-.10,.51,.16,.21,.21,teal)
            if key == 'buoy':
                block(-.52,-.44,.12,1.03,.90,.29,'#f19b3d')
        elif key in ('desk','counter','stamp','phone','switch'):
            block(-.67,-.44,0,1.34,.87,.45,teal if key!='switch' else '#6c619b')
            block(-.74,-.49,.45,1.48,.96,.12,paper)
            if key in ('desk','counter','phone'):
                block(-.27,-.28,.58,.68,.11,.51,INK)
                block(-.20,-.16,.65,.54,.021,.35,'#80d2ce')
                block(.39,.05,.57,.24,.25,.12,gold)
            else:
                block(-.36,-.17,.57,.74,.46,.15,'#e08c4b')
                block(-.17,-.10,.72,.32,.31,.27,blue if key=='stamp' else '#5a4683')
        elif key in ('camera','clock','notice','translate','barrier'):
            count = 2 if key=='translate' else 1
            width = .64 if count==2 else 1.20
            for i in range(count):
                a = -.60 + i*.67
                block(a+width*.43,-.18,0,.16,.20,.58,teal)
                block(a,-.23,.52,width,.22,.69,blue if key=='camera' else gold if key=='barrier' else INK)
                block(a+.09,.0,.61,width-.18,.024,.50,'#83ced9' if key=='camera' else paper)
                for j,dx in enumerate((.11,.18,.11)):
                    block(a+.15+dx*.12,.027,.72+j*.11,width*.54,.018,.035,teal if j!=1 else '#c77853')
        elif key in ('fruit','leaves','crates','tank'):
            pair()
            for i,color in enumerate(('#f6a139','#e86457','#4ea46f','#b3cb60')):
                block(-.53+(i%2)*.66,-.18+i//2*.20,.47,.31,.24,.21,color)
            if key=='tank':
                block(-.34,-.28,.43,.66,.68,.62,blue)
                block(-.26,-.21,1.05,.51,.52,.14,'#73c6ce')
        elif key in ('records','tokens'):
            for i,color in enumerate((teal,paper,blue,gold)):
                block(-.68+i*.30,-.37+i*.13,.04+i*.08,.48,.60,.10,color)
            if key=='tokens':
                for i,c in enumerate(('#dd815a', '#61bba9','#9e86be')):
                    block(-.59+i*.46,-.31,.45,.34,.39,.30,c)
        elif key in ('sorter','split'):
            pair('#688eb7','#b47c64')
            if key=='split':
                block(-.02,.40,0,.68,.31,.23,'#6a578c')
        elif key in ('bars','scatter','matrix','compare'):
            block(-.69,-.43,0,1.38,.85,.15,INK)
            heights = {'bars':(.42,.77,1.1), 'compare':(.73,.56,.98), 'matrix':(.85,.46,.63), 'scatter':(.63,.42,.94)}[key]
            for i,(h,c) in enumerate(zip(heights,('#ef9e58','#67c2b1','#9683b7'))):
                block(-.57+i*.4,-.27,.15,.28,.47,h,c)
            if key=='matrix':
                block(.25,.22,.15,.31,.15,.29,blue)
        elif key in ('network','route'):
            for i,c in enumerate(('#ef9e58','#74c3b0','#a891c5')):
                block(-.61+i*.45,-.34+(i%2)*.49,.02,.36,.36,.52+(i%2)*.25,c)
                if i<2: block(-.30+i*.45,-.03,.10,.22,.095,.12,INK)
        else:
            raise ValueError(key)

    def finish(self, stacked=False):
        def depth(box):
            x,y,z,width,depth,height,_ = box
            front = x+y+(width+depth)/2
            return (z,front) if stacked else (front,z)

        for piece in sorted(self.boxes, key=depth):
            self.draw_box(*piece)
        self.boxes.clear()

def shade_as_hex(color, factor):
    return '#%02x%02x%02x' % shade(color,factor)

def draw_frame(diorama, phase, label=True):
    im = diorama.im.copy()
    pen = ImageDraw.Draw(im)
    points = [project(x,y+.89,.42) for x,y in MARKS]
    for a,b in zip(points,points[1:]):
        pen.line((a,b),fill='#e8faf2',width=6)
        pen.line((a,b),fill='#234a51',width=2)
    for i,(x,y) in enumerate(points):
        if phase == i:
            pen.ellipse((x-21,y-21,x+21,y+21),outline='#fff7de',width=5)
            pen.ellipse((x-18,y-18,x+18,y+18),outline=STAGE[i],width=2)
        pen.ellipse((x-12,y-12,x+12,y+12),fill=STAGE[i],outline='#fffae8',width=2)
        pen.text((x,y),str(i+1),font=ImageFont.truetype(FONT,13),fill='white',anchor='mm')
    if label and phase is not None:
        heading = diorama.case.labels[phase]
        font = ImageFont.truetype(FONT,18)
        length = pen.textlength(heading,font=font)
        pen.rounded_rectangle((336-length/2-26,363,336+length/2+26,404),10,fill='#f6f6e7',outline='#51706d',width=1)
        pen.text((336,383),heading,font=font,fill=INK,anchor='mm')
    return im

def render_assets(folder):
    folder.mkdir(parents=True,exist_ok=True)
    for unit,case in CASES.items():
        scene = Diorama(case,unit+110)
        still = draw_frame(scene,None)
        stem = folder / f'unit-{unit:02}'
        still.save(stem.with_suffix('.webp'),quality=87,method=6)
        still.save(stem.with_suffix('.png'),optimize=True)
        frames = [draw_frame(scene,phase).resize((504,312),Image.Resampling.LANCZOS)
                  .quantize(colors=108,method=Image.Quantize.FASTOCTREE)
                  for phase in range(3)]
        # End on the third step. Use the Play control to start over.
        frames[0].save(stem.with_suffix('.gif'),save_all=True,append_images=frames[1:],
                       optimize=True,duration=[1150,1150,1650],disposal=2)

if __name__ == '__main__':
    import sys
    render_assets(Path(sys.argv[1]))
