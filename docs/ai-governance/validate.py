"""Read-only validation for this governance bundle; no network, product tests or writes."""
import pathlib, json, datetime, tomllib, re, sys

def validate(root):
 errors=[]
 def require(ok,description):
  if not ok:errors.append(description)
 state=json.loads((root/'docs/ai-governance/TECH-RADAR-STATE.json').read_text())
 for key in ('project_name','detected_stack','quality_gates','last_checked_utc','next_due_utc','active_cli_versions'):
  require(key in state,'missing '+key)
 last=datetime.datetime.fromisoformat(state['last_checked_utc'].replace('Z','+00:00'))
 due=datetime.datetime.fromisoformat(state['next_due_utc'].replace('Z','+00:00'))
 require(last.tzinfo is not None and due.tzinfo is not None,'UTC timestamps must be aware')
 require(due-last==datetime.timedelta(days=7),'radar interval must be exactly seven days')
 require(last.utcoffset()==datetime.timedelta(0) and due.utcoffset()==datetime.timedelta(0),'timestamps must use UTC')
 for f in ('AGENTS.md','CLAUDE.md'):
  text=(root/f).read_text();start='<!-- AI-GOVERNANCE-START -->';end='<!-- AI-GOVERNANCE-END -->'
  require(text.count(start)==1 and text.count(end)==1,f+': markers must be unique')
  block=text.split(start,1)[1].split(end,1)[0]
  require(len(block.splitlines())+2<45,f+': block exceeds context budget')
  require('90 seconds' in block and 'Two-strike' in block,f+': missing two-strike bound')
  require('now < next_due_utc' in block,f+': missing timestamp guard')
 skill=root/'.agents/skills/weekly-tech-radar/SKILL.md'
 text=skill.read_text(); require(text.startswith('---\nname: weekly-tech-radar\n'),'skill metadata')
 require('now < next_due_utc' in text and 'Acquire' in text and 'Re-read' in text,'anti-loop/concurrency gate')
 alias=root/'.claude/skills/weekly-tech-radar'
 require(alias.is_symlink(),'Claude skill must alias canonical skill')
 require((alias/'SKILL.md').resolve()==skill.resolve(),'skill alias resolves to wrong target')
 inbox=(root/'docs/ai-governance/UPGRADE-INBOX.md').read_text()
 rows=[line for line in inbox.splitlines() if line.startswith('| ') and 'بانتظار اعتماد المالك' in line]
 require(3<=len(rows)<=5,'inbox must contain three to five initial pending proposals')
 cfg=tomllib.loads((root/'.codex/config.toml').read_text())
 require(cfg.get('model')=='gpt-6.2-sol' and cfg.get('model_reasoning_effort') in ('low','medium'),'daily routing')
 require(cfg.get('agents',{}).get('default_subagent_reasoning_effort')=='low','scout default effort')
 for role,model,effort in [('fast_scout','gpt-6.2-sol','low'),('feature_builder','gpt-6.2-sol','medium'),('blind_reviewer','gpt-6.2-astra','high')]:
  entry=cfg['agents'][role]; f=root/'.codex'/entry['config_file'];data=tomllib.loads(f.read_text())
  require(data.get('model')==model and data.get('model_reasoning_effort')==effort,'Codex role '+role)
  if role!='feature_builder':require(data.get('sandbox_mode')=='read-only','review/scout source permissions')
 for file,model,effort in [('fast-scout','haiku','low'),('feature-builder','sonnet','medium'),('blind-reviewer','opus','high')]:
  text=(root/f'.claude/agents/{file}.md').read_text();front=text.split('---',2)[1]
  require(f'model: {model}' in front and f'effort: {effort}' in front,'Claude role '+file)
  if file=='fast-scout':require('tools: Read, Grep, Glob\n' in front and 'Bash' not in front,'scout must use only read tools')
  if file=='blind-reviewer':require('disallowedTools: Edit, Write, NotebookEdit' in front,'reviewer edit disallow')
 for gate in state['quality_gates']:
  require(all(gate.get(k) for k in ('command','source','execution_policy')),'quality gate must have command and source')
 return errors

if __name__=='__main__':
 root=pathlib.Path(sys.argv[1]).resolve() if len(sys.argv)>1 else pathlib.Path(__file__).resolve().parents[2]
 try:errors=validate(root)
 except Exception as error:errors=[str(error)]
 print(json.dumps({'root':str(root),'passed':not errors,'errors':errors},ensure_ascii=False))
 sys.exit(1 if errors else 0)
