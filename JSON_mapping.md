=== NETBOX PREVIEW ===\
Records: 408\
First record:
{'id': 1, 'device_name': 'web-752', 'device_role': 'server', 'primary_ip': '147.149.196.21', 'platform': 'Windows', 'site': 'dc-east', 'tenant': 'HR', 'status': 'staged', 'environment': 'dev', 'last_updated': '12/13/2020'}

Fields:
 - id
 - device_name
 - device_role
 - primary_ip
 - platform
 - site
 - tenant
 - status
 - environment
 - last_updated

 === QUALYS PREVIEW ===\
Records: 384\
First record:
{'asset_id': 'cbfab7a2-5655-4070-9a38-986e2d638a56', 'hostname': 'photobucket.com', 'ip_address': '230.30.154.87', 'operating_system': 'Windows Server 2019', 'agent_installed': True, 'internet_exposed': False, 'asset_group': 'Production', 'criticality': 'medium', 'last_scan': '2/28/2018'}

Fields:
 - asset_id
 - hostname
 - ip_address
 - operating_system
 - agent_installed
 - internet_exposed
 - asset_group
 - criticality
 - last_scan

 === CROWDSTRIKE PREVIEW ===\
Records: 551\
First record:
{'sensor_id': '39b00610-81ac-46b2-9ecb-dc239f1be233', 'hostname': 'yahoo.co.jp', 'local_ip': '224.215.182.42', 'external_ip': '109.213.62.171', 'os_version': 'macOS Ventura', 'logged_in_user': 'otown0', 'device_type': 'laptop', 'policy_applied': 'standard', 'first_seen': '4/25/2029', 'last_seen': '1/26/2029'}

Fields:
 - sensor_id
 - hostname
 - local_ip
 - external_ip
 - os_version
 - logged_in_user
 - device_type
 - policy_applied
 - first_seen
 - last_seen

 | Field Name 1                  | Field Name 2            | Field Name 3               | Class Property | Data Type / Enum Conversion | Purpose in Inventory CLI |
| ----------------------------- | ----------------------- | -------------------------- | -------------- | --------------------------- | ------------------------ |
| NETBOX.id | QUALYS.asset_id         | CROWDSTRIKE.sensor_id      | uid            |                             |                          |
| NETBOX.device_name            | QUALYS.hostname         | CROWDSTRIKE.hostname       | hostname       |                             |                          |
| NETBOX.primary_ip             | QUALYS.ip_address       | CROWDSTRIKE.external_ip    | ip_addr        |                             |                          |
| NETBOX.platform               | QUALYS.operating_system | CROWDSTRIKE.os_version     | platform_os    |                             |                          |
| NETBOX.last_updated           | QUALYS.last_scan        | CROWDSTRIKE.last_seen      | updtd          |                             |                          |
| NETBOX.tenant                 | QUALYS.asset_group      |                            | dept           |                             |                          |
| NETBOX.device_role            |                         |                            | device_role    |                             |                          |
| NETBOX.site                   |                         |                            | location       |                             |                          |
| NETBOX.status                 |                         |                            | status         |                             |                          |
| NETBOX.environment            |                         |                            | environment    |                             |                          |
|                               | QUALYS.agent_installed  |                            | inst_bool      |                             |                          |
|                               | QUALYS.internet_exposed |                            | exp_bool       |                             |                          |
|                               | QUALYS.criticality      |                            | criticality    |                             |                          |
|                               |                         | CROWDSTRIKE.local_ip       | local_ip       |                             |                          |
|                               |                         | CROWDSTRIKE.logged_in_user | user           |                             |                          |
|                               |                         | CROWDSTRIKE.device_type    | dev_type       |                             |                          |
|                               |                         | CROWDSTRIKE.policy_appied  | policy         |                             |                          |
|                               |                         | CROWDSTRIKE.first_seen     | first_seen     |                             |                          |

