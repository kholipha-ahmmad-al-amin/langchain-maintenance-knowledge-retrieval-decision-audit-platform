import json
from pathlib import Path
class DomainError(Exception):
 def __init__(self,code,message):super().__init__(message);self.code=code
def load_knowledge(path='knowledge/maintenance_procedures.json'):return json.loads(Path(path).read_text())
def retrieve(query,actor,path='knowledge/maintenance_procedures.json'):
 if actor.get('role') not in {'maintenance-engineer','maintenance-manager','auditor'}:raise DomainError('FORBIDDEN','Role cannot access controlled maintenance knowledge')
 if not isinstance(query,str) or len(query.strip())<3:raise DomainError('VALIDATION','Query must contain at least three characters')
 words=set(query.lower().split());rows=[]
 for item in load_knowledge(path):
  score=len(words & set(item['tags']))+sum(word in item['body'].lower() for word in words)/10
  if score:rows.append((score,item))
 rows.sort(key=lambda row:row[0],reverse=True)
 if not rows:raise DomainError('NOT_FOUND','No approved procedure matched the query')
 best=rows[0][1];return {'procedure_id':best['id'],'title':best['title'],'evidence':best['body'],'approved_by':best['approved_by'],'audit':{'actor':actor['name'],'action':'knowledge.retrieved','query':query}}
