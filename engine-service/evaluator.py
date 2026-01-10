import ipaddress

def ip_match(ip: str, rule_ip: str) -> bool:
    if rule_ip == "Any":
        return True
    try:
        return ipaddress.ip_address(ip) in ipaddress.ip_network(rule_ip, strict=False)
    except ValueError:
        return False

def port_match(port: int, rule_port: str) -> bool:
    return rule_port == "Any" or port == int(rule_port)

def protocol_match(protocol: str, rule_protocol: str) -> bool:
    return rule_protocol == "Any" or protocol.upper() == rule_protocol.upper()

def evaluate_packet(packet, rules):
    logs = []

    for rule in rules:
        if (
            ip_match(packet.source_ip, rule.source_ip) and
            ip_match(packet.destination_ip, rule.destination_ip) and
            port_match(packet.port, rule.port) and
            protocol_match(packet.protocol, rule.protocol)
        ):
            logs.append(f"Matched Rule #{rule.id} → {rule.action.upper()}")
            return {
                "result": rule.action.upper(),
                "matched_rule": rule.id,
                "logs": logs
            }

        logs.append(f"Checked Rule #{rule.id} → No match")

    return {
        "result": "BLOCKED",
        "matched_rule": None,
        "logs": logs
    }

