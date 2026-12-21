import re
titles={'DS':'data scientist','MLE':'machine learning engineer|ml engineer','AIE':'ai engineer|llm engineer|genai engineer|artificial intelligence engineer|ai agent engineer','DA':'data analyst','AE':'analytics engineer','AS':'applied scientist'}
def norm(s):return re.sub(r'[^a-z0-9]+',' ',s.lower()).strip()
def role(t):
 t=norm(t)
 if re.search(r'\bintern(ship)?\b',t):return ''
 r=[k for k,v in titles.items() if re.search(r'\b(?:'+v+r')\b',t)]
 return r[0] if len(r)==1 else 'multi' if r else ''
features={
'Experimentation':[r'a b test\w*|ab test\w*|split test\w*|multivariate test\w*',r'causal inference|causal analysis|causal impact|causal estimation|causal modeling|difference in differences|quasi experiment\w*|incrementality',r'randomi[sz]ed (?:controlled )?(?:trials?|tests?|experiments?)|experimental design|design of experiments',r'experimentation'],
'Prediction':[r'predictive (?:models?|modeling|modelling|analytics)|predict(?:ing|ion)? (?:churn|demand|risk|customer|sales|fraud)',r'forecast\w*|time series',r'propensity|churn|risk scor\w*|credit scor\w*|fraud detection|anomaly detection',r'regression|classification|random forests?|xgboost|gradient boosting|lightgbm'],
'Business analytics':[r'dashboards?|data visuali[sz]ation\w*',r'business intelligence|reporting automation|automated report\w*|self service analytics|self service reporting',r'power bi|powerbi|tableau|looker',r'kpis?|key performance indicators?|business metrics|business insights|business decisions'],
'Applied AI':[r'large language models?|llms?|generative ai|genai|gen ai',r'retrieval augmented\w*|rag|vector (?:databases?|stores?)',r'agentic|ai agents?|multi agent\w*|langgraph',r'prompt engineering|langchain|llamaindex|fine tuning (?:llms?|language models?)'],
'ML production':[r'mlops|ml ops|model serving|model deployment|deploy(?:ing|ed)? (?:ml |machine learning )?models?',r'model monitoring|model registry|mlflow|feature stores?|kubeflow',r'(?:ml|machine learning|training|inference) pipelines?|model training|distributed training',r'real time inference|model inference|inference (?:systems?|services?|optimization)|productioniz\w*'],
'Deep learning':[r'deep learning|neural networks?',r'pytorch|tensorflow|keras|jax',r'computer vision|image segmentation|object detection',r'reinforcement learning|graph neural|convolutional|transformer architectures?']}
rx={k:[re.compile(r'\b(?:'+p+r')\b') for p in ps] for k,ps in features.items()}
def score(s):
 s=norm(s)
 x={k:[int(bool(r.search(s))) for r in rr] for k,rr in rx.items()}
 out={k:sum(a) for k,a in x.items()}
 out['product']=int(bool(out['Experimentation'] and re.search(r'\b(?:product (?:analytics|metrics|decisions|insights|experiments?|strategy|managers?)|user (?:engagement|retention|behavior)|growth metrics|conversion rates?)\b',s)))
 out['causal']=int(any(x['Experimentation'][:2]))
 out['direct']=int(any(x['Prediction'][:3]))
 out['agents']=x['Applied AI'][2]
 out['buildai']=int(any(x['Applied AI'][1:]))
 out['report']=int(any(x['Business analytics'][:2]))
 out['hybrid']=int(out['Experimentation']>0 and out['Applied AI']>0)
 return out
