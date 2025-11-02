from Agent import Agent
from report import Report
from missioncontrol import MissionControl
from inteltools import IntelTools
agent_1=Agent("agent 8200",1)
repo=Report(agent_1.report(),4,agent_1)
MissionControl.analyze_report(repo)
encryptor=IntelTools.encrypt_message("i work in 8200")
IntelTools.log_transmission(agent_1.code_name,encryptor)





