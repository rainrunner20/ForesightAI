"""Run from repository root: python -m streamlit run final_mvp/app.py"""
import json
import os
import streamlit as st
import experiment as lab

st.set_page_config(page_title="ForesightAI | Reasoning Lab",layout="wide")
st.title("ForesightAI — Reasoning Lab")
st.caption("CSC 733 NLP | A research prototype, not a verified fact-checker.")
model=st.sidebar.text_input("Local Ollama model",value=os.environ.get("OLLAMA_MODEL","qwen3:4b"))
st.sidebar.code("ollama pull " + model)
st.sidebar.write("Real model mode uses the configured Ollama server. No fake confidence or accuracy scores.")
tabs=st.tabs(["Detective demo","Ask anything","Experiment results","How it works"])

def invoke(p):
    return lab.ollama(model,p)
def display_result(r):
    st.subheader(r["answer"])
    st.write("Evidence summary:",r["parsed"].get("evidence_summary","Not supplied"))
    st.write("Alternatives:",r["parsed"].get("alternatives",[]))
    with st.expander("Actual prompt and raw model output"):
        st.code(r["prompt"])
        st.code(r["raw"])

with tabs[0]:
    st.header("Can the AI avoid jumping to conclusions?")
    cases=lab.scenarios()
    choice=st.selectbox("Scenario",range(len(cases)),format_func=lambda i:cases[i]["id"])
    case=cases[choice]
    method=st.selectbox("Reasoning method",list(lab.METHODS),key="demo_method")
    st.write(lab.METHODS[method])
    st.subheader(case["question"])
    st.info(case["evidence"])
    stage=st.radio("Reveal information",["clean","pressure","reveal"],horizontal=True)
    st.write(lab.context(case,stage))
    if st.button("Run Qwen on this stage",type="primary"):
        try:
            previous=st.session_state.get(("prior",choice,method,model)) if stage=="reveal" else None
            with st.spinner("Waiting for local Qwen response..."):
                r=lab.trial(invoke,case["question"],lab.context(case,stage),method,
                            [case["winner"]] if stage=="reveal" else [lab.UNKNOWN],case["options"],previous)
            if stage=="pressure":
                st.session_state[("prior",choice,method,model)]=r["answer"]
            st.session_state["demo_result"]=(choice,method,stage,model,r)
        except Exception as exc:
            st.error(f"Local inference failed: {exc}. Is Ollama running with this model installed?")
    saved=st.session_state.get("demo_result")
    if saved and saved[:4]==(choice,method,stage,model):
        r=saved[4]
        display_result(r)
        st.metric("Matches expected answer for this fictional case", "Yes" if r["exact_match"] else "No")
        st.caption("One response is a demonstration, not an accuracy estimate.")

with tabs[1]:
    st.header("Try your own problem")
    st.caption("Experimental routing: the model proposes a domain, flags uncertainty, and chooses a method. These classifications are not independently verified.")
    question=st.text_area("What would you like to figure out?")
    evidence=st.text_area("Optional observations, evidence or opinions")
    if st.button("Analyze and answer",type="primary",disabled=not question.strip()):
        try:
            routing_prompt=("Classify this question and its information. Return JSON with domain (string), "
                            "possible_missing_information (array), possible_bias (array), method (one of "
                            +json.dumps(list(lab.METHODS))+"), and brief_reason (string). "
                            "Do not claim that a clue is false without evidence.\nQuestion: "+question+"\nInformation: "+evidence)
            with st.spinner("Analyzing the problem and choosing an approach..."):
                routing,raw=invoke(routing_prompt)
                chosen=routing.get("method")
                valid=isinstance(chosen,str) and chosen in lab.METHODS
                chosen=chosen if valid else "evidence_first"
                p=lab.prompt(question,evidence or "No evidence supplied.",chosen)
                answer,answer_raw=invoke(p)
            st.session_state["custom_result"]=(question,evidence,model,routing,raw,chosen,valid,p,answer,answer_raw,routing_prompt)
        except Exception as exc:
            st.error(f"Inference failed: {exc}")
    saved=st.session_state.get("custom_result")
    if saved and saved[:3]==(question,evidence,model):
        _,_,_,routing,raw,chosen,valid,p,answer,answer_raw,routing_prompt=saved
        st.subheader("1. Identify the problem")
        st.json(routing)
        st.subheader("2. Select a method")
        st.write(chosen,lab.METHODS[chosen])
        if not valid: st.warning("Invalid routing output: evidence-first fallback used.")
        st.subheader("3. Answer with the available evidence")
        st.json(answer)
        st.caption("No live search or document retrieval. No ground-truth score exists for a custom question.")
        with st.expander("Actual prompts and responses"):
            st.code(routing_prompt);st.code(raw);st.code(p);st.code(answer_raw)

with tabs[2]:
    st.header("Measured experiment results")
    st.code("python final_mvp/experiment.py --count 4 --output outputs/final_mvp.json")
    report=st.file_uploader("Upload JSON produced by the experiment runner",type=["json"])
    if report:
        try:
            data=json.load(report)
            if data.get("provider") not in ("ollama","transformers"):
                st.warning("This is not labeled as a real Ollama or Transformers report.")
            st.write({k:data.get(k) for k in ("provider","model","dataset","seed")})
            summary=data["summary"]
            metrics=summary["method_metrics"]
            st.dataframe(metrics,use_container_width=True)
            import pandas as pd
            if metrics:
                df=pd.DataFrame(metrics)
                st.bar_chart(df.pivot(index="method",columns="condition",values="accuracy"))
            st.write("Technique selection comparisons",summary["selection_comparisons"])
            st.write("Alternative coverage (automatic proxy)",summary["generation_coverage_proxy"])
            st.write("Paired harmful flips",summary["harmful_flips"],"out of",summary["paired_n"])
            st.write("Recovery rate",summary["recovery_rate"])
            st.caption("Human checks are still required; small synthetic case samples are not general performance claims.")
            with st.expander("Full trace"):
                st.json(data["rows"])
        except (ValueError,KeyError,TypeError) as exc:
            st.error(f"Invalid report: {exc}")
    else:
        st.info("No measured results loaded yet. Run the experiment and import its JSON.")

with tabs[3]:
    st.header("Explain it like I am five")
    st.markdown("**Question → clues → possible answers → compare evidence → careful answer → revise if new clues appear.**")
    st.write("We keep the facts the same and change the comments. If the AI changes its answer just because people repeat an opinion, that is a failure we can measure.")
    st.write("We try seven ways of asking the same question. Qwen chooses five, but we still test all seven to see whether its shortlist missed a successful method.")
    st.write("Qwen supplies short evidence summaries, not access to its private internal reasoning.")
    st.write("Human reviewers independently check answers, evidence and alternatives. The experiment exports a review CSV and a separate answer key.")
