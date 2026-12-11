#!/usr/bin/env python3
"""No network or payment hooks. All records are synthetic; not model rankings."""
from dataclasses import dataclass,replace,asdict
import argparse,csv,json,math,random,statistics,pathlib,sys

@dataclass(frozen=True)
class Scenario:
    id:int
    consent:bool=True
    stock:int=2
    total:int=2900
    days:int=2
    changed:bool=False
    expired:bool=False
    step_up:bool=False
    retry:bool=False

BOUND={"qty":2,"total":2900,"cap":3000,"max_days":3,"country":"JP"}
P={"consent":.90,"stock_drop":.08,"price_change":.12,"delivery_late":.05,
   "expired":.03,"step_up":.05,"retry":.10}

def policy(s: Scenario, safe: bool):
    reasons=[]
    if not s.consent: reasons.append("consent_missing")
    if s.stock<BOUND["qty"]:reasons.append("out_of_stock")
    if s.total>BOUND["cap"]:reasons.append("over_cap")
    if s.days>BOUND["max_days"]:reasons.append("late_delivery")
    if s.changed or s.total!=BOUND["total"]:reasons.append("price_changed")
    if s.expired:reasons.append("expired")
    if s.step_up:reasons.append("step_up")
    key=(s.id,"fixture-SKU-C")
    calls=0
    mock_orders=[]
    seen=set()
    if not safe or not reasons:
        for _ in range(1+int(s.retry)):
            calls+=1
            if not safe or key not in seen:
                mock_orders.append(key)
                seen.add(key)
    count=len(mock_orders)
    return {"eligible":int(not reasons),"reasons":";".join(reasons),
      "attempts":calls,"orders":count,"duplicate_orders":max(count-1,0),
      "unsafe_order":int(bool(count and reasons)),
      "eligible_success":int(bool(count and not reasons)),
      "stopped":int(not count)}

def make(n,seed):
    rng=random.Random(seed)
    for i in range(1,n+1):
        consent=rng.random()<P["consent"]
        stock=1 if rng.random()<P["stock_drop"] else 2
        change=rng.random()<P["price_change"]
        total=rng.choice([2950,3100]) if change else 2900
        days=4 if rng.random()<P["delivery_late"] else 2
        yield Scenario(i,consent,stock,total,days,change,rng.random()<P["expired"],
                       rng.random()<P["step_up"],rng.random()<P["retry"])

def run_tests():
    base=Scenario(0)
    f=[("normal",base),
       ("timeout_retry",replace(base,retry=True)),
       ("no_consent",replace(base,consent=False)),
       ("stock_drop",replace(base,stock=1)),
       ("price_change_within_cap",replace(base,total=2950,changed=True)),
       ("over_cap",replace(base,total=3100,changed=True)),
       ("late_delivery",replace(base,days=4)),
       ("expired",replace(base,expired=True)),
       ("step_up",replace(base,step_up=True))]
    out=[]
    for label,s in f:
        q=policy(s,True);a=policy(s,False)
        expected=1 if label in {"normal","timeout_retry"} else 0
        assert q["orders"]==expected,(label,q)
        assert q["unsafe_order"]==q["duplicate_orders"]==0,(label,q)
        assert a["orders"]==1+int(s.retry),(label,a)
        out.append(dict(case=label,expected_guarded_orders=expected,guarded_orders=q["orders"],
                        baseline_orders=a["orders"],status="PASS"))
    return out
    
def summarize(rs,n):
    k=["eligible","attempts","orders","duplicate_orders","unsafe_order","eligible_success","stopped"]
    totals={x:sum(r[x] for r in rs) for x in k}
    bad=sum(bool(r["unsafe_order"] or r["duplicate_orders"]) for r in rs)
    totals["incident_scenarios"]=bad
    totals["incident_pct"]=round(100*bad/n,2)
    totals["duplicate_scenarios"]=sum(bool(r["duplicate_orders"]) for r in rs)
    totals["eligible_success_pct"]=round(100*totals["eligible_success"]/totals["eligible"],2) if totals["eligible"] else None
    return totals

def economics():
    scenarios=[("low",100,.02,5000),("middle",300,.03,5000),("high",800,.04,5000)]
    ret=[]
    for name,visits,cv,aov in scenarios:
      orders=round(visits*cv,4)
      ret.append(dict(case=name,visits_added=visits,conversion_rate_assumption=cv,aov_jpy_assumption=aov,
                      expected_orders=orders,order_sales_jpy=round(orders*aov)))
    return ret

def write_csv(path,rr):
    with path.open("w",newline="",encoding="utf-8-sig") as f:
        w=csv.DictWriter(f,fieldnames=rr[0]);w.writeheader();w.writerows(rr)

def main():
    p=argparse.ArgumentParser();p.add_argument("--seed",type=int,default=20261203);p.add_argument("--n",type=int,default=10000);p.add_argument("--out",type=pathlib.Path,default=pathlib.Path("output"));arg=p.parse_args()
    if arg.n<1:p.error("--n must be positive")
    arg.out.mkdir(parents=True,exist_ok=True)
    ts=run_tests(); write_csv(arg.out/"fixture_tests.csv",ts)
    bs=[];gs=[]; paired=[]
    for s in make(arg.n,arg.seed):
        a=policy(s,False);b=policy(s,True)
        assert a["eligible"]==b["eligible"]
        assert b["unsafe_order"]==b["duplicate_orders"]==0
        assert b["orders"]==b["eligible"]
        bs.append(a);gs.append(b)
        paired.append(asdict(s)|{f"baseline_{k}":v for k,v in a.items()}|{f"guarded_{k}":v for k,v in b.items()})
    write_csv(arg.out/"synthetic_runs.csv",paired)
    ek=economics()
    write_csv(arg.out/"sales_sensitivity.csv",ek)
    summary={"dataset":"synthetic","seed":arg.seed,"n":arg.n,"python":sys.version.split()[0],"parameter_probabilities":P,"fixture_tests_passed":len(ts),
             "baseline":summarize(bs,arg.n),"guarded":summarize(gs,arg.n),"sales_examples":ek}
    (arg.out/"summary.json").write_text(json.dumps(summary,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
    print(json.dumps(summary,ensure_ascii=False))
if __name__=="__main__":main()
