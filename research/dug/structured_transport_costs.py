"""Payload accounting for a repeated-proposal structured-transport cohort."""
import argparse,collections,json
from pathlib import Path
def main(path):
    j=json.loads(path.read_text());paths=collections.defaultdict(list)
    for row in j['rows']:paths[row['case'],row['seed'],row['regime']].append(row)
    cache=collections.defaultdict(int);raw=0
    for rows in paths.values():
        rows.sort(key=lambda x:x['epoch']);n=rows[0]['proposals'];m,d=rows[0]['shape'];raw+=n*(m+d)*8
        for name in ('fixed_dense','fixed_events','fixed_signed'):
            cache[name]+=n*rows[0]['methods'][name]['signature_bytes_per_pair']
        seen={z['event'][0] for z in rows if z['event'] is not None}
        cache['exact_augmented']+=n*(18+2*len(seen))*8
        for name in ('transport8','transport12','transport16'):
            cache[name]+=n*(sum(z['methods'][name]['signature_bytes_per_pair'] for z in rows)-16*(len(rows)-1))
    out={'paths':len(paths),'cached_signature_bytes':dict(cache),'cached_raw_vector_bytes':raw,
         'max_factor_svd_dim':max(z['transport']['transport8']['small_svd_dim'] for z in j['rows']),
         'total_proposals':j['total_proposals'],'true_beneficial':j['true_beneficial'],'methods':{}}
    for m,z in j['summary'].items():
        out['methods'][m]={'admitted_fraction_of_beneficial':z['admitted']/j['true_beneficial'],
            'continuous_admission_fraction':z['final_survivors']/z['initial_admits'],
            'fresh_payload':z['signature_bytes']+z['central_basis_bytes']+z['event_bytes'],
            'cached_central_payload':cache[m]+z['central_basis_bytes']+z['event_bytes'],
            'cached_replicated_payload':cache[m]+z['event_bytes']}
    print(json.dumps(out,sort_keys=True,indent=2))
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('report',type=Path);main(p.parse_args().report)
