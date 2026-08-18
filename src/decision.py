import json
from retrieval import retrieve,DomainError

SCHEMA={"type":"object","properties":{"recommended_action":{"type":"string"},"risk_level":{"type":"string","enum":["low","medium","high"]},"source_procedure_id":{"type":"string"}},"required":["recommended_action","risk_level","source_procedure_id"],"additionalProperties":False}

def bounded_decision(query,actor,model_client=None):
 evidence=retrieve(query,actor)
 if model_client is None:
  return {"recommended_action":evidence['evidence'],"risk_level":"high" if 'isolate' in evidence['evidence'].lower() else "medium","source_procedure_id":evidence['procedure_id'],"audit":evidence['audit']}
 response=model_client.chat.completions.create(model='gpt-5-mini',messages=[{"role":"system","content":"Use only the approved procedure evidence. Output JSON."},{"role":"user","content":json.dumps(evidence)}],response_format={"type":"json_schema","json_schema":{"name":"maintenance_decision","strict":True,"schema":SCHEMA}})
 output=json.loads(response.choices[0].message.content)
 if output['source_procedure_id']!=evidence['procedure_id']:raise DomainError('VALIDATION','Model output cited an unapproved procedure')
 output['audit']=evidence['audit'];return output
