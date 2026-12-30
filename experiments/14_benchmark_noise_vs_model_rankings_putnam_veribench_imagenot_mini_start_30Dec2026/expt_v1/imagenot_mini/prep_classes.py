#!/usr/bin/env python3
"""Pick the 100 ImageNet-subset classes and 100 concept-disjoint contrast classes (Places365 scene classes).
Offline step (names only, no images). Writes meta/classes.json including the disjointness-check record.
Usage: python prep_classes.py   (needs network for the two HF README files, cached in meta/)"""
import json, re, os, urllib.request
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
META = os.path.join(HERE, 'meta')
os.makedirs(META, exist_ok=True)
IN_README = 'https://huggingface.co/datasets/benjamin-paine/imagenet-1k-64x64/raw/main/README.md'
PL_README = 'https://huggingface.co/datasets/ljnlonoljpiljm/places365-256px/raw/main/README.md'

def names_from_readme(url, cache):
    p = os.path.join(META, cache)
    if not os.path.exists(p):
        urllib.request.urlretrieve(url, p)
    out = {}
    for line in open(p, encoding='utf-8'):
        m = re.match(r"^\s+'(\d+)': (.*)$", line.rstrip('\n'))
        if m:
            out[int(m.group(1))] = m.group(2).strip().strip("'\"")
    out.pop(1000, None)  # imagenet-1k README has a '1000: none' placeholder for the unlabeled test split
    return [out[i] for i in range(len(out))]

GENERIC = set('''outdoor indoor room shop store field natural urban interior exterior public house home area center
station platform building door deep water road path garden yard wild cultivated vegetation sand snowy
'''.split())

def sing(w):
    if w.endswith('ies'): return w[:-3] + 'y'
    if w.endswith('ses') or w.endswith('xes'): return w[:-2]
    if w.endswith('s') and not w.endswith('ss'): return w[:-1]
    return w

def toks(s):
    return {sing(t) for t in re.findall(r"[a-z]+", s.lower())}

imn = names_from_readme(IN_README, 'imagenet_readme.md')
pln = names_from_readme(PL_README, 'places365_readme.md')
assert len(imn) == 1000 and len(pln) == 365, (len(imn), len(pln))

in_tokens = set()
in_phrases = set()
for n in imn:
    for syn in n.split(','):
        syn = syn.strip().lower()
        in_phrases.add(' '.join(sorted(toks(syn))))
        in_tokens |= toks(syn)
in_content = in_tokens - GENERIC

# 1) automatic screen: any content-word overlap (singularised) between a Places name and any ImageNet synonym
auto_flag = {}
for i, n in enumerate(pln):
    t = toks(n) - GENERIC
    hit = sorted(t & in_content)
    if hit or not t:
        auto_flag[i] = hit or ['<only generic words>']

# 2) manual semantic screen (reviewed by hand against the ImageNet-1k name list): Places scene classes whose
#    scene concept is the same as, or contains / is the typical context of, an ImageNet object/scene class.
MANUAL = {
 'bakery/shop': 'ImageNet bakery',
 'barn': 'ImageNet barn', 'boathouse': 'ImageNet boathouse', 'castle': 'ImageNet castle',
 'church/indoor': 'ImageNet church', 'church/outdoor': 'ImageNet church',
 'library/indoor': 'ImageNet library', 'library/outdoor': 'ImageNet library',
 'restaurant': 'ImageNet restaurant', 'lighthouse': 'ImageNet beacon, lighthouse',
 'mosque/outdoor': 'ImageNet mosque', 'palace': 'ImageNet palace', 'pier': 'ImageNet pier, dock',
 'volcano': 'ImageNet volcano', 'valley': 'ImageNet valley', 'cliff': 'ImageNet cliff',
 'coast': 'ImageNet seashore/promontory', 'beach': 'ImageNet seashore, sandbar', 'ocean': 'ImageNet seashore (close)',
 'bookstore': 'ImageNet bookshop', 'butchers shop': 'ImageNet butcher shop', 'candy store': 'ImageNet confectionery',
 'toyshop': 'ImageNet toyshop', 'shoe shop': 'ImageNet shoe shop', 'supermarket': 'ImageNet grocery store',
 'movie theater/indoor': 'ImageNet movie theater', 'home theater': 'ImageNet home theater',
 'greenhouse/indoor': 'ImageNet greenhouse (near)', 'greenhouse/outdoor': 'ImageNet greenhouse (near)',
 'fountain': 'ImageNet fountain', 'dam': 'ImageNet dam', 'water tower': 'ImageNet water tower',
 'windmill': 'ImageNet windmill', 'igloo': 'ImageNet igloo', 'bridge': 'ImageNet bridge classes',
 'viaduct': 'ImageNet viaduct', 'rope bridge': 'ImageNet bridge classes', 'pagoda': 'ImageNet pagoda (near)',
 'temple/asia': 'ImageNet Buddhist temple', 'monastery': 'ImageNet monastery', 'cemetery': 'ImageNet cemetery-like (near)',
 'racecourse': 'ImageNet racetrack/racer (near)', 'raceway': 'ImageNet racer (near)', 'boat deck': 'ImageNet boat classes (near)',
 'canal/natural': 'ImageNet canoe/canal (near)', 'canal/urban': 'ImageNet canal (near)',
 'alley': 'ImageNet alley', 'cockpit': 'ImageNet cockpit', 'car interior': 'ImageNet car classes (near)',
 'bus interior': 'ImageNet bus classes (near)', 'train interior': 'ImageNet train classes (near)',
 'sky': 'trivial/ambiguous', 'lawn': 'ImageNet lawn mower (near)', 'ice cream parlor': 'ImageNet ice cream',
 'pizzeria': 'ImageNet pizza', 'sushi bar': 'ImageNet food (near)', 'golf course': 'ImageNet golf ball/cart (near)',
 'ski slope': 'ImageNet ski (near)', 'ski resort': 'ImageNet ski (near)', 'pond': 'ImageNet lakeside (near)',
 'lake/natural': 'ImageNet lakeside', 'waterfall': 'ImageNet geyser-like water (near)', 'mountain': 'ImageNet alp',
 'mountain snowy': 'ImageNet alp', 'glacier': 'ImageNet alp/glacier (near)', 'iceberg': 'ImageNet iceberg-like (near)',
 'coffee shop': 'ImageNet espresso/coffee (near)', 'wind farm': 'ImageNet windmill (near)',
 'stable': 'ImageNet horse/stable (near)', 'kennel/outdoor': 'ImageNet dog breeds (near)',
 'oilrig': 'ImageNet drilling platform', 'tower': 'ImageNet tower classes (near)',
 'bank vault': 'ImageNet safe (near)', 'jail cell': 'ImageNet prison', 'throne room': 'ImageNet throne (near)',
 'laundromat': 'ImageNet washer (near)', 'phone booth': 'ImageNet phone booth', 'pet shop': 'ImageNet pet (near)',
 'tree house': 'ImageNet tree (near)', 'gas station': 'ImageNet gas pump (near)', 'crosswalk': 'ImageNet crossing (near)',
 'underwater/ocean deep': 'ImageNet coral reef (near)', 'cabin/outdoor': 'ImageNet log cabin (near)',
 'planetarium': 'ImageNet planetarium', 'drugstore': 'ImageNet drugstore', 'barndoor': 'ImageNet barn (near)',
 'sandbox': 'ImageNet sandbar (near)', 'hospital room': 'ImageNet hospital (near)', 'fire station': 'ImageNet fire engine (near)',
 'amusement park': 'ImageNet carousel (near)', 'carrousel': 'ImageNet carousel', 'staircase': 'ImageNet stairs (near)',
 'arch': 'ImageNet triumphal arch', 'rock arch': 'ImageNet arch (near)', 'wheat field': 'ImageNet wheat/ear (near)',
 'corn field': 'ImageNet corn', 'orchard': 'ImageNet fruit (near)', 'vineyard': 'ImageNet grape (near)',
 'beer hall': 'ImageNet beer (near)', 'beer garden': 'ImageNet beer (near)', 'bar': 'ImageNet bar (near)',
 'diner/outdoor': 'ImageNet restaurant (near)', 'fastfood restaurant': 'ImageNet restaurant', 'restaurant kitchen': 'ImageNet restaurant/kitchen',
 'restaurant patio': 'ImageNet restaurant/patio', 'kitchen': 'ImageNet kitchen', 'bedroom': 'ImageNet bed (near)',
 'bathroom': 'ImageNet bathtub (near)', 'living room': 'ImageNet couch (near)', 'office': 'ImageNet desk (near)',
 'classroom': 'ImageNet school (near)', 'schoolhouse': 'ImageNet school (near)', 'swimming pool/indoor': 'ImageNet swimming (near)',
 'swimming pool/outdoor': 'ImageNet swimming (near)', 'swimming hole': 'ImageNet swimming (near)',
 'ice skating rink/indoor': 'ImageNet ice (near)', 'ice skating rink/outdoor': 'ImageNet ice (near)',
 'baseball field': 'ImageNet ballplayer (near)', 'football field': 'ImageNet football helmet (near)',
 'soccer field': 'ImageNet soccer ball (near)', 'stadium/baseball': 'ImageNet ballplayer (near)',
 'stadium/football': 'ImageNet football (near)', 'stadium/soccer': 'ImageNet soccer (near)',
 'bowling alley': 'ImageNet bowling (near)', 'basketball court/indoor': 'ImageNet basketball (near)',
 'volleyball court/outdoor': 'ImageNet volleyball (near)', 'boxing ring': 'ImageNet ring (near)',
 'aquarium': 'ImageNet fish/sea anemone (aquarium scenes show them)', 'auditorium': 'ImageNet stage (near)',
 'moat/water': 'ImageNet castle (near)', 'balcony/exterior': 'ImageNet patio/terrace (near)', 'courtyard': 'ImageNet patio (near)',
 'pasture': 'ImageNet livestock (near)', 'corral': 'ImageNet livestock/horse (near)', 'veterinarians office': 'ImageNet pets (near)',
 'harbor': 'ImageNet dock/pier', 'landing deck': 'ImageNet dock/aircraft carrier (near)', 'berth': 'ImageNet dock (near)',
 'mansion': 'ImageNet palace (near)', 'lagoon': 'ImageNet lakeside/sandbar (near)', 'fishpond': 'ImageNet goldfish (near)',
 'canyon': 'ImageNet valley/cliff (near)', 'butte': 'ImageNet cliff (near)', 'badlands': 'ImageNet cliff/valley (near)',
 'pub/indoor': 'ImageNet beer/bar (near)', 'wave': 'ImageNet seashore (near)', 'amphitheater': 'ImageNet stage (near)',
 'department store': 'ImageNet grocery store/shoe shop (near)', 'general store/outdoor': 'ImageNet grocery store (near)',
 'hardware store': 'ImageNet hammer/screwdriver/drill (near)', 'bazaar/indoor': 'ImageNet market (near)',
 'kindergarden classroom': 'ImageNet school (near)', 'synagogue/outdoor': 'ImageNet church/mosque (near)',
 'campus': 'ImageNet school (near)', 'clothing store': 'ImageNet clothing classes (near)', 'jewelry shop': 'ImageNet jewelry (near)',
 'ticket booth': 'ImageNet booth (near)', 'veterinarians office': 'ImageNet pets (near)',
 'delicatessen': 'ImageNet grocery store (near)', 'general store/indoor': 'ImageNet grocery store (near)', 'porch': 'ImageNet patio (near)',
 'watering hole': 'ImageNet wild animals (near)', 'cafeteria': 'ImageNet restaurant (near)', 'raft': 'ImageNet boat classes (near)',
 'hotel room': 'ImageNet hotel (near)', 'cottage': 'ImageNet cottage-like (near)', 'monastery': 'ImageNet monastery',
}
# the manual list is deliberately aggressive: it is a superset; every entry is excluded from the candidate pool
manual_flag = {}
for i, n in enumerate(pln):
    if n in MANUAL:
        manual_flag[i] = MANUAL[n]

excluded = sorted(set(auto_flag) | set(manual_flag))
cand = [i for i in range(365) if i not in set(excluded)]
rng = np.random.RandomState(0)
pl_sel = sorted(rng.choice(cand, 100, replace=False).tolist())
in_sel = sorted(np.random.RandomState(0).choice(1000, 100, replace=False).tolist())

# post-selection verification
sel_tokens = set()
for i in pl_sel: sel_tokens |= (toks(pln[i]) - GENERIC)
leak = sorted(sel_tokens & in_content)
exact = [pln[i] for i in pl_sel if ' '.join(sorted(toks(pln[i].split('/')[0]))) in in_phrases]
rec = {
 'imagenet_source': 'benjamin-paine/imagenet-1k-64x64', 'contrast_source': 'ljnlonoljpiljm/places365-256px',
 'n_imagenet_names': len(imn), 'n_places_names': len(pln),
 'selection_seed': 0,
 'imagenet_idx': in_sel, 'imagenet_names': [imn[i] for i in in_sel],
 'places_idx': pl_sel, 'places_names': [pln[i] for i in pl_sel],
 'n_places_excluded_total': len(excluded), 'n_places_excluded_auto_token_overlap': len(auto_flag),
 'n_places_excluded_manual': len(manual_flag),
 'excluded_auto': {pln[i]: v for i, v in auto_flag.items()},
 'excluded_manual': {pln[i]: v for i, v in manual_flag.items()},
 'check': {'selected_content_tokens_overlapping_any_imagenet_synonym_token': leak,
           'selected_names_whose_head_phrase_equals_an_imagenet_synonym': exact,
           'passed': (not leak) and (not exact)},
 'caveat': 'Disjointness is by class NAME (token overlap vs all 1000 ImageNet-1k synonym lists + a hand-reviewed '
           'semantic screen); scene images can still contain ImageNet objects (e.g. a kitchen contains a toaster). '
           'This is concept-disjoint at the label level only, as in the paper (ImageNot removes synsets that belong to any '
           'ImageNet synset/lemma, 03_ImageNot.tex line 36), not image-level disjoint.'}
json.dump(rec, open(os.path.join(META, 'classes.json'), 'w'), indent=1)
print('auto-excluded', len(auto_flag), 'manual-excluded', len(manual_flag), 'total', len(excluded), 'candidates', len(cand))
print('check passed:', rec['check']['passed'], 'leak tokens:', leak, 'exact:', exact)
print('PLACES SELECTED:', rec['places_names'])
print('IMAGENET SELECTED:', rec['imagenet_names'])
