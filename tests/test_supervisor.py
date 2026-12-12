import unittest
from src.main import Agent, Supervisor
class SupervisorTests(unittest.TestCase):
 def test_delegates_to_agents(self):
  s=Supervisor([Agent("one",lambda t:"done:"+t)])
  self.assertEqual(s.run("task"),[("one","done:task")])
 def test_empty_task_rejected(self):
  with self.assertRaises(ValueError): Supervisor([]).run(" ")
if __name__=="__main__": unittest.main()
