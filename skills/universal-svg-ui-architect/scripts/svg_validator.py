#!/usr/bin/env python3
"""Small static validator for Universal SVG UI Architect v3 blueprints."""
import argparse, json, re, sys
from collections import Counter
from pathlib import Path
import xml.etree.ElementTree as ET

KEBAB = re.compile(r'^[a-z][a-z0-9]*(?:-[a-z0-9]+)*$')

def main():
    p = argparse.ArgumentParser()
    p.add_argument('--svg', required=True, help='SVG file to validate')
    p.add_argument('--json', action='store_true', help='Emit JSON report')
    args = p.parse_args()
    path = Path(args.svg)
    errors, warnings, checks = [], [], []
    try:
        root = ET.parse(path).getroot()
        checks.append('XML parses')
    except Exception as exc:
        report = {'file': str(path), 'errors': [f'XML parse failed: {exc}'], 'warnings': [], 'checks': []}
        print(json.dumps(report, indent=2) if args.json else report['errors'][0])
        return 1
    tag = root.tag.split('}')[-1]
    if tag != 'svg': errors.append('Root element is not <svg>.')
    else: checks.append('Root is <svg>')
    if not root.get('viewBox'): warnings.append('Missing viewBox attribute.')
    else: checks.append('viewBox present')
    ids = [e.get('id') for e in root.iter() if e.get('id')]
    dupes = [i for i,c in Counter(ids).items() if c > 1]
    if dupes: errors.append('Duplicate IDs: ' + ', '.join(dupes))
    else: checks.append('IDs unique')
    bad = [i for i in ids if not KEBAB.fullmatch(i)]
    if bad: warnings.append('IDs not kebab-case: ' + ', '.join(bad))
    else: checks.append('ID naming looks kebab-case')
    if not any(e.tag.split('}')[-1] == 'title' for e in root): warnings.append('Missing <title> for standalone SVG.')
    dy = [e.get('dy') for e in root.iter() if e.get('dy')]
    if any(v.strip().lower() in ('.3em','0.3em') for v in dy): warnings.append('Found dy=".3em"/"0.3em"; verify per-font optical alignment and avoid global baseline correction.')
    for e in root.iter():
        for attr, val in e.attrib.items():
            if attr.lower() in ('href','{http://www.w3.org/1999/xlink}href') and val.startswith(('http://','https://')):
                warnings.append('External linked asset: ' + val)
                break
    if warnings and len(warnings) > 1: warnings = list(dict.fromkeys(warnings))
    report = {'file': str(path), 'errors': errors, 'warnings': warnings, 'checks': checks, 'status': 'FAIL' if errors else ('WARN' if warnings else 'PASS')}
    if args.json: print(json.dumps(report, indent=2, ensure_ascii=False))
    else:
        print(f"{report['status']}: {path}")
        for c in checks: print('  OK:', c)
        for w in warnings: print('  WARN:', w)
        for e in errors: print('  ERROR:', e)
    return 1 if errors else 0

if __name__ == '__main__': sys.exit(main())
