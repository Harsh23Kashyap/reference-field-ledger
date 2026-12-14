"""Independent score decomposition and pair/rank checks; normalization is a shared source input."""
from pathlib import Path
import json,math,itertools,statistics
ROOT=Path(__file__).resolve().parent

def main():
 p=ROOT/'results';data=json.loads((p/'normalized.json').read_text());ans=data['answers'];meta=data['metadata'];scenarios=json.loads((p/'scenarios.json').read_text());source=json.loads((p/'source-baseline.json').read_text());pairs=json.loads((p/'pairs.json').read_text());summary=json.loads((p/'summary.json').read_text());models=sorted(ans);families=sorted({meta[m]['family'] for m in models});expected={}
 assert set(scenarios)=={'full',*families}
 for scenario,records in scenarios.items():
  scores={}
  for m in models:
   total_terms=[]
   for c,mine in ans[m].items():
    reference=[o for o in models if o!=m and (scenario=='full' or meta[o]['family']!=scenario)]
    counts={}
    for o in reference:
     for token in ans[o].get(c,[]):counts[token]=counts.get(token,0)+1
    total=sum(counts.values());vocab=len(set(counts)|set(mine));terms=[math.log2(total+vocab)-math.log2(counts.get(a,0)+1) for a in mine]
    cell=records[m]['categories'][c]
    assert cell['reference_answers']==total and cell['vocabulary']==vocab and cell['n_answers']==len(mine)
    assert cell['answer_counts']=={a:counts.get(a,0) for a in set(mine)}
    assert abs(cell['score']-statistics.mean(terms))<1e-9
    total_terms.extend(terms)
   scores[m]=math.fsum(total_terms)/len(total_terms);assert abs(scores[m]-records[m]['score'])<1e-9
   if scenario=='full':assert abs(scores[m]-source['per_model'][m]['surprisal'])<1e-9
  expected[scenario]=scores
  ordering=sorted(scores,key=lambda m:-scores[m])
  for m in models:
   positions=[i+1 for i,o in enumerate(ordering) if abs(scores[o]-scores[m])<=1e-8]
   assert abs(records[m]['rank']-statistics.mean(positions))<1e-9
 assert len(pairs)==946 and sum(len(v) for m in ans.values() for v in m.values())==5439
 for row,(a,b) in zip(pairs,itertools.combinations(models,2)):
  assert (row['a'],row['b'])==(a,b)
  gaps={f:expected[f][a]-expected[f][b] for f in expected};base=0 if abs(gaps['full'])<=1e-8 else 1 if gaps['full']>0 else -1
  reversed_fields=[f for f in families if gaps[f]*base< -1e-8]
  assert row['baseline_sign']==base and row['reversal_scenarios']==reversed_fields
  for key,value in [('baseline_gap',gaps['full']),('minimum_gap',min(gaps.values())),('maximum_gap',max(gaps.values()))]:assert abs(row[key]-value)<1e-9
  assert row['tie_scenarios']==[f for f in families if abs(gaps[f])<=1e-8]
 for m,envelope in summary['all_scenario_rank_envelopes'].items():
  ranks=[s[m]['rank'] for s in scenarios.values()];assert envelope=={'minimum_rank':min(ranks),'maximum_rank':max(ranks)}
 assert summary['pairs_with_strict_reversal']==sum(bool(p['reversal_scenarios']) for p in pairs)
 assert summary['baseline_tied_pairs']==sum(p['baseline_sign']==0 for p in pairs)
 for family,rho in summary['rank_correlations'].items():
  assert abs(rho-statistics.correlation([scenarios['full'][m]['rank'] for m in models],[scenarios[family][m]['rank'] for m in models]))<1e-9
 assert summary['source_family_labels']==19 and summary['model_scenario_cells']==880
 print('Independent checks pass880model/scenario cells, all category terms,946pair envelopes and all rank envelopes. Source normalization reused explicitly.')
if __name__=='__main__':main()
