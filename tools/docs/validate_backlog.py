#!/usr/bin/env python3
"""Validate directory story dossiers and the generated backlog index block."""
from __future__ import annotations
import argparse,copy,hashlib,json,re,sys,subprocess
from pathlib import Path
import jsonschema,yaml
ROOT=Path(__file__).resolve().parents[2];BACKLOG=ROOT/"docs/backlog";ITEMS=BACKLOG/"items";INDEX=BACKLOG/"README.md"
SS=ROOT/"docs/reference/schemas/story-frontmatter.schema.json";PS=ROOT/"docs/reference/schemas/implementation-plan-frontmatter.schema.json"
RS=ROOT/"docs/reference/schemas/review-frontmatter.schema.json"
BEGIN="<!-- BEGIN GENERATED STORY INDEX -->";END="<!-- END GENERATED STORY INDEX -->";ORDER=("draft","ready","in-progress","blocked","deferred","done")
def parse(p):
 t=p.read_text();
 if not t.startswith("---\n"):raise ValueError("missing YAML front matter")
 raw,body=t[4:].split("\n---\n",1);m=yaml.safe_load(raw)
 if not isinstance(m,dict):raise ValueError("front matter must be a mapping")
 return m,body
def check_schema(m,p,s,errors):
 v=jsonschema.Draft202012Validator(json.loads(s.read_text()),format_checker=jsonschema.FormatChecker())
 for e in sorted(v.iter_errors(m),key=lambda x:list(x.absolute_path)): errors.append(f"{p.relative_to(ROOT)}:{'.'.join(map(str,e.absolute_path)) or '<root>'}: {e.message}")
def canonical_digest(meta,body,kind):
 m=copy.deepcopy(meta)
 if kind=="definition":
  for k in ("status","updated","completed","blocked_from","blocker","unblock_condition","deferral_reason","reactivation_trigger","evidence"):m.pop(k,None)
 elif kind=="plan":
  m.pop("updated",None)
  for task in m.get("tasks",[]):task.pop("status",None)
 else:raise ValueError(f"unknown canonical digest kind {kind}")
 normalized=body.replace("\r\n","\n")
 payload=json.dumps(m,sort_keys=True,separators=(",",":"))+"\n---\n"+normalized
 return hashlib.sha256(payload.encode()).hexdigest()
def raw_sha(path):return hashlib.sha256(path.read_bytes()).hexdigest()
def basis_digest(inputs):
 return hashlib.sha256(json.dumps(sorted(inputs,key=lambda x:x["path"]),sort_keys=True,separators=(",",":")).encode()).hexdigest()
def committed_review_snapshot(review_path):
 """Use the committed review's delivery snapshot; uncommitted reviews stay live."""
 rel=review_path.relative_to(ROOT).as_posix()
 status=subprocess.run(["git","-C",str(ROOT),"status","--porcelain","--",rel],capture_output=True,text=True)
 if status.returncode or status.stdout.strip():return ""
 result=subprocess.run(["git","-C",str(ROOT),"log","-1","--format=%H","--",rel],capture_output=True,text=True)
 return result.stdout.strip() if result.returncode==0 else ""
def snapshot_bytes(revision,rel):
 """Read parent files or the submodule revision pinned by that parent commit."""
 parts=Path(rel).parts
 entry=subprocess.check_output(["git","-C",str(ROOT),"ls-tree",revision,"--",parts[0]],stderr=subprocess.DEVNULL).decode()
 if entry.startswith("160000 "):
  child_sha=entry.split()[2]
  return subprocess.check_output(["git","-C",str(ROOT/parts[0]),"show",child_sha+":"+Path(*parts[1:]).as_posix()],stderr=subprocess.DEVNULL)
 return subprocess.check_output(["git","-C",str(ROOT),"show",revision+":"+rel],stderr=subprocess.DEVNULL)
def workspace_input(item,path,errors,canonical=None,snapshot=None):
 rel=item.get("path","");target=(ROOT/rel).resolve()
 try:target.relative_to(ROOT.resolve())
 except ValueError:errors.append(f"{path.relative_to(ROOT)}: input escapes workspace: {rel}");return
 if snapshot and canonical is None:
  try:expected=hashlib.sha256(snapshot_bytes(snapshot,rel)).hexdigest()
  except (subprocess.CalledProcessError,OSError):
   errors.append(f"{path.relative_to(ROOT)}: missing committed review input {rel}");return
  if item.get("sha256")!=expected:errors.append(f"{path.relative_to(ROOT)}: stale committed review input {rel}")
  return
 if not target.is_file():errors.append(f"{path.relative_to(ROOT)}: missing review input {rel}");return
 expected=canonical if canonical is not None else raw_sha(target)
 if item.get("sha256")!=expected:errors.append(f"{path.relative_to(ROOT)}: stale review input {rel}")
def validate_review(path,expected_type,sid,story,story_body,plan,plan_body,errors):
 try:m,b=parse(path);check_schema(m,path,RS,errors)
 except Exception as e:errors.append(f"{path.relative_to(ROOT)}: {e}");return None
 if m.get("story_id")!=sid:errors.append(f"{path.relative_to(ROOT)}: story_id mismatch")
 if m.get("review_type")!=expected_type:errors.append(f"{path.relative_to(ROOT)}: expected review_type {expected_type}")
 if m.get("review_round")==1 and m.get("exceptional_rereview_trigger") is not None:errors.append(f"{path.relative_to(ROOT)}: first review round cannot claim an exceptional re-review trigger")
 if m.get("review_round")==2 and m.get("exceptional_rereview_trigger") is None:errors.append(f"{path.relative_to(ROOT)}: second review round requires an exceptional re-review trigger")
 ids=[f.get("id") for f in m.get("findings",[])]
 if len(ids)!=len(set(ids)):errors.append(f"{path.relative_to(ROOT)}: duplicate finding ID")
 for f in m.get("findings",[]):
  if f.get("classification")=="observation" and f.get("binding_rule") is not None:errors.append(f"{path.relative_to(ROOT)}: observation {f.get('id')} must not claim a binding rule")
  if f.get("classification")!="observation" and not f.get("binding_rule"):errors.append(f"{path.relative_to(ROOT)}: blocking candidate {f.get('id')} requires a binding rule")
 if expected_type!="safety-challenge" and m.get("reviewed_plan_version")!=plan.get("plan_version"):errors.append(f"{path.relative_to(ROOT)}: reviewed_plan_version is stale")
 if expected_type=="safety-challenge" and m.get("reviewed_safety_basis_version")!=plan.get("safety_basis_version"):errors.append(f"{path.relative_to(ROOT)}: safety basis version is stale")
 dd=canonical_digest(story,story_body,"definition");pd=canonical_digest(plan,plan_body,"plan")
 snapshot=committed_review_snapshot(path) if story.get("status")=="done" and expected_type=="delivery" else None
 seen=set();kinds=[]
 for item in m.get("inputs",[]):
  rel=item.get("path");kinds.append(item.get("kind"))
  if rel in seen:errors.append(f"{path.relative_to(ROOT)}: duplicate review input {rel}")
  seen.add(rel);canonical=dd if item.get("kind")=="definition" else pd if item.get("kind")=="plan" else None;workspace_input(item,path,errors,canonical,snapshot)
 if expected_type in {"readiness","delivery"}:
  expected_definition=(path.parent.parent/"README.md").relative_to(ROOT).as_posix();expected_plan=(path.parent.parent/"implementation-plan.md").relative_to(ROOT).as_posix()
  definitions=[i for i in m.get("inputs",[]) if i.get("kind")=="definition"];plans=[i for i in m.get("inputs",[]) if i.get("kind")=="plan"]
  if len(definitions)!=1 or definitions[0].get("path")!=expected_definition:errors.append(f"{path.relative_to(ROOT)}: review requires exactly one definition input at {expected_definition}")
  if len(plans)!=1 or plans[0].get("path")!=expected_plan:errors.append(f"{path.relative_to(ROOT)}: review requires exactly one plan input at {expected_plan}")
 if expected_type=="delivery":
  if "implementation" not in kinds:errors.append(f"{path.relative_to(ROOT)}: delivery requires an implementation input")
  if "evidence" not in kinds:errors.append(f"{path.relative_to(ROOT)}: delivery requires an evidence input")
 if expected_type=="safety-challenge":
  basis_path=plan.get("safety_basis_path")
  expected_basis=(path.parent.parent/basis_path).relative_to(ROOT).as_posix() if basis_path else None
  bases=[i for i in m.get("inputs",[]) if i.get("kind")=="safety-basis"]
  if not expected_basis or len(bases)!=1 or bases[0].get("path")!=expected_basis:errors.append(f"{path.relative_to(ROOT)}: safety challenge requires exactly one configured safety-basis input")
 return m
def validate_review_round_history(review_dir,typ,current,sid,errors):
 records=[]
 for hp in sorted((review_dir/"history").glob(f"{typ}-round-*.md")):
  try:hm,_=parse(hp);check_schema(hm,hp,RS,errors)
  except Exception as e:errors.append(f"{hp.relative_to(ROOT)}: {e}");continue
  if hm.get("story_id")!=sid or hm.get("review_type")!=typ:errors.append(f"{hp.relative_to(ROOT)}: review history identity mismatch")
  records.append((hp,hm))
 rounds=[m.get("review_round") for _,m in records]
 if current.get("review_round")==1 and records:errors.append(f"{review_dir.relative_to(ROOT)}: round 1 cannot have prior policy-v2 {typ} history")
 if current.get("review_round")==2:
  if rounds.count(1)!=1:errors.append(f"{review_dir.relative_to(ROOT)}: round 2 requires exactly one retained round-1 {typ} review")
  if any(r!=1 for r in rounds):errors.append(f"{review_dir.relative_to(ROOT)}: round 2 cannot have additional retained {typ} rounds")
 ids=[current.get("delegation_id")]+[m.get("delegation_id") for _,m in records]
 if len(ids)!=len(set(ids)):errors.append(f"{review_dir.relative_to(ROOT)}: review rounds require distinct delegation IDs")
def validate_review_policy(d,sid,story,story_body,plan,plan_body,errors):
 if story.get("review_policy_version")!=2:return
 status=story.get("blocked_from") if story.get("status")=="blocked" else story.get("status")
 profile=story.get("review_profile");review_dir=d/"reviews";required=[]
 if status=="ready" and profile in {"readiness-delivery","safety"}:required.append(("readiness","readiness.md"))
 if status=="done" and profile in {"delivery","readiness-delivery","safety"}:required.append(("delivery","delivery.md"))
 if status in {"ready","in-progress","done"} and profile=="safety":required.append(("safety-challenge","safety-challenge.md"))
 parsed=[]
 for typ,name in required:
  p=review_dir/name
  if not p.is_file():errors.append(f"{d.relative_to(ROOT)}: review profile {profile} requires reviews/{name}")
  else:
   current=validate_review(p,typ,sid,story,story_body,plan,plan_body,errors);parsed.append(current)
   if current:validate_review_round_history(review_dir,typ,current,sid,errors)
 ids=[m.get("delegation_id") for m in parsed if m]
 if len(ids)!=len(set(ids)):errors.append(f"{d.relative_to(ROOT)}: required review artifacts need distinct delegation IDs")
 if profile=="safety":
  if "safety_basis_version" not in plan:errors.append(f"{d.relative_to(ROOT)}: safety profile requires plan safety_basis_version")
  if "safety_basis_path" not in plan:errors.append(f"{d.relative_to(ROOT)}: safety profile requires plan safety_basis_path")
def find_cycle(g):
 seen=set();stack=[]
 def visit(n):
  if n in stack:return stack[stack.index(n):]+[n]
  if n in seen:return None
  stack.append(n)
  for d in g.get(n,[]):
   c=visit(d)
   if c:return c
  stack.pop();seen.add(n)
 for n in g:
  c=visit(n)
  if c:return c
def block(records):
 out=[]
 for status in ORDER:
  rows=sorted(((p,m) for p,m in records if m.get("status")==status),key=lambda x:x[1].get("id",""))
  if not rows:continue
  out += [f"### {status.replace('-',' ').title()}","","| ID | Title | Priority | Dependencies |","| --- | --- | --- | --- |"]
  for p,m in rows:
   deps=", ".join(f"{d['id']} ({d['kind']})" for d in m.get("dependencies",[])) or "—"
   out.append(f"| `{m['id']}` | [{m['title']}]({p.relative_to(BACKLOG).as_posix()}) | {m['priority']} | {deps} |")
  out.append("")
 return "\n".join(out).rstrip()
def replace(text,new):
 if text.count(BEGIN)!=1 or text.count(END)!=1:raise ValueError("index markers must occur exactly once")
 a,r=text.split(BEGIN);_,b=r.split(END);return f"{a}{BEGIN}\n{new}\n{END}{b}"
def validate(write=False):
 errors=[];records=[];stories={};plans={}
 for d in sorted(ITEMS.glob("US-[0-9][0-9][0-9]-*")):
  if not d.is_dir():continue
  p=d/"README.md"
  try:m,b=parse(p)
  except Exception as e:errors.append(f"{p.relative_to(ROOT)}: {e}");continue
  check_schema(m,p,SS,errors);sid=m.get("id","");acs=set(re.findall(r"\bAC-[0-9]{3}\b",b))
  if not d.name.startswith(f"{sid}-"):errors.append(f"{p.relative_to(ROOT)}: directory must start with {sid}-")
  if f"# {sid}: {m.get('title','')}" not in b:errors.append(f"{p.relative_to(ROOT)}: H1 must match metadata")
  if m.get("status")!="draft" and not acs:errors.append(f"{p.relative_to(ROOT)}: non-draft story needs acceptance IDs")
  for dg in m.get("diagrams",[]):
   src=d/dg["path"]
   if not src.is_file() or not src.with_suffix(".svg").is_file():errors.append(f"{p.relative_to(ROOT)}: diagram pair missing for {dg['path']}")
  plan=d/"implementation-plan.md"
  if m.get("status")!="draft" and not plan.is_file():errors.append(f"{p.relative_to(ROOT)}: {m.get('status')} story requires implementation-plan.md")
  if plan.is_file():
   try:pm,pb=parse(plan);check_schema(pm,plan,PS,errors);plans[sid]=(pm,pb,acs,plan);validate_review_policy(d,sid,m,b,pm,pb,errors)
   except Exception as e:errors.append(f"{plan.relative_to(ROOT)}: {e}")
  stories[sid]=m;records.append((p,m))
 for sid,m in stories.items():
  for dep in m.get("dependencies",[]):
   if dep["id"] not in stories:errors.append(f"{sid}: unknown dependency {dep['id']}")
 c=find_cycle({s:[d["id"] for d in m.get("dependencies",[]) if d["kind"]=="blocks"] for s,m in stories.items()})
 if c:errors.append("blocking dependency cycle: "+" -> ".join(c))
 for sid,(pm,pb,acs,path) in plans.items():
  if pm.get("story_id")!=sid:errors.append(f"{path.relative_to(ROOT)}: story_id mismatch")
  tasks=pm.get("tasks",[]);ids=[t.get("id") for t in tasks];g={t.get("id"):t.get("depends_on",[]) for t in tasks}
  if len(ids)!=len(set(ids)):errors.append(f"{path.relative_to(ROOT)}: duplicate task ID")
  for t in tasks:
   for d in t.get("depends_on",[]):
    if d not in g:errors.append(f"{path.relative_to(ROOT)}: {t.get('id')} unknown dependency {d}")
   for a in t.get("acceptance",[]):
    if a not in acs:errors.append(f"{path.relative_to(ROOT)}: {t.get('id')} unknown acceptance {a}")
  tc=find_cycle(g)
  if tc:errors.append(f"{path.relative_to(ROOT)}: task cycle {' -> '.join(tc)}")
  covered={a for t in tasks for a in t.get("acceptance",[])}
  if stories[sid].get("status")!="draft" and acs-covered:errors.append(f"{path.relative_to(ROOT)}: uncovered acceptance IDs {sorted(acs-covered)}")
  if stories[sid].get("status")=="done" and any(t.get("status") not in {"done","skipped"} for t in tasks):errors.append(f"{path.relative_to(ROOT)}: done story has open tasks")
  for h in ("Architecture And Boundaries","Pattern Analysis","Change Map","Diagram Index","Test Strategy And Doubles","Task Graph","Detailed Tasks","Physical Gates","Traceability","Plan Change Log"):
   if f"## {h}" not in pb:errors.append(f"{path.relative_to(ROOT)}: missing ## {h}")
 if not records:errors.append("no backlog stories found")
 try:
  current=INDEX.read_text();expected=replace(current,block(records))
  if write and not errors:INDEX.write_text(expected)
  elif current!=expected:errors.append("docs/backlog/README.md: generated index block is stale; run --write-index")
 except Exception as e:errors.append(f"docs/backlog/README.md: {e}")
 return errors
def main():
 ap=argparse.ArgumentParser();ap.add_argument("--write-index",action="store_true");a=ap.parse_args();es=validate(a.write_index)
 if es:
  for e in es:print("ERROR:",e,file=sys.stderr)
  return 1
 print(f"Backlog valid: {len(list(ITEMS.glob('US-*/README.md')))} stories.");return 0
if __name__=="__main__":raise SystemExit(main())
