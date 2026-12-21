import re
patterns={
'ab':r'\ba\s*[/ -]?\s*b\s+test(?:s|ing)?\b|\bsplit test(?:ing|s)?\b',
'causal':r'\bcausal (?:inference|analysis|impact|reasoning|estimation)|\bquasi[- ]experiment|difference.in.difference',
'design':r'\bexperimental design|\bdesign of experiments|\bexperimentation\b|\brandomi[sz]ed (?:controlled )?(?:test|experiment|trial)',
'product':r'product analytics|product metrics|user engagement|user retention|growth metrics|product decisions|product insights|product experiments|user behavior',
'ml':r'\bmachine learning\b|\bml\b',
'deep':r'\bpytorch|\btensorflow|deep learning|neural network',
'gen':r'\bllms?\b|large language model|generative ai|\bgen[ -]?ai\b|\bagentic\b|\bai agents?\b',
'agents':r'\bagentic\b|\bai agents?\b',
'sql':r'\bsql\b',
'python':r'\bpython\b',
'bi':r'\bdashboards?\b|\btableau\b|power ?bi'}
pats={k:re.compile(v) for k,v in patterns.items()}
def measure(s):
 s=s.lower()
 x={k:int(bool(v.search(s))) for k,v in pats.items()}
 x['exp']=max(x['ab'],x['causal'],x['design'])
 x['strict']=max(x['ab'],x['causal'])
 x['prodexp']=x['exp']*x['product']
 return x
