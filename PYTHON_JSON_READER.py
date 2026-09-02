import json

json_log_path = "C:/Users/lenovo/Desktop/python.py/JSON_PYTHON_READING/security_events.json"


print(f"Initializing scanning process on: {json_log_path}...\n")

with open(json_log_path, "r") as file:

    print(f"reading log files: please wait...\n")


    for line in file:

        event_data = json.loads(line)

        agent_node = event_data.get("agent")
        attacker_ip = event_data.get("data", {}).get("srcip")
        alert_level = event_data.get("rule", {}).get("level")
        alert_desc = event_data.get("rule", {}).get("description")


        if alert_level >=10 :

            print(f"[LEVEL {alert_level} EMERGENCY] {alert_desc}")
            print(f"TARGET ASSET {agent_node} | ATTACKER IP :{attacker_ip}\n")


        