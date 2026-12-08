"""Prepare split CVAT inputs and merge main exports for Day22 class-a, two members."""
import argparse
import hashlib
import json
import shutil
import xml.etree.ElementTree as ET
from pathlib import Path
from copy import deepcopy

PLAN = {
    'tv1': {'oms_main': [1,2,3,4,5,11,12,13,14,15], 'pose_main': [1,3,4,13], 'oms_overlap': [8,17], 'pose_overlap': [8,20]},
    'tv2': {'oms_main': [6,7,8,9,10,16,17,18,19,20], 'pose_main': [5,8,9,20], 'oms_overlap': [11,13,15], 'pose_overlap': [13]},
}

def names(nums):
    return [f'd22_wa{i:02d}.jpg' for i in sorted(nums)]

def manifest():
    rows = [json.loads(s) for s in Path('qc/pack_manifest.jsonl').read_text(encoding='utf-8-sig').splitlines() if s.strip()]
    m = {r['file_name']: r for r in rows}
    if len(rows) != 20 or set(m) != set(names(range(1,21))):
        raise ValueError('Expected exact class-a pack of 20 images')
    return m

def load(path):
    root = ET.parse(path).getroot()
    if root.tag != 'annotations' or root.findtext('version') != '1.1':
        raise ValueError(f'Expected CVAT images 1.1: {path}')
    if root.findall('track'):
        raise ValueError(f'Track export not supported: {path}')
    items = {}
    for node in root.findall('image'):
        name = node.get('name', '').replace('\\','/').rsplit('/',1)[-1]
        if not name or name in items:
            raise ValueError(f'Duplicate or empty image name: {path}: {name}')
        items[name] = node
    return root, items

def write(root, dest):
    dest.parent.mkdir(parents=True, exist_ok=True)
    ET.indent(root, space='  ')
    ET.ElementTree(root).write(dest, encoding='utf-8', xml_declaration=True)

def fresh():
    root = ET.Element('annotations')
    ET.SubElement(root, 'version').text = '1.1'
    return root

def dims(node, row, name):
    if (int(node.get('width', '0')), int(node.get('height', '0'))) != (int(row['width']), int(row['height'])):
        raise ValueError(f'Image dimensions mismatch: {name}')

def prepare(member):
    m = manifest()
    base = Path('work/team2') / member
    original, noisy = load(Path('data/prelabels/work_noisy.xml'))
    if set(noisy) != set(names(range(11,21))):
        raise ValueError('Expected noisy XML for wa11-wa20 only')
    for task, nums in PLAN[member].items():
        folder = base / task
        folder.mkdir(parents=True, exist_ok=True)
        for name in names(nums):
            source = Path('data/images') / name
            if hashlib.sha256(source.read_bytes()).hexdigest() != m[name]['sha256']:
                raise ValueError(f'Image checksum mismatch: {name}')
            shutil.copy2(source, folder / name)
        if {p.name for p in folder.glob('*.jpg')} != set(names(nums)):
            raise ValueError(f'Unexpected images in {folder}; remove stale copies manually')
        print(f'{folder}: {len(nums)} images')
    root = fresh()
    # Keep all 10 frames, but only the five noisy frames carry labels.
    for i, name in enumerate(names(PLAN[member]['oms_main'])):
        if name in noisy:
            node = deepcopy(noisy[name])
            dims(node, m[name], name)
        else:
            node = ET.Element('image', width=str(m[name]['width']), height=str(m[name]['height']))
        node.set('id', str(i))
        node.set('name', name)
        root.append(node)
    write(root, base / 'prelabel.xml')
    for stage in ('before','overlap','after'):
        (Path('work/members') / member / stage).mkdir(parents=True, exist_ok=True)
    print(f'Prelabel: {base / "prelabel.xml"} (5 blank + 5 noisy images)')

def merge(stage):
    m = manifest()
    outputs = []
    for kind in ('oms','pose'):
        combined = {}
        for member in PLAN:
            src = Path('work/members') / member / stage / f'{kind}.xml'
            _, images = load(src)
            expected = set(names(PLAN[member][kind + '_main']))
            if set(images) != expected:
                raise ValueError(f'{src}: missing={sorted(expected-set(images))}, unexpected={sorted(set(images)-expected)}')
            for name, node in images.items():
                if name in combined:
                    raise ValueError(f'Duplicate image: {name}')
                dims(node,m[name],name)
                allowed = {'box','tag'} if kind == 'oms' else {'skeleton','tag'}
                if any(child.tag not in allowed for child in node):
                    raise ValueError(f'Unexpected annotation type in {src}: {name}')
                combined[name] = deepcopy(node)
        expected = set(m) if kind == 'oms' else {n for n,r in m.items() if r['pose_required'] is True}
        if set(combined) != expected:
            raise ValueError(f'Combined {kind} scope mismatch')
        root = fresh()
        for i,name in enumerate(sorted(combined)):
            node = combined[name]
            node.set('id',str(i))
            node.set('name',name)
            root.append(node)
        outputs.append((root, Path('exports') / stage / f'{kind}.xml',len(combined)))
    for root,dest,n in outputs:
        write(root,dest)
        print(f'OK {dest}: {n} images')

if __name__ == '__main__':
    p = argparse.ArgumentParser(description=__doc__)
    sub = p.add_subparsers(dest='cmd', required=True)
    a = sub.add_parser('prepare'); a.add_argument('--member',choices=PLAN,required=True)
    b = sub.add_parser('merge'); b.add_argument('--stage',choices=['before','after'],required=True)
    args = p.parse_args()
    if args.cmd == 'prepare': prepare(args.member)
    else: merge(args.stage)
