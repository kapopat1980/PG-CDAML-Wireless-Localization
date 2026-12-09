import argparse, json, os

def main():
    ap=argparse.ArgumentParser(); ap.add_argument('--data',required=True); ap.add_argument('--out',required=True)
    a=ap.parse_args()
    envs=[f'environment{i}' for i in range(4)]
    missing=[e for e in envs if not os.path.isdir(os.path.join(a.data,e))]
    if missing:
        raise SystemExit('Bregar dataset folders missing: '+', '.join(missing)+'. Refusing to fabricate results.')
    # Full parser intentionally requires the official harmonized data.json files.
    req=[os.path.join(a.data,e,'data.json') for e in envs]
    absent=[p for p in req if not os.path.exists(p)]
    if absent:
        raise SystemExit('Required harmonized data.json files not found. Refusing to infer measurements from incomplete files.')
    raise SystemExit('Dataset verified, but UWB model implementation should be run with the manuscript-specific CIR encoder before publication. No placeholder metrics emitted.')
if __name__=='__main__': main()
