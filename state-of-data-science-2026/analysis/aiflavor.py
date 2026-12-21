import html,re
from mixclass import norm,role
def label(t):
 t=norm(t)
 if re.search(r'\bintern(ship)?\b',t):return ''
 if re.search(r'\bapplied ai engineer\b',t):return 'Applied AI Engineer'
 if re.search(r'\bforward deployed (?:software |ai )?engineer\b',t):return 'FDE'
 if role(t) in ['DS','MLE']:return role(t)
 if re.search(r'\bapplied ai\b',t) and re.search(r'\bengineer\b',t):return 'Applied AI variant'
 if re.search(r'\b(?:evals?|evaluation) engineer\b',t):return 'Eval engineer'
 return role(t)
def clean(s):
 return norm(re.sub(r'<[^>]{1,250}>',' ',html.unescape(html.unescape(s))))

def classify(text):
    s = clean(text)
    def has(x):return int(bool(re.search(r'\b(?:'+x+r')\b',s)))
    train=has('train(?:ing|ed)? (?:and (?:evaluate|deploy|evaluating|deploying) )?(?:(?:large|language|machine learning|deep learning|neural|ai|ml|predictive|foundation|new|custom|statistical|transformer) ){0,4}(?:models?|networks?|llms?|classifiers?)|(?:model|distributed|llm|gpu) training|pretrain(?:ing|ed)? pipelines?|pretraining|pre training|training (?:models?|pipelines?|infrastructure|runs?|workloads?|loops?)')
    tune=has('fine tun\\w*|finetun\\w*|rlhf|post training|lora|peft')
    model=r'\b(?:llms?|large language models?|generative ai|gen ai|genai|language models?|foundation models?|claude|gpt [345]|chatgpt|agentic|ai agents?|llm agents?|multi agent|agent (?:architectures?|systems?|workflows?|sdk|and tool|frameworks?|development|behavior|orchestration)|langgraph)\b'
    ev=r'\b(?:evals?|evaling|evaluation (?:frameworks?|harness\w*|pipelines?|suites?|datasets?|systems?|tooling|metrics?|methods?|infrastructure|strategies|criteria)|(?:model|agent|llm|ai|rag|prompt|human|offline) evaluations?|llm as a judge|evaluat(?:e|ing) (?:llms?|agents?|model outputs?|model behavior|ai systems?))\b'
    agent=r'\b(?:agentic|ai agents?|multi agent|llm agents?|agents?|langgraph)\b'
    pr=r'\b(?:prototyp\w*|proofs? of concept[s]?|pocs?|reference implementations?)\b'
    def near(x,y):
     return int(any(re.search(y,s[max(0,h.start()-160):h.end()+160]) for h in re.finditer(x,s)))
    E=near(ev,model)
    P=int(bool(re.search(model,s)) and near(pr,agent))

    extra = int(bool(re.search(r'\b(?:training and (?:deploying|serving|tuning|evaluating|validating|optimizing)|model development and training|training (?:of |and optimization of )?(?:deep |large |generative )?(?:models?|llms?|neural)|train (?:and deploy |and test )?(?:[a-z]+ ){0,2}models?|pretrain|training at scale|training infrastructure|training large scale)\b',s)))
    tr = max(train, extra)
    focus = int((E or P) and not tr)
    return dict(closeeval=E, closeproto=P, tr=tr, focus=focus,
                pure=focus*(1-tune), bothclose=focus*E*P)
