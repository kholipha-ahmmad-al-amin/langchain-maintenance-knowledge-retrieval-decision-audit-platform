import sys,unittest
sys.path.insert(0,'src')
from retrieval import retrieve,DomainError
from decision import bounded_decision
A={'name':'Tania','role':'maintenance-engineer'}
class Tests(unittest.TestCase):
 def test_returns_approved_hydraulic_evidence(self):self.assertEqual(retrieve('hydraulic leak isolation',A)['procedure_id'],'PROC-101')
 def test_requires_authorized_role(self):
  with self.assertRaises(DomainError):retrieve('hydraulic leak',{'name':'X','role':'operator'})
 def test_requires_query(self):
  with self.assertRaises(DomainError):retrieve('x',A)
 def test_reports_absence(self):
  with self.assertRaises(DomainError):retrieve('cafeteria menu',A)
 def test_bounded_decision_keeps_retrieved_source(self):self.assertEqual(bounded_decision('hydraulic leak isolation',A)['source_procedure_id'],'PROC-101')
if __name__=='__main__':unittest.main(verbosity=2)
