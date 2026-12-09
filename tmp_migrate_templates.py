import json, copy
from pathlib import Path

root = Path('static/templates')
files = sorted(root.glob('*.json'))

def find_font(elements, kind=None, slot=None):
    for el in elements:
        if kind and el.get('kind') != kind: continue
        if slot and el.get('slot') != slot: continue
        return el.get('font', {'family':'Nunito','weight':700,'size':48})
    return {'family':'Nunito','weight':700,'size':48}

def find_color(elements, slot=None, kind=None, fallback='label'):
    for el in elements:
        if kind and el.get('kind') != kind: continue
        if slot and el.get('slot') != slot: continue
        return el.get('color', fallback)
    return fallback

for path in files:
    doc = json.loads(path.read_text(encoding='utf-8'))
    if isinstance(doc.get('pages'), list) and doc['pages']:
        print('skip', path.name)
        continue
    base = copy.deepcopy(doc)
    canvas = base.get('canvas', {'width':1080,'height':1920})
    palette = base.get('palette', {'label':'#ffffff','value':'#ffffff'})
    background = base.get('background', {'type':'solid','color':'#000000'})
    artwork = base.get('artwork', {'enabled':True,'x':268,'y':244,'size':544})
    elements = base.get('elements', [])

    heading_font = find_font(elements,'text')
    list_font = find_font(elements,'list')
    label_font = find_font(elements,'text')
    value_font = find_font(elements,'slot') if any(e.get('kind')=='slot' for e in elements) else list_font
    label_color = find_color(elements, kind='text', fallback='label')
    value_color = find_color(elements, slot='artists', fallback='value')

    # make a visually distinct artists page font (bigger)
    artists_font = copy.deepcopy(list_font)
    artists_font['size'] = max(artists_font.get('size',40), 56)
    artists_heading_font = copy.deepcopy(heading_font)
    artists_heading_font['size'] = max(heading_font.get('size',40), 64)
    artists_heading_font['weight'] = max(heading_font.get('weight',700), 700)

    title_font = copy.deepcopy(value_font)
    title_font['size'] = max(value_font.get('size',48), 72)
    title_font['weight'] = max(value_font.get('weight',700), 800)
    sub_font = copy.deepcopy(label_font)
    sub_font['size'] = max(label_font.get('size',40), 42)
    sub_font['weight'] = max(label_font.get('weight',400), 500)

    big_number_font = copy.deepcopy(value_font)
    big_number_font['size'] = 140
    big_number_font['weight'] = max(value_font.get('weight',700), 800)

    def text_el(eid, text, x,y, font, color='label', align='left', max_width=0, wrap=False, line_height=None):
        el = {
            'id': eid,'kind':'text','text':text,'x':x,'y':y,
            'font':font,'color':color,'baseline':'top','align':align
        }
        if max_width: el['maxWidth']=max_width
        if wrap: el['wrap']=True
        if line_height: el['lineHeight']=line_height
        return el
    def slot_el(eid, slot, x,y, font, color='value', align='left', max_width=856, wrap=False, line_height=None, min_font=24, ellipsize=True):
        el = {
            'id':eid,'kind':'slot','slot':slot,'x':x,'y':y,
            'font':font,'color':color,'baseline':'top','align':align,
            'maxWidth':max_width,'minFontSize':min_font,'ellipsize':ellipsize
        }
        if wrap: el['wrap']=True
        if line_height: el['lineHeight']=line_height
        return el
    def list_el(eid, slot, x,y, font, color='value', align='left', max_width=856, line_height=90, prefix=True, wrap=False):
        return {
            'id':eid,'kind':'list','slot':slot,'x':x,'y':y,
            'font':font,'color':color,'baseline':'top','align':align,
            'lineHeight':line_height,'maxWidth':max_width,'minFontSize':max(20, font.get('size',40)-8),
            'ellipsize':True,'prefix':prefix,'wrap':wrap
        }

    # Common positions
    center_x = canvas.get('width',1080)//2
    left = 112
    content_w = canvas.get('width',1080) - 224

    scorecard = {
        'id':'scorecard','label':'Scorecard',
        'canvas':canvas,'palette':palette,'background':background,'artwork':artwork,
        'elements': elements
    }

    first_track = {
        'id':'first-track','label':'First track',
        'canvas':canvas,'palette':palette,'background':copy.deepcopy(background),
        'artwork':{**copy.deepcopy(artwork),'enabled':True,'x':center_x-270,'y':180,'size':540,'contain':False},
        'elements':[
            text_el('eyebrow','First track of the period', center_x, 80, sub_font, label_color, 'center', content_w),
            slot_el('first-title','firstTrack.title', center_x, 820, title_font, value_color, 'center', content_w, wrap=True, line_height=int(title_font['size']*1.2), min_font=36),
            slot_el('first-artist','firstTrack.artist', center_x, 1010, sub_font, label_color, 'center', content_w, wrap=True, line_height=int(sub_font['size']*1.3), min_font=24),
            text_el('played-label','Played on', center_x, 1180, sub_font, label_color, 'center', content_w),
            slot_el('first-played','firstTrack.playedAt', center_x, 1250, copy.deepcopy(sub_font), value_color, 'center', content_w, wrap=True, line_height=int(sub_font['size']*1.3), min_font=22),
            text_el('fallback-note','', center_x, 1400, copy.deepcopy(sub_font), label_color, 'center', content_w),
        ]
    }

    minutes = {
        'id':'minutes','label':'Listening time',
        'canvas':canvas,'palette':palette,'background':copy.deepcopy(background),
        'artwork':{**copy.deepcopy(artwork),'enabled':True,'x':center_x-220,'y':220,'size':440},
        'elements':[
            text_el('eyebrow','Total listening time', center_x, 110, sub_font, label_color, 'center', content_w),
            slot_el('minutes-value','minutes', center_x, 860, big_number_font, value_color, 'center', content_w, min_font=72),
            text_el('minutes-unit','minutes listened', center_x, 1040, copy.deepcopy(sub_font), label_color, 'center', content_w),
            text_el('period-label','in this period', center_x, 1120, copy.deepcopy(sub_font), label_color, 'center', content_w),
        ]
    }

    genres = {
        'id':'genres','label':'Top genres',
        'canvas':canvas,'palette':palette,'background':copy.deepcopy(background),
        'artwork':{**copy.deepcopy(artwork),'enabled':True,'x':center_x-200,'y':180,'size':400},
        'elements':[
            text_el('eyebrow','Top genres', center_x, 100, artists_heading_font, label_color, 'center', content_w),
            list_el('genres-list','genres', left, 760, artists_font, value_color, 'left', content_w, line_height=max(90, artists_font.get('size',56)+30), prefix=True, wrap=True),
        ]
    }

    tracks = {
        'id':'tracks','label':'Top tracks',
        'canvas':canvas,'palette':palette,'background':copy.deepcopy(background),
        'artwork':{**copy.deepcopy(artwork),'enabled':True,'x':center_x-200,'y':180,'size':400},
        'elements':[
            text_el('eyebrow','Top tracks', center_x, 100, artists_heading_font, label_color, 'center', content_w),
            list_el('tracks-list','tracks', left, 760, artists_font, value_color, 'left', content_w, line_height=max(90, artists_font.get('size',56)+30), prefix=True, wrap=True),
        ]
    }

    albums = {
        'id':'albums','label':'Top albums',
        'canvas':canvas,'palette':palette,'background':copy.deepcopy(background),
        'artwork':{**copy.deepcopy(artwork),'enabled':True,'x':center_x-200,'y':180,'size':400},
        'elements':[
            text_el('eyebrow','Top albums', center_x, 100, artists_heading_font, label_color, 'center', content_w),
            list_el('albums-list','albums', left, 760, artists_font, value_color, 'left', content_w, line_height=max(90, artists_font.get('size',56)+30), prefix=True, wrap=True),
        ]
    }

    artists = {
        'id':'artists','label':'Top artists',
        'canvas':canvas,'palette':palette,'background':copy.deepcopy(background),
        'artwork':{**copy.deepcopy(artwork),'enabled':True,'x':center_x-260,'y':150,'size':520},
        'elements':[
            text_el('eyebrow','Top artists', center_x, 80, artists_heading_font, label_color, 'center', content_w),
            list_el('artists-list','artists', left, 760, copy.deepcopy({**artists_font,'size':artists_font.get('size',56)+8}), value_color, 'left', content_w, line_height=max(100, artists_font.get('size',56)+40), prefix=True, wrap=True),
        ]
    }

    new_doc = {
        'version': 2,
        'slug': base.get('slug'),
        'name': base.get('name'),
        'creator': base.get('creator'),
        'meta': base.get('meta', {}),
        'pages': [first_track, minutes, genres, tracks, albums, artists, scorecard]
    }
    path.write_text(json.dumps(new_doc, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
    print('migrated', path.name)
