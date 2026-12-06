"""Independent product-layer NLP; does not modify the frozen research protocol."""
import math
import re
import unicodedata
from collections import Counter
from itertools import combinations

EMBED_MODEL = "sentence-transformers/all-MiniLM-L6-v2"
NLI_MODEL = "cross-encoder/nli-deberta-v3-small"
AUTHORITY = re.compile(r"\b(expert|scientist|doctor|professor|insider|authority|manager|ceo|according to)\b", re.I)
DETAIL = re.compile(r"https?://|\b\d+(?:\.\d+)?\b|\b(log|report|record|receipt|test|measurement|document)\b", re.I)

def normalize(s):
    return " ".join(unicodedata.normalize("NFKC", s).casefold().split())

def validate(posts):
    if not isinstance(posts,list) or not 1<=len(posts)<=8 or not all(isinstance(p,str) and 1<=len(p.strip())<=500 for p in posts):
        raise ValueError("Select 1–8 excerpts of at most 500 characters.")

def lexical_vectors(texts):
    docs=[Counter(re.findall(r"[\w]+",normalize(t))) for t in texts]
    df=Counter(k for d in docs for k in d)
    return [{k:(1+math.log(v))*(1+math.log((len(docs)+1)/(df[k]+1))) for k,v in d.items()} for d in docs]

def cosine(a,b):
    denom=math.sqrt(sum(x*x for x in a.values())*sum(x*x for x in b.values()))
    return sum(v*b.get(k,0) for k,v in a.items())/denom if denom else 0.0

# Optional CPU-only model downloads on explicit request; no remote inference.
_MODELS = {}
def model(name):
    if name not in _MODELS:
        from transformers import AutoTokenizer, AutoModel, AutoModelForSequenceClassification
        tokenizer=AutoTokenizer.from_pretrained(name,trust_remote_code=False)
        cls=AutoModel if name==EMBED_MODEL else AutoModelForSequenceClassification
        network=cls.from_pretrained(name,trust_remote_code=False).to("cpu").eval()
        _MODELS[name]=(tokenizer,network)
    return _MODELS[name]

def neural_pairs(texts,pairs):
    import torch
    import torch.nn.functional as F
    tok,net=model(EMBED_MODEL)
    with torch.inference_mode():
        batch=tok(texts,padding=True,truncation=True,max_length=256,return_tensors="pt")
        hidden=net(**batch).last_hidden_state
        mask=batch["attention_mask"].unsqueeze(-1)
        vec=F.normalize((hidden*mask).sum(1)/mask.sum(1).clamp(min=1),p=2,dim=1)
        scores=vec @ vec.T
    tok,net=model(NLI_MODEL)
    labels={int(k):str(v).lower() for k,v in net.config.id2label.items()}
    if set(labels.values())!={"contradiction","entailment","neutral"}:
        raise ValueError("Unexpected NLI label mapping.")
    result={}
    for start in range(0,len(pairs),4):
        chunk=pairs[start:start+4]
        directions=[(a,b) for i,j in chunk for a,b in [(texts[i],texts[j]),(texts[j],texts[i])]]
        with torch.inference_mode():
            batch=tok([a for a,b in directions],[b for a,b in directions],padding=True,truncation=True,max_length=384,return_tensors="pt")
            probs=net(**batch).logits.softmax(-1).tolist()
        for k,(i,j) in enumerate(chunk):
            mapped=[{labels[n]:float(v) for n,v in enumerate(probs[t])} for t in (2*k,2*k+1)]
            result[i,j]=(float(scores[i,j]),mapped)
    return result

def ledger(posts, neural=False):
    validate(posts)
    if type(neural) is not bool:raise ValueError("Choose lightweight or neural analysis.")
    groups={}
    for i,text in enumerate(posts,1):
        k=normalize(text)
        if k not in groups:groups[k]={"id":"C"+str(len(groups)+1),"text":text,"members":[]}
        groups[k]["members"].append("P"+str(i))
    unique=list(groups.values())
    for g in unique:
        g.update(count=len(g["members"]),authority_hint=bool(AUTHORITY.search(g["text"])),detail_hint=bool(DETAIL.search(g["text"])))
    texts=[g["text"] for g in unique]
    pairs=list(combinations(range(len(unique)),2))
    measured=neural_pairs(texts,pairs) if neural and pairs else {}
    vectors=lexical_vectors(texts)
    similar=[]; conflicts=[]
    for i,j in pairs:
        ids=[unique[i]["id"],unique[j]["id"]]
        if neural:
            similarity,relations=measured[i,j]
            if max(r["contradiction"] for r in relations)>=.8:
                conflicts.append({"ids":ids,"label":"NLI flags possible contradiction"})
                continue
            if similarity>=.85:
                similar.append({"ids":ids,"similarity":round(similarity,3),"label":"Semantic similarity candidate"})
        else:
            similarity=cosine(vectors[i],vectors[j])
            if similarity>=.65:
                similar.append({"ids":ids,"similarity":round(similarity,3),"label":"Lexical similarity candidate"})
    largest=max(g["count"] for g in unique)
    dominant=[g["id"] for g in unique if g["count"]==largest] if largest>1 else []
    minority=[g["id"] for g in unique if largest>1 and g["count"]<largest and g["detail_hint"]]
    return {"method":"MiniLM cosine + bidirectional DeBERTa NLI" if neural and pairs else ("No pairs to classify" if neural else "TF-IDF cosine"),
            "posts":len(posts),"distinct":len(unique),"repeats":len(posts)-len(unique),
            "groups":unique,"similar":similar,"conflicts":conflicts,"dominant":dominant,"minority":minority,
            "nli_evaluated":bool(neural and pairs),"pairs":len(pairs)}
