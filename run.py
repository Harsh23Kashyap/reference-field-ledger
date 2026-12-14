"""Reproduce the tagged census and enumerate every single-family reference omission."""
from pathlib import Path
from collections import Counter
import importlib.util,itertools,json,math,numpy as np
ROOT=Path(__file__).resolve().parent
STUDY=ROOT/'sources/published/studies/consensus'
TOL=1e-8

def rounded(x):
 if isinstance(x,dict):return {k:rounded(v) for k,v in x.items()}
 if isinstance(x,list):return [rounded(v) for v in x]
 return round(x,10) if isinstance(x,float) else x

def rank(scores):
 return {m:1+sum(v>scores[m]+TOL for v in scores.values())+(sum(abs(v-scores[m])<=TOL for v in scores.values())-1)/2 for m in scores}

def calculate(ans,meta,omit):
 models=sorted(ans);cats=sorted({c for m in ans for c in ans[m]});result={}
 for m in models:
  values=[];by_cat={}
  for c in cats:
   mine=ans[m].get(c,[]);others=[a for o in models if o!=m and (omit is None or meta[o]['family']!=omit) for a in ans[o].get(c,[])]
   if not mine or not others:continue
   pool=Counter(others);vocab=len(set(others)|set(mine));denom=len(others)+vocab
   terms=[-math.log2((pool.get(a,0)+1)/denom) for a in mine]
   values.extend(terms);by_cat[c]={'score':sum(terms)/len(terms),'n_answers':len(mine),'reference_answers':len(others),'vocabulary':vocab,'answer_counts':{a:pool.get(a,0) for a in sorted(set(mine))}}
  result[m]={'score':sum(values)/len(values),'n_answers':len(values),'categories':by_cat}
 ranks=rank({m:v['score'] for m,v in result.items()})
 for m in result:result[m]['rank']=ranks[m]
 return result

def sign(x):return 0 if abs(x)<=TOL else 1 if x>0 else -1

def main():
 spec=importlib.util.spec_from_file_location('published_census',STUDY/'analyze.py');source=importlib.util.module_from_spec(spec);spec.loader.exec_module(source)
 baseline=source.analyze(STUDY);ans=source.load(STUDY);models=sorted(ans);cats=sorted({c for m in ans for c in ans[m]})
 for c in cats:
  pool=Counter(a for m in models for a in ans[m].get(c,[]));stems={w:w[:-1] for w in pool if w.endswith('s') and w[:-1] in pool}
  for m in models:
   if c in ans[m]:ans[m][c]=[stems.get(a,a) for a in ans[m][c]]
 meta={m['label']:m for m in json.loads((STUDY/'spec/models.json').read_text())['models']};families=sorted({meta[m]['family'] for m in models})
 assert len(models)==44 and len(cats)==31 and sum(len(ans[m][c]) for m in models for c in ans[m])==5439
 aliases=json.loads((ROOT/'paper-label-aliases.json').read_text());paper={aliases.get(m,m):v for m,v in json.loads((ROOT/'paper-scorecard.json').read_text()).items()};assert set(paper)==set(models)
 scenarios={'full':calculate(ans,meta,None)}
 for family in families:scenarios[family]=calculate(ans,meta,family)
 for m in models:
  assert abs(scenarios['full'][m]['score']-baseline['per_model'][m]['surprisal'])<1e-10
  assert abs(baseline['per_model'][m]['surprisal']-paper[m])<=.00500001,(m,'paper score mismatch')
 pairs=[]
 for a,b in itertools.combinations(models,2):
  gaps={scenario:values[a]['score']-values[b]['score'] for scenario,values in scenarios.items()};base=sign(gaps['full']);reversals=[f for f in families if base and sign(gaps[f])==-base]
  pairs.append({'a':a,'b':b,'baseline_gap':gaps['full'],'baseline_sign':base,'minimum_gap':min(gaps.values()),'maximum_gap':max(gaps.values()),'reversal_scenarios':reversals,'tie_scenarios':[f for f in families if sign(gaps[f])==0]})
 envelopes={m:{'minimum_rank':min(s[m]['rank'] for s in scenarios.values()),'maximum_rank':max(s[m]['rank'] for s in scenarios.values())} for m in models}
 correlations={f:float(np.corrcoef([scenarios['full'][m]['rank'] for m in models],[scenarios[f][m]['rank'] for m in models])[0,1]) for f in families}
 summary={'rank_correlations':correlations,'models':44,'categories':31,'attempted_answers':5456,'valid_answers':5439,'source_family_labels':len(families),'omissions':len(families),'model_scenario_cells':len(models)*len(scenarios),'pairs':len(pairs),'baseline_tied_pairs':sum(p['baseline_sign']==0 for p in pairs),'pairs_with_strict_reversal':sum(bool(p['reversal_scenarios']) for p in pairs),'all_scenario_rank_envelopes':envelopes,'scope':'Retrospective finite reference sensitivity, not confidence intervals, new model samples or quality rankings.'}
 out=ROOT/'results';out.mkdir(exist_ok=True)
 payloads={'source-baseline.json':baseline,'normalized.json':{'answers':ans,'metadata':{m:{'family':meta[m]['family']} for m in models},'prompts':json.loads((STUDY/'spec/stimulus.json').read_text())['scenes']},'scenarios.json':scenarios,'pairs.json':pairs,'summary.json':summary}
 for name,body in payloads.items():(out/name).write_text(json.dumps(rounded(body),separators=(',',':'),ensure_ascii=False)+'\n')
 print(json.dumps({k:v for k,v in summary.items() if k!='all_scenario_rank_envelopes'},indent=2))
if __name__=='__main__':main()
