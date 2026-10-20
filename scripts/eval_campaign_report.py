"""Aggregate saved attempts without dropping failures or rerunning providers."""
import argparse
import json
import math
from pathlib import Path
import random
import statistics
import sys

ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT))
from scripts.eval_feature_matrix import dump, wilson
from scripts.eval_live_matrix import usage_accounting


def percentile(values,q):
    values=sorted(values)
    return values[max(0,math.ceil(q*len(values))-1)] if values else None


def describe(rows):
    attempted=[r for r in rows if not r['status'].startswith('skipped')]
    groups={case:[r for r in rows if r['case']==case] for case in sorted({r['case'] for r in rows})}
    stable=sum(len(g)==2 and all(r.get('success') for r in g) for g in groups.values())
    times=[r['elapsed_seconds'] for r in attempted if r.get('elapsed_seconds') is not None]
    passed=sum(r.get('success',False) for r in rows)
    tokens=sum(r.get('tokens',0) for r in attempted)
    usage=[usage_accounting(r['calls'],r.get('decisions',[]),r.get('model_calls',0)) for r in attempted if 'calls' in r]
    return {'planned':len(rows),'attempted':len(attempted),'done':sum(r['status']=='done' for r in rows),
            'success':passed,'quality_pass':sum(r.get('quality_pass',False) for r in rows),
            'unique_cases':len(groups),'both_repeats_success_cases':stable,
            'case_success_wilson95':wilson(stable,len(groups)),
            'budget_tokens':tokens,'budget_tokens_per_success':tokens/passed if passed else None,
            'reported_tokens_known':sum(u['reported_tokens_known'] for u in usage) if usage else None,
            'usage_complete_attempts':sum(u['usage_complete'] for u in usage) if usage else None,
            'missing_usage_calls':sum(u['missing_usage_calls'] for u in usage) if usage else None,
            'untraced_budget_calls':sum(u['untraced_budget_calls'] for u in usage) if usage else None,
            'calls':sum(r.get('model_calls',0) for r in attempted),
            'mean_seconds':statistics.mean(times) if times else None,
            'p50_seconds':statistics.median(times) if times else None,'p95_seconds':percentile(times,.95),
            'known_cost_cny':sum(r['cost_cny'] for r in attempted) if attempted and all(r.get('cost_cny') is not None for r in attempted) else None}


def paired(rows,a,b):
    cases=sorted({r['case'] for r in rows});pairs=[]
    for case in cases:
        group={p:[r for r in rows if r['case']==case and r['policy']==p and 'elapsed_seconds' in r] for p in [a,b]}
        if not all(len(group[p])==2 for p in [a,b]):continue
        pairs.append({'case':case,**{p:{'tokens':statistics.mean(r['tokens'] for r in group[p]),
            'seconds':statistics.mean(r['elapsed_seconds'] for r in group[p]),'success':sum(r['success'] for r in group[p])} for p in [a,b]}})
    if not pairs:return {'pairs':[]}
    def compare(sample):
        return (1-sum(p[a]['tokens'] for p in sample)/sum(p[b]['tokens'] for p in sample),
                statistics.mean(p[a]['seconds']-p[b]['seconds'] for p in sample))
    rng=random.Random(20261017)
    samples=[compare([rng.choice(pairs) for _ in pairs]) for _ in range(10000)]
    reduction,seconds=compare(pairs)
    return {'candidate':a,'baseline':b,'unique_cases':len(pairs),'pairs':pairs,
        'budget_token_reduction':reduction,'mean_latency_difference_seconds':seconds,
        'cluster_bootstrap95_budget_token_reduction':[percentile([s[0] for s in samples],p) for p in [.025,.975]],
        'cluster_bootstrap95_latency_difference':[percentile([s[1] for s in samples],p) for p in [.025,.975]],
        'resampling_unit':'unique case, both repetitions together','bootstrap_seed':20261017,'bootstrap_samples':10000}


def main():
    p=argparse.ArgumentParser();p.add_argument('--root',default='artifacts/eval/campaign-20261017');args=p.parse_args();root=Path(args.root)
    def read(name):return json.loads((root/name).read_text(encoding='utf-8'))
    routing=read('round-03-routing/rescored-v3.json');research=read('round-03-research/summary.json')
    result={'mechanisms':read('round-01/summary.json'),'contracts_after':read('round-02-development/summary.json'),
        'contracts_holdout':read('round-02-holdout/summary.json'),'routing':{},'research':{},
        'routing_pair':paired(routing['rows'],'routed','strong'),'research_pair':paired(research['rows'],'adaptive','rag')}
    for name,data,policies in [('routing',routing,['routed','strong']),('research',research,['adaptive','rag','window','summary'])]:
        result[name]={policy:describe([r for r in data['rows'] if r['policy']==policy]) for policy in policies}
    decisions=[d for r in routing['rows'] for d in r.get('decisions',[]) if d['status']=='ok']
    result['jev']={'successful_calls':len(decisions),
        'any_field_accepted':sum(any(a.get('accepted') for a in d.get('answers',{}).values()) for d in decisions),
        'median_ms':statistics.median(d['elapsed_ms'] for d in decisions) if decisions else None,
        'min_ms':min((d['elapsed_ms'] for d in decisions),default=None),'max_ms':max((d['elapsed_ms'] for d in decisions),default=None)}
    followup=root/'round-04-learning-followup/rescored-v3.json'
    if followup.exists():
        data=json.loads(followup.read_text(encoding='utf-8'))
        result['followup']={p:describe([r for r in data['rows'] if r['policy']==p]) for p in ['routed','strong']}
    finalpath=root/'round-05-routing/summary.json'
    final=json.loads(finalpath.read_text(encoding='utf-8')) if finalpath.exists() else None
    if final and final['completed']==final['planned']:
        result['routing_final']={p:describe([r for r in final['rows'] if r['policy']==p]) for p in ['routed','strong']}
        result['routing_final_pair']=paired(final['rows'],'routed','strong')
        finaldec=[d for r in final['rows'] for d in r.get('decisions',[]) if d.get('status')=='ok']
        result['jev_final']={'successful_calls':len(finaldec),'any_field_accepted':sum(any(a.get('accepted') for a in d.get('answers',{}).values()) for d in finaldec),
            'median_ms':statistics.median(d['elapsed_ms'] for d in finaldec) if finaldec else None}
    result['live_budget_tokens_total']=sum(read(p)['charged_or_reserved_tokens'] for p in ['round-03-routing/summary.json','round-03-research/summary.json'])
    if followup.exists():result['live_budget_tokens_total']+=data['charged_or_reserved_tokens']
    if final:result['live_budget_tokens_total']+=final['charged_or_reserved_tokens']
    result['limitations']=['Fixed synthetic cases, not public benchmark or production success rate',
        'Repetitions are clustered by case; confidence intervals are exploratory with 8/4 independent cases',
        'Objective format/value checks do not establish all semantic quality',
        'Tokenizers differ across providers; token volume is not a currency savings estimate',
        'Budget tokens include unknown-usage estimates; reported_tokens_known is only the measured subset',
        'Research primary records lack per-call raw usage; reported completeness is unknown',
        'Logical model calls exclude internal HTTP connection retries; only provider billing can establish actual charges',
        'Latency includes provider network and policy retries, excluding app startup',
        'R3 primary results remain before R4 protocol repair; targeted follow-up is a separate sample']
    dump(root/'aggregate.json',result)
    lines=['# 自动汇总表','', '本文件由 scripts/eval_campaign_report.py 生成；解释与边界见 SUMMARY.md。','']
    for suite in ['routing','research','followup','routing_final']:
        if suite not in result:continue
        lines.extend([f'## {suite}','', '| 策略 | 完成并达标 / 尝试 | 客观约束通过 | 预算账本 Token | 已报告 Token 子集 | 用量完整请求 | 平均秒 | P50 秒 | P95 秒 | 两次均成功题目 |', '|---|---|---|---:|---:|---|---:|---:|---:|---|'])
        for policy,row in result[suite].items():
            usage=f"{row['usage_complete_attempts']}/{row['attempted']}" if row['usage_complete_attempts'] is not None else '未逐次审计'
            lines.append(f"| {policy} | {row['success']}/{row['planned']} | {row['quality_pass']}/{row['planned']} | {row['budget_tokens']} | {row['reported_tokens_known'] if row['reported_tokens_known'] is not None else '未知'} | {usage} | {row['mean_seconds']:.2f} | {row['p50_seconds']:.2f} | {row['p95_seconds']:.2f} | {row['both_repeats_success_cases']}/{row['unique_cases']} |")
        lines.append('')
    lines.extend(['## 按题目配对','', '下表 Token 为账本数值，缺失 usage 时含估算，不能作为实际费用。','', '| 组 | 题目 | 候选平均账本 Token | 基线平均账本 Token | 候选平均秒 | 基线平均秒 |','|---|---|---:|---:|---:|---:|'])
    for name in ['routing_pair','research_pair','routing_final_pair']:
        if name not in result:continue
        group=result[name];a,b=group['candidate'],group['baseline']
        for pair in group['pairs']:
            lines.append(f"| {name} | {pair['case']} | {pair[a]['tokens']:.0f} | {pair[b]['tokens']:.0f} | {pair[a]['seconds']:.2f} | {pair[b]['seconds']:.2f} |")
    (root/'TABLES.md').write_text('\n'.join(lines)+'\n',encoding='utf-8')
    print(json.dumps({k:result[k] for k in ['routing','research','jev','routing_final','jev_final','live_budget_tokens_total'] if k in result},ensure_ascii=False,indent=2))


if __name__=='__main__':main()
