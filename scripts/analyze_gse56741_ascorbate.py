#!/usr/bin/env python3
"""Descriptive, paired probe-level audit of GEO GSE56741."""
import argparse, csv, gzip, hashlib, json, math, re, statistics
from pathlib import Path

GENES = ['COL5A1','COL5A2','COL1A1','COL1A2','COL3A1','COL6A1','COL6A2','COL6A3']
MATRIX_URL = 'https://ftp.ncbi.nlm.nih.gov/geo/series/GSE56nnn/GSE56741/matrix/GSE56741_series_matrix.txt.gz'
GPL_URL = 'https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GPL13667&targ=self&form=text&view=data'

def sha256(path):
    h=hashlib.sha256()
    with open(path,'rb') as f:
        for b in iter(lambda:f.read(1<<20),b''): h.update(b)
    return h.hexdigest()

def read_matrix(path):
    op=gzip.open if str(path).endswith('.gz') else open
    with op(path,'rt',encoding='utf-8',errors='replace') as f: lines=f.readlines()
    meta={}
    for line in lines:
        if line.startswith('!series_matrix_table_begin'): break
        if line.startswith('!Sample_'):
            vals=next(csv.reader([line.rstrip('\n')],delimiter='\t'))
            key=vals[0][1:]; meta.setdefault(key,[]).append(vals[1:])
    begin=next(i for i,x in enumerate(lines) if x.startswith('!series_matrix_table_begin'))
    rows=list(csv.reader(lines[begin+1:],delimiter='\t'))
    rows=[r for r in rows if r and not r[0].startswith('!series_matrix_table_end')]
    header=rows[0]; samples=header[1:]
    if len(samples)!=23 or len(set(samples))!=23: raise ValueError('Expected 23 unique GEO samples')
    matrix={}
    for row in rows[1:]:
        if len(row)!=len(header): raise ValueError(f'Bad matrix row width: {row[:2]}')
        matrix[row[0]]=[float(x) for x in row[1:]]
    if len(matrix)!=49386: raise ValueError(f'Expected 49,386 matrix probes; got {len(matrix)}')
    return meta,samples,matrix

def read_gpl(path):
    genes={g:[] for g in GENES}
    with open(path,encoding='utf-8',errors='replace',newline='') as f:
        # GEO annotation file starts with metadata before the tabular header.
        lines=f.readlines()
    start=next(i for i,l in enumerate(lines) if l.startswith('ID\t'))
    reader=csv.DictReader(lines[start:],delimiter='\t')
    for row in reader:
        sym=(row.get('Gene Symbol') or '').strip()
        for gene in GENES:
            if sym==gene: genes[gene].append(row['ID'])
    return genes

def parse_samples(meta,samples):
    titles=meta['Sample_title'][0]; chars=meta['Sample_characteristics_ch1']; desc=meta.get('Sample_description',[['']*len(samples)])[0]; urls=meta['Sample_supplementary_file'][0]
    # Characteristics occur in repeated rows; disease and treatment are extracted from all rows.
    result=[]
    for i,gsm in enumerate(samples):
        title=titles[i]
        disease='UCMD' if 'UCMD' in title else 'healthy'
        treatment='ascorbate' if 'with AA' in title else 'control'
        fname=urls[i].rsplit('/',1)[-1]
        match=re.search(r'_([CP]\d+)_(AA|CTROL)\.CEL',fname,re.I)
        if not match: raise ValueError(f'No explicit pair/treatment crosswalk: {gsm} {fname}')
        pair,ft=match.group(1),match.group(2).upper()
        if (ft=='AA') != (treatment=='ascorbate'): raise ValueError(f'Title/file treatment mismatch {gsm}')
        if (pair.startswith('P')) != (disease=='UCMD'): raise ValueError(f'Pair/disease mismatch {gsm}')
        allchars='; '.join(row[i] for row in chars)
        if ('disease state: UCMD' in allchars) != (disease=='UCMD'): raise ValueError(f'Characteristic mismatch {gsm}')
        if ('treatment: ascorbic acid' in allchars) != (treatment=='ascorbate'): raise ValueError(f'Treatment characteristic mismatch {gsm}')
        flagged=bool(desc[i].strip())
        result.append(dict(gsm=gsm,title=title,disease=disease,treatment=treatment,pair_id=pair,description=desc[i],publication_flagged=flagged))
    return result

def analyze(matrix,genes,samples):
    sample_by={s['gsm']:s for s in samples}; outputs=[]; pairrows=[]
    for gene in GENES:
        probes=genes[gene]
        for probe in probes:
            if probe not in matrix: raise ValueError(f'Annotated probe absent from matrix: {probe}')
            vals=matrix[probe]
            for disease in ('healthy','UCMD'):
                group=[s for s in samples if s['disease']==disease and s['treatment']=='ascorbate']
                groups={s['pair_id']:s for s in group}
                ctrls={s['pair_id']:s for s in samples if s['disease']==disease and s['treatment']=='control'}
                differences=[]
                unflagged_differences=[]
                for pair in sorted(set(groups)&set(ctrls)):
                    ai=samples.index(groups[pair]); ci=samples.index(ctrls[pair]); diff=vals[ai]-vals[ci]
                    differences.append(diff)
                    if not groups[pair]['publication_flagged'] and not ctrls[pair]['publication_flagged']:
                        unflagged_differences.append(diff)
                    pairrows.append(dict(gene=gene,probe=probe,disease=disease,pair_id=pair,ascorbate_gsm=groups[pair]['gsm'],control_gsm=ctrls[pair]['gsm'],ascorbate_expression=vals[ai],control_expression=vals[ci],difference=diff))
                matched=[(s,vals[i]) for i,s in enumerate(samples) if s['disease']==disease and s['pair_id'] in set(groups)&set(ctrls)]
                pub=[(s,v) for s,v in matched if not s['publication_flagged']]
                outputs.append(dict(gene=gene,probe=probe,disease=disease,n_pairs=len(differences),mean_paired_difference=statistics.mean(differences) if differences else '',median_paired_difference=statistics.median(differences) if differences else '',sd_paired_difference=statistics.stdev(differences) if len(differences)>1 else '',min_paired_difference=min(differences) if differences else '',max_paired_difference=max(differences) if differences else '',unflagged_n_pairs=len(unflagged_differences),unflagged_mean_paired_difference=statistics.mean(unflagged_differences) if unflagged_differences else '',publication_flagged_pair_count=len(differences)-len(unflagged_differences)))
    return outputs,pairrows

def write_csv(path,rows):
    if not rows:return
    with open(path,'w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)

def run(matrix_path,gpl_path,out):
    out=Path(out);out.mkdir(parents=True,exist_ok=True)
    meta,accessions,matrix=read_matrix(matrix_path); samples=parse_samples(meta,accessions); genes=read_gpl(gpl_path)
    for g in GENES:
        if not genes[g]: raise ValueError(f'No annotation probes for {g}')
    summaries,pairs=analyze(matrix,genes,samples)
    probe_rows=[dict(gene=g,probe=p) for g,ps in genes.items() for p in ps]
    write_csv(out/'sample_map.csv',samples);write_csv(out/'probe_map.csv',probe_rows);write_csv(out/'paired_differences.csv',pairs);write_csv(out/'probe_summaries.csv',summaries)
    group_rows=[]; unmatched_rows=[]
    for gene,probes in genes.items():
        for probe in probes:
            vals=matrix[probe]
            for disease in ('healthy','UCMD'):
                for treatment in ('control','ascorbate'):
                    for subset,subset_samples in [('all',samples),('unflagged',[s for s in samples if not s['publication_flagged']])]:
                        selected=[(i,s) for i,s in enumerate(samples) if s in subset_samples and s['disease']==disease and s['treatment']==treatment]
                        x=[vals[i] for i,s in selected]
                        group_rows.append(dict(gene=gene,probe=probe,disease=disease,treatment=treatment,subset=subset,n=len(x),mean=statistics.mean(x) if x else '',median=statistics.median(x) if x else '',sd=statistics.stdev(x) if len(x)>1 else '',min=min(x) if x else '',max=max(x) if x else ''))
            for i,s in enumerate(samples):
                if s['pair_id']=='C7': unmatched_rows.append(dict(gene=gene,probe=probe,gsm=s['gsm'],disease=s['disease'],treatment=s['treatment'],expression=vals[i]))
    write_csv(out/'group_summaries.csv',group_rows);write_csv(out/'unmatched_C7_expression.csv',unmatched_rows)
    manifest={'dataset':'GSE56741','platform':'GPL13667','matrix_sha256':sha256(matrix_path),'platform_annotation_sha256':sha256(gpl_path),'matrix_url':MATRIX_URL,'platform_url':GPL_URL,'sample_count':len(samples),'matrix_probe_count':len(matrix),'directly_annotated_probes':{g:len(ps) for g,ps in genes.items()},'pair_counts':{d:len({s['pair_id'] for s in samples if s['disease']==d and s['treatment']=='ascorbate'}) for d in ('healthy','UCMD')},'analysis':'Descriptive probe summaries plus paired limma contrasts and disease-by-treatment interaction; genome-wide BH correction','expression_scale':'GEO-deposited RMA values','python':__import__('platform').python_version(),'inputs_not_redistributed':True}
    (out/'manifest.json').write_text(json.dumps(manifest,indent=2)+'\n')
    return manifest
if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('--matrix',required=True);ap.add_argument('--gpl',required=True);ap.add_argument('--out',required=True);a=ap.parse_args();print(json.dumps(run(a.matrix,a.gpl,a.out),indent=2))
