import argparse, json
from docx import Document

def fmt(v):
    return f'{v:.3f}' if isinstance(v,(int,float)) else str(v)

def main():
    ap=argparse.ArgumentParser(); ap.add_argument('--docx',required=True); ap.add_argument('--haloc'); ap.add_argument('--uwb'); ap.add_argument('--out',required=True)
    a=ap.parse_args(); d=Document(a.docx)
    H=None
    if a.haloc:
        H=json.load(open(a.haloc))
        if H.get('provenance')!='executed': raise SystemExit('HALOC results are not marked executed')
    # Table index 8 in current manuscript is the numerical results template.
    if H:
        t=d.tables[8]
        # Replace current method rows with executed classical baselines, retaining provenance in text.
        methods=['KNN5','Ridge']
        while len(t.rows)>1: t._tbl.remove(t.rows[-1]._tr)
        for name in methods:
            r=t.add_row(); m=H[name]
            vals=[name, f"{m['mean_error_m']:.3f} ± {m['sd_error_m']:.3f}", f"{m['median_error_m']:.3f}", f"{m['rmse_position_m']:.3f}", f"{m['p90_m']:.3f}", f"{m['p95_m']:.3f}", f"[{m['ci95_mean_m'][0]:.3f}, {m['ci95_mean_m'][1]:.3f}]"]
            for c,v in zip(r.cells,vals): c.text=v
    d.save(a.out)
if __name__=='__main__': main()
