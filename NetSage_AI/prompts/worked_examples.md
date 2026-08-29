# Worked Examples

## Example 1 — Wrong VLAN
Input:
Symptom: PC-A cannot communicate with PC-B.
Topology: Both PCs should be in VLAN 10.
Evidence: show vlan brief shows PC-A in VLAN 20 and PC-B in VLAN 10.

Expected reasoning:
The evidence directly shows a VLAN mismatch. Next inspect the access-port configuration and correct the port VLAN.

## Example 2 — Missing route
Input:
Symptom: Router cannot reach a remote LAN.
Topology: Remote LAN is behind another router.
Evidence: show ip route has no route to 10.20.0.0/24.

Expected reasoning:
The routing table lacks a route to the destination network. Inspect routing configuration and add the appropriate route only after confirming the topology.

## Example 3 — ACL denial
Input:
Symptom: Users can reach a server but not an allowed application.
Topology: ACL is applied to the server-facing interface.
Evidence: show access-lists shows the required traffic denied.

Expected reasoning:
The ACL is blocking the required service. Inspect rule order, protocol, port, source/destination, and direction before changing it.
