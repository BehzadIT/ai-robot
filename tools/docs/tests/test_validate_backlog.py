import importlib.util,copy,json,tempfile,unittest
from pathlib import Path
import jsonschema,yaml
SPEC=importlib.util.spec_from_file_location("validate_backlog",Path(__file__).parents[1]/"validate_backlog.py")
v=importlib.util.module_from_spec(SPEC);SPEC.loader.exec_module(v)
class BacklogValidationTests(unittest.TestCase):
 def test_live_dossiers_validate(self): self.assertEqual([],v.validate())
 def test_discovers_directory_readmes(self): self.assertEqual(7,len(list(v.ITEMS.glob("US-*/README.md"))))
 def test_parse_frontmatter(self):
  with tempfile.TemporaryDirectory() as td:
   p=Path(td)/"README.md";p.write_text("---\nid: US-999\n---\n# body\n")
   self.assertEqual("US-999",v.parse(p)[0]["id"])
 def test_task_cycle(self): self.assertEqual(["T001","T002","T001"],v.find_cycle({"T001":["T002"],"T002":["T001"]}))
 def test_marker_replacement_preserves_surroundings(self):
  text=f"before\n{v.BEGIN}\nold\n{v.END}\nafter\n";out=v.replace(text,"new")
  self.assertTrue(out.startswith("before"));self.assertTrue(out.endswith("after\n"));self.assertIn("new",out)
 def test_plan_schema_rejects_incomplete_tdd(self):
  schema=json.loads(v.PS.read_text());task={"id":"T001","title":"x","status":"planned","depends_on":[],"parallel_safe":False,"repositories":["parent"],"subsystems":["docs"],"acceptance":["AC-001"],"test_mode":"tdd","evidence_levels":["host"],"test_support":[]}
  with self.assertRaises(jsonschema.ValidationError):jsonschema.validate({"story_id":"US-999","plan_version":1,"updated":"2026-11-19","tasks":[task]},schema)
 def test_plan_schema_accepts_static_task(self):
  schema=json.loads(v.PS.read_text());task={"id":"T001","title":"x","status":"done","depends_on":[],"parallel_safe":False,"repositories":["parent"],"subsystems":["docs"],"acceptance":["AC-001"],"test_mode":"static-only","evidence_levels":["static"],"test_support":[],"static_check":{"method":"review"}}
  jsonschema.validate({"story_id":"US-999","plan_version":1,"updated":"2026-11-19","tasks":[task]},schema)
 def test_review_profile_schema_routing(self):
  schema=json.loads(v.SS.read_text());base={"id":"US-999","title":"Test","status":"draft","priority":"medium","risk_class":"normal","review_policy_version":2,"review_profile":"delivery","owner":"parent","created":"2026-11-22","updated":"2026-11-22","dependencies":[],"references":[],"diagrams":[]}
  jsonschema.validate(base,schema)
  with self.assertRaises(jsonschema.ValidationError):jsonschema.validate(base|{"review_profile":"focused"},schema)
  with self.assertRaises(jsonschema.ValidationError):jsonschema.validate(base|{"review_profile":"readiness-delivery"},schema)
  jsonschema.validate(base|{"review_profile":"readiness-delivery","review_profile_rationale":"cross-subsystem ownership"},schema)
  with self.assertRaises(jsonschema.ValidationError):jsonschema.validate(base|{"risk_class":"tiny","review_profile":"delivery"},schema)
  jsonschema.validate(base|{"risk_class":"tiny","review_profile":"delivery","review_profile_rationale":"independent delivery confidence"},schema)
 def test_review_policy_gates(self):
  with tempfile.TemporaryDirectory() as td:
   old_root=v.ROOT;root=Path(td);v.ROOT=root
   try:
    d=root/"docs/backlog/items/US-999-test";(d/"reviews").mkdir(parents=True)
    story={"id":"US-999","title":"Test","status":"ready","priority":"medium","risk_class":"normal","review_policy_version":2,"review_profile":"readiness-delivery","owner":"parent","created":"2026-11-22","updated":"2026-11-22","dependencies":[],"references":[],"diagrams":[]}
    plan={"story_id":"US-999","plan_version":1,"updated":"2026-11-22","tasks":[]};sb="# Story\n";pb="# Plan\n"
    sp=d/"README.md";pp=d/"implementation-plan.md";sp.write_text("---\n"+yaml.safe_dump(story,sort_keys=False)+"---\n"+sb);pp.write_text("---\n"+yaml.safe_dump(plan,sort_keys=False)+"---\n"+pb)
    dd=v.canonical_digest(story,sb,"definition");pd=v.canonical_digest(plan,pb,"plan")
    inputs=[{"kind":"definition","path":str(sp.relative_to(root)),"sha256":dd},{"kind":"plan","path":str(pp.relative_to(root)),"sha256":pd}]
    review={"story_id":"US-999","review_type":"readiness","reviewed_on":"2026-11-22","reviewed_plan_version":1,"context_source":"none","delegation_id":"fresh-1","review_round":1,"correction_passes":1,"recommendation":"changes-recommended","review_basis":["AC-001"],"inputs":inputs,"findings":[{"id":"F-001","severity":"high","classification":"defect","summary":"x","binding_rule":"AC-001","evidence_locator":"x:1","confidence":"high","recommended_action":"fix","root_disposition":"accepted","root_rationale":"binding failure","verification_locator":"test:1"}],"exceptional_rereview_trigger":None}
    rp=d/"reviews/readiness.md";rp.write_text("---\n"+yaml.safe_dump(review,sort_keys=False)+"---\n# Review\n")
    errors=[];v.validate_review_policy(d,"US-999",story,sb,plan,pb,errors);self.assertEqual([],errors)
    incomplete=review|{"inputs":[inputs[0]]};rp.write_text("---\n"+yaml.safe_dump(incomplete,sort_keys=False)+"---\n# Review\n");errors=[];v.validate_review_policy(d,"US-999",story,sb,plan,pb,errors);self.assertTrue(any("exactly one plan input" in e for e in errors))
    rp.write_text("---\n"+yaml.safe_dump(review,sort_keys=False)+"---\n# Review\n")
    rp.unlink();errors=[];v.validate_review_policy(d,"US-999",story,sb,plan,pb,errors);self.assertTrue(any("requires reviews/readiness.md" in e for e in errors))
    rp.write_text("---\n"+yaml.safe_dump(review,sort_keys=False)+"---\n# Review\n")
    changed_plan=plan|{"plan_version":2};in_progress=story|{"status":"in-progress"};errors=[];v.validate_review_policy(d,"US-999",in_progress,sb,changed_plan,pb,errors);self.assertEqual([],errors)
    evidence=d/"evidence.txt";evidence.write_text("proof\n");implementation=d/"change.diff";implementation.write_text("diff proof\n")
    delivery=review|{"review_type":"delivery","delegation_id":"fresh-2","recommendation":"proceed","inputs":inputs+[{"kind":"implementation","path":str(implementation.relative_to(root)),"sha256":v.raw_sha(implementation)},{"kind":"evidence","path":str(evidence.relative_to(root)),"sha256":v.raw_sha(evidence)}],"findings":[]}
    dp=d/"reviews/delivery.md";dp.write_text("---\n"+yaml.safe_dump(delivery,sort_keys=False)+"---\n# Delivery\n")
    done=(story|{"status":"done"});sp.write_text("---\n"+yaml.safe_dump(done,sort_keys=False)+"---\n"+sb);done_meta,done_body=v.parse(sp);errors=[];v.validate_review_policy(d,"US-999",done_meta,done_body,plan,pb,errors);self.assertEqual([],errors)
    observation=copy.deepcopy(delivery);observation["findings"]=[review["findings"][0]|{"classification":"observation","binding_rule":"AC-001","root_disposition":"deferred"}]
    dp.write_text("---\n"+yaml.safe_dump(observation,sort_keys=False)+"---\n# Delivery\n");errors=[];v.validate_review_policy(d,"US-999",done,sb,plan,pb,errors);self.assertTrue(any("must not claim a binding rule" in e for e in errors))
    basis=d/"materials/safety-basis.md";basis.parent.mkdir();basis.write_text("safe basis\n")
    safety_story=story|{"status":"in-progress","risk_class":"safety-control","review_profile":"safety"};safety_plan=plan|{"plan_version":2,"safety_basis_version":2,"safety_basis_path":"materials/safety-basis.md"}
    safety=review|{"review_type":"safety-challenge","delegation_id":"fresh-3","reviewed_safety_basis_version":1,"inputs":[{"kind":"safety-basis","path":str(basis.relative_to(root)),"sha256":v.raw_sha(basis)}],"findings":[]}
    sf=d/"reviews/safety-challenge.md";sf.write_text("---\n"+yaml.safe_dump(safety,sort_keys=False)+"---\n# Safety\n")
    errors=[];v.validate_review_policy(d,"US-999",safety_story,sb,safety_plan,pb,errors);self.assertTrue(any("safety basis version is stale" in e for e in errors))
    sf.write_text("---\n"+yaml.safe_dump(safety|{"reviewed_safety_basis_version":2},sort_keys=False)+"---\n# Safety\n");errors=[];v.validate_review_policy(d,"US-999",safety_story,sb,safety_plan,pb,errors);self.assertEqual([],errors)
    basis.write_text("changed safety basis\n");errors=[];v.validate_review_policy(d,"US-999",safety_story,sb,safety_plan,pb,errors);self.assertTrue(any("stale review input" in e for e in errors))
    second=review|{"review_round":2,"exceptional_rereview_trigger":None};rp.write_text("---\n"+yaml.safe_dump(second,sort_keys=False)+"---\n# Review\n");errors=[];v.validate_review(rp,"readiness","US-999",story,sb,plan,pb,errors);self.assertTrue(any("second review round requires" in e for e in errors))
    second=review|{"delegation_id":"fresh-4","review_round":2,"exceptional_rereview_trigger":"owner-request"};rp.write_text("---\n"+yaml.safe_dump(second,sort_keys=False)+"---\n# Review\n");errors=[];v.validate_review_policy(d,"US-999",story,sb,plan,pb,errors);self.assertTrue(any("exactly one retained round-1" in e for e in errors))
    history=d/"reviews/history";history.mkdir();(history/"readiness-round-1-first.md").write_text("---\n"+yaml.safe_dump(review,sort_keys=False)+"---\n# Prior\n");errors=[];v.validate_review_policy(d,"US-999",story,sb,plan,pb,errors);self.assertEqual([],errors)
    (history/"readiness-round-1-duplicate.md").write_text("---\n"+yaml.safe_dump(review|{"delegation_id":"fresh-5"},sort_keys=False)+"---\n# Duplicate\n");errors=[];v.validate_review_policy(d,"US-999",story,sb,plan,pb,errors);self.assertTrue(any("exactly one retained round-1" in e for e in errors))
   finally:v.ROOT=old_root
 def test_diagram_pairs_exist(self):
  for src in v.BACKLOG.glob("**/diagrams/*.mmd"):self.assertTrue(src.with_suffix(".svg").is_file())
if __name__=="__main__":unittest.main()

class HistoricalDeliveryInputTests(unittest.TestCase):
 def test_completed_snapshot_survives_unrelated_current_change(self):
  from unittest.mock import patch
  import hashlib
  with tempfile.TemporaryDirectory() as td:
   root=Path(td);review=root/'review.md';target=root/'implementation.txt';target.write_text('new content')
   item={'path':'implementation.txt','sha256':hashlib.sha256(b'reviewed content').hexdigest()}
   with patch.object(v,'ROOT',root),patch.object(v,'snapshot_bytes',return_value=b'reviewed content'):
    errors=[];v.workspace_input(item,review,errors,snapshot='committed-review')
    self.assertEqual([],errors)
    errors=[];v.workspace_input(item,review,errors)
    self.assertTrue(any('stale review input' in e for e in errors))
 def test_tampered_snapshot_hash_is_rejected(self):
  from unittest.mock import patch
  with tempfile.TemporaryDirectory() as td:
   root=Path(td)
   with patch.object(v,'ROOT',root),patch.object(v,'snapshot_bytes',return_value=b'original'):
    errors=[];v.workspace_input({'path':'source.txt','sha256':'0'*64},root/'review.md',errors,snapshot='commit')
    self.assertTrue(any('stale committed review input' in e for e in errors))
 def test_missing_historical_object_fails_closed(self):
  from unittest.mock import patch
  with tempfile.TemporaryDirectory() as td:
   root=Path(td)
   with patch.object(v,'ROOT',root),patch.object(v,'snapshot_bytes',side_effect=OSError('missing')):
    errors=[];v.workspace_input({'path':'source.txt','sha256':'0'*64},root/'review.md',errors,snapshot='commit')
    self.assertTrue(any('missing committed review input' in e for e in errors))

class ReviewSnapshotSelectionTests(unittest.TestCase):
 def test_modified_staged_and_untracked_reviews_stay_live(self):
  from unittest.mock import patch
  import subprocess
  for status in [' M review.md\n','M  review.md\n','?? review.md\n']:
   with patch.object(v.subprocess,'run',return_value=subprocess.CompletedProcess([],0,status,'')) as run:
    self.assertEqual('',v.committed_review_snapshot(v.ROOT/'review.md'))
    self.assertEqual(1,run.call_count)
 def test_clean_review_selects_committed_snapshot(self):
  from unittest.mock import patch
  import subprocess
  with patch.object(v.subprocess,'run',side_effect=[subprocess.CompletedProcess([],0,'',''),subprocess.CompletedProcess([],0,'abc123\n','')]):
   self.assertEqual('abc123',v.committed_review_snapshot(v.ROOT/'review.md'))
