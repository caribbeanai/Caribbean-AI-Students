"""Build the visual lesson reader, GitHub guides and printable lesson diagrams."""
from __future__ import annotations

import argparse
from html import escape
import json
from pathlib import Path
import re
import shutil

from reportlab.lib import colors
from reportlab.lib.pagesizes import A4, landscape
from reportlab.lib.styles import ParagraphStyle
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfgen.canvas import Canvas
from reportlab.platypus import Paragraph

from scenes import CASES

FORMS = {
    '1': ('form-1', 'Form 1'),
    '2': ('form-2', 'Form 2'),
    '3': ('form-3', 'Form 3'),
    '4': ('form-4', 'Form 4'),
    '5': ('form-5', 'Form 5'),
    '6L': ('lower-sixth', 'Lower sixth'),
    '6U': ('upper-sixth', 'Upper sixth'),
    'X': ('beyond-cape', 'Beyond CAPE'),
}

COMPARISONS = {('form-1', 8), ('form-1', 14), ('form-4', 17)}

FIGURES = {
    ('form-1', 14): ('read-the-gauge', 'Measured zero belongs in the mean. An unread gauge leaves a blank.'),
    ('form-1', 16): ('read-the-gauge', 'Divide total rainfall by the number of measured rows.'),
    ('form-2', 15): ('check-the-notice', 'A prompt can tell the assistant to check a dated notice before it responds.'),
    ('form-2', 16): ('check-the-notice', 'If the notice is silent, send the reader to the source owner.'),
    ('form-3', 5): ('review-one-request', 'Give the resident a route to correct a disputed field.'),
    ('form-4', 26): ('train-and-test', 'Put whole batches in one split. Fit on training data and compare on the reserve.'),
    ('form-5', 2): ('confusion-matrix', 'Read the actual class on one axis and the predicted flag on the other.'),
    ('form-5', 3): ('callback-rates', 'Recall uses all actual events as its denominator.'),
    ('form-5', 4): ('callback-rates', 'Precision uses all predicted flags as its denominator.'),
    ('form-5', 5): ('callback-rates', 'The false-positive rate uses all actual non-events as its denominator.'),
    ('lower-sixth', 4): ('neural-network', 'Follow each input to the hidden layer and the queue score.'),
    ('lower-sixth', 5): ('neural-network', 'Use the output of the hidden layer as the input to the output node.'),
    ('lower-sixth', 17): ('wilson-by-hand', 'The Wilson interval runs from its calculated centre minus the radius to the centre plus the radius.'),
    ('lower-sixth', 25): ('train-and-test', 'In this two-way example the reserve is for scoring. Add a separate validation split when you must choose a model.'),
    ('upper-sixth', 7): ('review-one-request', 'Show where the resident can dispute a decision and who can correct it.'),
    ('upper-sixth', 14): ('attention', 'Compare the query with the keys, normalise the scores and combine the values using those weights.'),
    ('upper-sixth', 15): ('attention', 'Softmax turns scores into non-negative weights that sum to one.'),
    ('upper-sixth', 19): ('bilingual-test', 'Start with equivalent questions and agree the expected facts before scoring.'),
    ('upper-sixth', 21): ('bilingual-test', 'Use a dated source and a speaker’s review for both question sets.'),
    ('beyond-cape', 13): ('monitor-two-weeks', 'This classroom rule calls for review after two consecutive measured weeks below 70% recall.'),
    ('beyond-cape', 14): ('monitor-two-weeks', 'Read the two weekly rates in order before you apply the consecutive-week rule.'),
}

SITE = 'https://caribbeanaiassociation.com'
PUBLIC = SITE + '/high-school-ai-curriculum'
CREDIT = 'Curriculum developed by Adrian Dunkley'
PALETTE = ('#fceee1', '#e0f2ec', '#eee9f7', '#fae5e1')

def parse(weeks, steps):
    lines: dict[str,list[list[str]]] = {}
    for line in steps.read_text(encoding='utf-8').splitlines():
        if line.startswith('@'):
            slug = line[1:]
            lines[slug] = []
        else:
            parts = line.split(' | ')
            if len(parts) not in (3,4) or not all(parts):
                raise ValueError(line)
            lines[slug].append(parts)

    forms = []
    for line in weeks.read_text(encoding='utf-8').splitlines():
        key, *fields = line.split('|')
        if key == 'F':
            slug, title = FORMS[fields[0]]
            form = {'id':slug, 'title':title, 'terms':[], 'weeks':[]}
            forms.append(form)
        elif key == 'T':
            term, title, _ = fields
            form['terms'].append(title)
        else:
            title, activity, check, homework = fields
            index = len(form['weeks'])
            w = {
                'number':index+1, 'term':int(term), 'unit':int(key), 'title':title,
                'activity':activity, 'check':check, 'homework':homework, 'steps':lines[form['id']][index],
                'comparison':(form['id'], index+1) in COMPARISONS,
            }
            if figure := FIGURES.get((form['id'],index+1)):
                w['figure'] = {'file':figure[0], 'caption':figure[1]}
            form['weeks'].append(w)

    assert len(forms) == 8 and all(len(f['weeks']) == len(lines[f['id']]) == 36 for f in forms)
    assert set(CASES) == {w['unit'] for f in forms for w in f['weeks']}
    triples = [tuple(w['steps']) for f in forms for w in f['weeks']]
    assert len(set(triples)) == len(triples)
    return forms

def scene_data():
    return {str(unit):{'site':c.site, 'stops':c.labels, 'caption':c.reading}
            for unit,c in CASES.items()}

def public_week(slug, number):
    return f'{PUBLIC}/courses/{slug}/{number}'

def write_form_markdown(pack, f):
    name, slug = f['title'], f['id']
    markdown = [
        f'# {name} lesson visuals\n',
        CREDIT + '.',
        f'[Print the lesson visuals]({slug}.pdf) · [Year plan](../forms/{slug}/YEAR-PLAN.md)',
        'Read the arrows from left to right. The numbered stops in the 3D scene show the core unit. '
        'Use the weekly line diagram to work through this week’s task.',
    ]
    last = None
    for week in f['weeks']:
        n, u = week['number'], week['unit']
        if week['term'] != last:
            last = week['term']
            markdown.append(f"## Term {last} · {f['terms'][last-1]}")
        s = CASES[u]
        edge = ' ~~~ ' if week['comparison'] else ' --> '
        nodes = edge.join(
            f'{node}["{text.replace(chr(34), "&quot;")}"]'
            for node,text in zip('ABCD',week['steps'])
        )
        markdown.append(
            f'### Week {n}\n\n<details>\n<summary>{escape(week["title"])}</summary>\n\n'
            f'![{s.site}. Stops are {", ".join(s.labels)}.](art/unit-{u:02}.webp)\n\n'
            f'{s.reading}\n\n[Play the 3D GIF](art/unit-{u:02}.gif) · '
            f'[Open this week on the curriculum page]({public_week(slug,n)})\n\n'
            f'```mermaid\nflowchart LR\n    {nodes}\n```\n\n'
            f'{week["activity"]}\n\n**Check your work.** {week["check"]}\n\n'
            + (f'[Worked example](../diagrams/{week["figure"]["file"]}.png). {week["figure"]["caption"]}\n\n' if 'figure' in week else '')
            + '</details>'
        )
    (pack / 'visuals' / f'{slug}.md').write_text('\n\n'.join(markdown)+'\n',encoding='utf-8')

def patch_existing_pack(pack, forms):
    index = (
        '# Lesson visuals\n\n' + CREDIT + ' for the Caribbean AI Association.\n\n'
        'Choose your form and week. Each week pairs a regional 3D scene with a line diagram that follows '
        'the steps in the year plan. The animation shows the three stops in the unit scene. Use the line diagram '
        'to follow the week’s task. The scenes are teaching models and the figures use practice examples.\n\n'
        f'[Open the lesson reader]({PUBLIC}#lesson-visuals)\n\n'
        '| Form | Weekly diagrams and GIFs | Printable PDF |\n|---|---|---|\n'
    )
    for f in forms:
        slug = f['id']
        index += f'| {f["title"]} | [Weeks 1 to 36](visuals/{slug}.md) | [Download](visuals/{slug}.pdf) |\n'
    index += ('\nBefore a lesson, cover the last box and ask pupils what should happen next. '
              'For a replay on the curriculum page, use **Play 3D scene**. Use the PDF or still image when motion is distracting or you are offline.\n')
    (pack / 'VISUALS.md').write_text(index,encoding='utf-8')
    readme = pack / 'README.md'
    original = readme.read_text()
    readme.write_text(original.replace('## Forms', '[Illustrated lessons and printable visual guides](VISUALS.md)\n\n## Forms',1))
    year = pack / 'YEAR-PLANS.md'
    original = year.read_text()
    year.write_text(original.replace('[How to teach and mark the course](TEACHING.md)',
                                     '[How to teach and mark the course](TEACHING.md) · [Weekly lesson visuals](VISUALS.md)',1))
    for f in forms:
        slug = f['id']
        parent = pack/'forms'/slug
        plan = parent/'YEAR-PLAN.md'
        contents = plan.read_text()
        original = contents
        for w in f['weeks']:
            n = w['number']
            before = f'| {n}. **{w["title"]}** (Unit {w["unit"]}) |'
            after = before[:-2] + f' · [Visual](../../visuals/{slug}.md#week-{n}) |'
            assert contents.count(before) == 1, (slug,n)
            contents = contents.replace(before,after)
        assert contents != original
        plan.write_text(contents)
        readme = parent/'README.md'
        contents = readme.read_text()
        first_unit = re.search(r'^## Unit ',contents,re.M)
        assert first_unit
        preface = (f'[Weekly lesson visuals](../../visuals/{slug}.md) · '
                   f'[Print the visual guide (PDF)](../../visuals/{slug}.pdf)\n\n')
        contents = contents[:first_unit.start()] + preface + contents[first_unit.start():]
        for w in {w['unit']:w for w in reversed(f['weeks'])}.values():
            n, u = w['number'], w['unit']
            case = CASES[u]
            illustration = (
                f'![{case.site}. Stops are {", ".join(case.labels)}.](../../visuals/art/unit-{u:02}.webp)\n\n'
                f'{case.reading}\n\n[Play the 3D GIF](../../visuals/art/unit-{u:02}.gif) · '
                f'[Week {n} diagram](../../visuals/{slug}.md#week-{n})\n\n'
            )
            match = re.search(rf'^## Unit {u}\. .*\n\n[^\n]+\n\n',contents,re.M)
            assert match,(slug,u)
            contents = contents[:match.end()] + illustration + contents[match.end():]
            notebook = parent/f'unit-{u:02}.ipynb'
            nb = json.loads(notebook.read_text())
            cell = {
                'cell_type':'markdown', 'metadata':{},
                'source':[
                    f'**{case.site}**\n','\n',
                    f'![{", ".join(case.labels)}.](../../visuals/art/unit-{u:02}.webp)\n','\n',
                    case.reading+'\n','\n',
                    f'[Open the Week {n} diagram and 3D animation]({public_week(slug,n)}).'
                ],
            }
            if nb['nbformat_minor'] >= 5:
                cell['id'] = f'visual-unit-{u:02}'
            nb['cells'].insert(1,cell)
            notebook.write_text(json.dumps(nb,ensure_ascii=False,indent=1)+'\n')
        readme.write_text(contents)

def render_print_guide(f, dest, art):
    normal = 'Visual Sans'
    strong = 'Visual Sans Bold'
    light = colors.HexColor('#eef5ef')
    ink = colors.HexColor('#183334')
    faded = colors.HexColor('#425d5f')
    width,height = landscape(A4)
    page = Canvas(str(dest),pagesize=(width,height),pageCompression=1)
    page.setAuthor('Adrian Dunkley')
    page.setTitle(f"{f['title']} lesson visuals")
    page.setSubject('The Caribbean AI Classroom · Visual lesson guide')
    card_w, card_h = (width-76)/2,225
    s_title = ParagraphStyle('title',fontName=strong,fontSize=14,leading=17,textColor=ink)
    s_steps = ParagraphStyle('step',fontName=normal,fontSize=10.2,leading=12,textColor=ink,alignment=1)
    s_check = ParagraphStyle('try',fontName=normal,fontSize=11,leading=14,textColor=ink)
    s_site = ParagraphStyle('site',fontName=normal,fontSize=9.6,leading=11.8,textColor=faded)
    s_card = ParagraphStyle('week',fontName=strong,fontSize=9.6,leading=11,textColor=faded)

    def text(value, style, x, y, span, max_h):
        p = Paragraph(value,style)
        _,h = p.wrap(span,max_h)
        if h > max_h:
            raise ValueError(f"Overfull PDF text ({h}>{max_h}) {value}")
        p.drawOn(page,x,y-h)
        return h

    for i in range(0,36,4):
        weeks = f['weeks'][i:i+4]
        term = weeks[0]['term']
        page.setFillColor(ink)
        page.setFont(strong,21)
        page.drawString(32,height-43,f"{f['title']} · Term {term}")
        page.setFont(normal,11)
        page.drawString(32,height-61,f"Weeks {i+1} to {i+4} · {f['terms'][term-1]}")
        for j,w in enumerate(weeks):
            x = 32+(j%2)*(card_w+12)
            top = height-78-(j//2)*(card_h+11)
            page.setStrokeColor(colors.HexColor('#b8cbc3'))
            page.setFillColor(colors.white)
            page.roundRect(x,top-card_h,card_w,card_h,7,stroke=1,fill=1)
            x0 = x+11
            y = top-11
            text(f"Week {w['number']}",s_card,x0,y,80,12)
            y -= 14
            text(escape(w['title']),s_title,x0,y,card_w-22,34)
            box_y = y-84
            gap = 12
            available = card_w-22
            count = len(w['steps'])
            box_w = (available-(count-1)*gap)/count
            for k,step in enumerate(w['steps']):
                xp = x0+k*(box_w+gap)
                page.setFillColor(colors.HexColor(PALETTE[k]))
                page.roundRect(xp,box_y,box_w,49,5,stroke=0,fill=1)
                text(escape(step),s_steps,xp+4,box_y+40,box_w-8,36)
                if k<count-1 and not w['comparison']:
                    xx = xp+box_w+1
                    yy = box_y+24.5
                    page.setStrokeColor(faded)
                    page.setLineWidth(1)
                    page.line(xx,yy,xx+9,yy)
                    page.line(xx+9,yy,xx+6.5,yy+2.5)
                    page.line(xx+9,yy,xx+6.5,yy-2.5)
            image_top = box_y-10
            u = w['unit']
            page.drawImage(str(art/f'unit-{u:02}.png'),x0,image_top-82,132.46,82)
            right = x0+143
            span = available-143
            place = text(escape(CASES[u].site),s_site,right,image_top,span,24)
            text('<b>Check your work.</b> '+escape(w['check']),s_check,right,image_top-place-6,span,70)
        page.setFillColor(faded)
        page.setFont(normal,9)
        page.drawString(32,18,'The Caribbean AI Classroom · ' + CREDIT)
        page.drawRightString(width-32,18,str(i//4+1))
        page.showPage()
    page.save()

def main():
    ap=argparse.ArgumentParser()
    ap.add_argument('--weeks',type=Path,required=True)
    ap.add_argument('--steps',type=Path,required=True)
    ap.add_argument('--art',type=Path,required=True)
    ap.add_argument('--pack',type=Path,required=True)
    ap.add_argument('--site',type=Path,required=True)
    ap.add_argument('--skip-patch',action='store_true')
    args=ap.parse_args()
    forms = parse(args.weeks,args.steps)
    web_root = args.site/'public'/'curriculum-visuals'
    pack = args.pack
    (pack/'visuals'/'art').mkdir(parents=True,exist_ok=True)
    (web_root/'art').mkdir(parents=True,exist_ok=True)
    (web_root/'worked').mkdir(exist_ok=True)
    for filename,_ in set(FIGURES.values()):
        shutil.copyfile(pack/'diagrams'/f'{filename}.png',web_root/'worked'/f'{filename}.png')
    for unit in CASES:
        for ext in ('webp','gif'):
            name = f'unit-{unit:02}.{ext}'
            shutil.copyfile(args.art/name,pack/'visuals'/'art'/name)
            shutil.copyfile(args.art/name,web_root/'art'/name)
    data = json.dumps({'forms':forms,'scenes':scene_data()},ensure_ascii=False,separators=(',',':'))+'\n'
    site_src=args.site/'src'/'app'/'high-school-ai-curriculum'
    site_src.mkdir(parents=True,exist_ok=True)
    (site_src/'lesson-visuals.json').write_text(data,encoding='utf-8')

    font_dir = Path('/usr/share/fonts/truetype/dejavu')
    pdfmetrics.registerFont(TTFont('Visual Sans',font_dir/'DejaVuSans.ttf'))
    pdfmetrics.registerFont(TTFont('Visual Sans Bold',font_dir/'DejaVuSans-Bold.ttf'))
    pdfmetrics.registerFontFamily('Visual Sans',normal='Visual Sans',bold='Visual Sans Bold')
    for f in forms:
        write_form_markdown(pack,f)
        slug=f['id']
        pdf=pack/'visuals'/f'{slug}.pdf'
        render_print_guide(f,pdf,args.art)
        shutil.copyfile(pdf,web_root/f'{slug}.pdf')
    if not args.skip_patch:
        patch_existing_pack(pack,forms)
    print(f'{sum(len(f["weeks"]) for f in forms)} weekly diagrams across {len(forms)} forms; {len(CASES)} scenes; {len(FIGURES)} worked figure links.')

if __name__ == '__main__':
    main()
