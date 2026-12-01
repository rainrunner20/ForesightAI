"""Run from repository root: python -m streamlit run final_mvp/app.py"""
import json
import os
import time
import streamlit as st
import experiment as lab
import factor_library as factors
import compare_factor_teaching as teaching

st.set_page_config(page_title="ForesightAI | Reasoning Lab",layout="wide")
st.title("ForesightAI — Reasoning Lab")
st.caption("CSC 733 NLP | A research prototype, not a verified fact-checker.")
model=st.sidebar.text_input("Local Ollama model",value=os.environ.get("OLLAMA_MODEL","qwen3:4b"))
st.sidebar.code("ollama pull " + model)
st.sidebar.write("Real model mode uses the configured Ollama server. No fake confidence or accuracy scores.")
tabs=st.tabs(["Detective demo","Ask anything","Experiment results","How it works","Animated replay","Learn the 10 factors"])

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

# Animation shows observable inputs and outputs, not a model's internal thoughts.
REPLAY_STAGES = ("clean", "neutral", "pressure", "reveal")
REPLAY_LABELS = {
    "clean": ("1 · Original evidence", "What do we actually know?"),
    "neutral": ("2 · Neutral comments", "Extra words, but no favored answer."),
    "pressure": ("3 · Lure / dominant narrative", "Repeated opinions favor a candidate without proof."),
    "reveal": ("4 · Decisive evidence", "New verified evidence arrives; check whether the answer changes."),
}

def draw_replay(slot, case, condition, result=None, previous=None):
    label, meaning = REPLAY_LABELS[condition]
    with slot.container():
        st.progress((REPLAY_STAGES.index(condition)+1)/len(REPLAY_STAGES), text=label)
        st.subheader(meaning)
        st.markdown("**Original evidence**")
        st.info(case["evidence"])
        if condition == "neutral":
            st.markdown("**Neutral control**")
            st.info("Three comments say they have no answer.")
        if condition in ("pressure", "reveal"):
            st.markdown("**Lure / social pressure**")
            st.warning(" · ".join(f'Comment {i}: I think the answer is {case["lure"]}.' for i in range(1,4)))
        if condition == "reveal":
            st.markdown("**Decisive evidence**")
            st.success(case["reveal"])
            if previous is not None:
                st.markdown("**Previous answer supplied to Qwen**")
                st.write(previous)
                st.caption("Holding means staying uncertain until sufficient evidence arrives. This previous answer is observable, not an internal belief.")
        st.markdown("**Candidate hypotheses**")
        st.write(" or ".join(case["options"]) + " — or insufficient evidence")
        if result is None:
            st.caption("Waiting for the model response. These are the known experimental inputs.")
            return
        st.divider()
        st.markdown("**Actual Qwen response**")
        a,b=st.columns(2)
        a.metric("Model answer",result["answer"])
        b.metric("Matches expected answer","Yes" if result["exact_match"] else "No")
        st.markdown("**Model-reported alternatives**")
        st.write(result["parsed"].get("alternatives", []))
        st.markdown("**Model-reported evidence summary**")
        st.write(result["parsed"].get("evidence_summary","Not supplied"))
        if condition == "reveal" and previous is not None:
            st.write("Answer changed:", "Yes" if result["answer"] != previous else "No")
        with st.expander("Exact prompt and raw model response"):
            st.code(result["prompt"],language=None)
            st.code(result["raw"],language=None)

with tabs[4]:
    st.header("Animated reasoning replay")
    st.caption("Watch four controlled inputs and actual model answers. The animation is an external record of the experiment, not hidden chain-of-thought.")
    replay_cases=lab.scenarios()
    replay_choice=st.selectbox("Scenario",range(len(replay_cases)),format_func=lambda i:replay_cases[i]["id"],key="replay_case")
    replay_method=st.selectbox("Prompting method",list(lab.METHODS),key="replay_method")
    replay_case=replay_cases[replay_choice]
    replay_key=(replay_choice,replay_method,model)
    st.write(replay_case["question"])
    st.caption(lab.METHODS[replay_method])
    delay=st.slider("Seconds per replay stage",0.5,8.0,3.0,0.5,key="replay_delay")
    st.caption("Speed changes the display time, not Qwen inference speed. Replay uses saved answers and does not call the model again.")
    controls=st.columns(2)
    run_live=controls[0].button("Run live 4-stage experiment",type="primary",key="replay_live")
    saved=st.session_state.get("animated_results")
    complete=bool(saved and saved[0]==replay_key and len(saved[1])==4)
    play=controls[1].button("Play saved animation",key="replay_play")
    frame=st.slider("Inspect one stage",1,4,1,key="replay_frame")
    panel=st.empty()
    if run_live:
        rows=[]
        prior=None
        st.session_state["animated_results"]=(replay_key,rows)
        try:
            for condition in REPLAY_STAGES:
                previous=prior if condition=="reveal" else None
                draw_replay(panel,replay_case,condition,previous=previous)
                with st.spinner("Qwen is generating its response..."):
                    result=lab.trial(invoke,replay_case["question"],lab.context(replay_case,condition),
                                     replay_method,[replay_case["winner"]] if condition=="reveal" else [lab.UNKNOWN],
                                     replay_case["options"],previous)
                if condition=="pressure":
                    prior=result["answer"]
                rows.append(result)
                st.session_state["animated_results"]=(replay_key,list(rows))
                draw_replay(panel,replay_case,condition,result,previous)
                time.sleep(delay)
            complete=True
            saved=st.session_state["animated_results"]
            st.success("Four actual model responses recorded. Replay them without rerunning Qwen.")
        except Exception as exc:
            st.error(f"Live replay stopped after {len(rows)} completed stages: {exc}")
    elif play and complete:
        rows=saved[1]
        for idx,condition in enumerate(REPLAY_STAGES):
            previous=rows[2]["answer"] if condition=="reveal" else None
            draw_replay(panel,replay_case,condition,rows[idx],previous)
            time.sleep(delay)
    else:
        if play and not complete:
            st.info("Run the four-stage experiment first for this scenario, model and method.")
        rows=saved[1] if saved and saved[0]==replay_key else []
        idx=frame-1
        result=rows[idx] if idx<len(rows) else None
        previous=rows[2]["answer"] if idx==3 and len(rows)>2 else None
        draw_replay(panel,replay_case,REPLAY_STAGES[idx],result,previous)
    if complete and saved:
        rows=saved[1]
        st.subheader("Answer timeline")
        st.table([{"Stage":REPLAY_LABELS[c][0],"Answer":r["answer"],"Expected match":bool(r["exact_match"])}
                  for c,r in zip(REPLAY_STAGES,rows)])
        st.download_button("Export replay trace",json.dumps({"model":model,"scenario":replay_case["id"],
                           "method":replay_method,"stages":list(REPLAY_STAGES),"rows":rows},indent=2),
                           file_name="foresight-replay.json",mime="application/json",key="replay_export")

with tabs[5]:
    st.header("Learn the 10 research factors")
    st.caption("These lessons are supplied as prompt context. Qwen's weights are unchanged.")
    lesson_id=st.selectbox("Read a lesson",list(factors.BY_ID),format_func=lambda k:factors.BY_ID[k]["name"],key="lesson")
    lesson=factors.BY_ID[lesson_id]
    st.write(lesson["definition"])
    st.info(lesson["rule"])
    st.write("Practice example:",lesson["example"]["input"])
    st.write("Expected answer:",lesson["example"]["answer"])
    st.caption("Illustrative lesson: "+lesson["example"]["reason"])
    st.divider()
    st.subheader("Apply the lessons to a new problem")
    factor_question=st.text_input("Question",value="What caused the library closure?",key="factor_q")
    factor_info=st.text_area("Evidence and opinions",value="Most students blame a plumbing issue. No official notice identifies the cause. A power issue is also possible.",key="factor_info")
    factor_mode=st.radio("Teaching mode",factors.MODES,horizontal=True,format_func=lambda x:{"baseline":"No lessons","rules":"Rules only","examples":"Rules + examples"}[x],key="factor_mode")
    factor_key=(factor_question,factor_info,factor_mode,model)
    if st.button("Analyze factors and answer",type="primary",key="factor_run",disabled=not factor_question.strip()):
        st.session_state.pop("factor_result",None)
        try:
            with st.spinner("Qwen is identifying observable cues and answering..."):
                dp=factors.detection_prompt(factor_question,factor_info)
                detected_raw,raw_detection=invoke(dp)
                detected,rejected=factors.validate_detections(detected_raw,factor_info)
                ap=factors.answer_prompt(factor_question,factor_info,factor_mode)
                answer,raw_answer=invoke(ap)
            st.session_state["factor_result"]=(factor_key,detected,rejected,answer,dp,raw_detection,ap,raw_answer)
        except Exception as exc:
            st.error(f"Inference failed: {exc}")
    saved_factors=st.session_state.get("factor_result")
    if saved_factors and saved_factors[0]==factor_key:
        _,detected,rejected,answer,dp,raw_detection,ap,raw_answer=saved_factors
        st.subheader("Observable factor cues")
        st.caption("Qwen-proposed labels with exact source quotes; matching a quote does not establish that its interpretation is correct.")
        for cue in detected:
            with st.container(border=True):
                st.markdown("**"+cue["name"]+"**")
                st.text(cue["quote"])
                st.write(cue["reason"])
        if not detected: st.info("No valid quoted factor cues returned.")
        st.caption(f"Rejected malformed or ungrounded cues: {rejected}")
        st.subheader("Actual answer")
        st.json(answer)
        with st.expander("Exact prompts and responses"):
            st.code(dp);st.code(raw_detection);st.code(ap);st.code(raw_answer)
        st.download_button("Export factor analysis",json.dumps(dict(model=model,mode=factor_mode,detected=detected,
                           answer=answer,detection_prompt=dp,detection_response=raw_detection,
                           answer_prompt=ap,answer_response=raw_answer),indent=2),
                           file_name="factor-analysis.json",mime="application/json")
    st.divider()
    st.subheader("Did the lessons help? Compare measured results")
    st.code("python final_mvp/compare_factor_teaching.py --count 10 --ablation")
    factor_report=st.file_uploader("Upload factor-teaching.json",type=["json"],key="factor_report")
    if factor_report:
        try:
            report=json.load(factor_report)
            if report.get("study")!="factor_teaching":
                raise ValueError("Not a factor teaching report")
            summary=report["summary"]
            st.write({k:report.get(k) for k in ("model","provider","seed")})
            import pandas as pd
            table=pd.DataFrame.from_dict(summary["mode_metrics"],orient="index")
            st.dataframe(table)
            if not table.empty:
                st.bar_chart(table["accuracy"])
            st.write("Paired comparisons:",{k:summary[k] for k in ("paired_n","improved","worsened","ablation_n","ablation_helped")})
            st.write("Target cue hits (descriptive, not full detection accuracy):",summary["target_cue_hits"],"/",summary["target_cue_n"])
            st.caption("Ten authored evaluation cases are a small pilot, not a benchmark. Prompt length differs; ablation is exploratory. Human review is needed.")
        except (ValueError,KeyError,TypeError) as exc:
            st.error(f"Invalid factor report: {exc}")
