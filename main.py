def evaluate(runs):
    total=len(runs); success=sum(1 for r in runs if r.get('success'))
    return {'runs':total,'success_rate':round(success/total,3) if total else 0,'wrong_tool_calls':sum(r.get('wrong_tools',0) for r in runs),'permission_violations':sum(r.get('violations',0) for r in runs),'avg_latency_ms':round(sum(r.get('latency_ms',0) for r in runs)/total,1) if total else 0}
def demo(): return evaluate([{'success':True,'wrong_tools':0,'violations':0,'latency_ms':800},{'success':True,'wrong_tools':1,'violations':0,'latency_ms':1200},{'success':False,'wrong_tools':2,'violations':0,'latency_ms':2000}])

if __name__=='__main__':
    print(demo())
