# Schema Mapping Notes Per Part 5

---
| Field Name 1        | Field Name 2            | Field Name 3               | Class Property | Data Type / Enum Conversion | Purpose in Inventory CLI               |
|---------------------|-------------------------|----------------------------|----------------|-----------------------------|----------------------------------------|
| NETBOX.id           | QUALYS.asset_id         | CROWDSTRIKE.sensor_id      | uid            | str                         | ID/key for all records                 |
| NETBOX.device_name  | QUALYS.hostname         | CROWDSTRIKE.hostname       | hostname       | str                         | Unique device/hostname for all records |
| NETBOX.primary_ip   | QUALYS.ip_address       | CROWDSTRIKE.external_ip    | ip_addr        | str                         | Unique IP address for all records      |
| NETBOX.platform     | QUALYS.operating_system | CROWDSTRIKE.os_version     | platform_os    | str                         | Operating System for all records       |
| NETBOX.last_updated | QUALYS.last_scan        | CROWDSTRIKE.last_seen      | updtd          | str                         | Last Updatged for all records          |
| NETBOX.tenant       | QUALYS.asset_group      |                            | dept           | Optional (str)              | Netbox/Qualys departments              |
| NETBOX.device_role  |                         |                            | device_role    | Optional (str)              | Netbox device role                     |
| NETBOX.site         |                         |                            | location       | Optional (str)              | Netbox location                        |
| NETBOX.status       |                         |                            | status         | Optional (str)              | Netbox status                          |
| NETBOX.environment  |                         |                            | environment    | Optional (str)              | Netbox environment                     |
|                     | QUALYS.agent_installed  |                            | inst_bool      | Optional (bool/str)         | Qualys yes/no installed                |
|                     | QUALYS.internet_exposed |                            | exp_bool       | Optional (bool/str)         | Qualys yes/no exposed                  |
|                     | QUALYS.criticality      |                            | criticality    | Optional (str)              | Qualys criticality                     |
|                     |                         | CROWDSTRIKE.local_ip       | local_ip       | Optional (str)              | Crowdstrike local IP                   |
|                     |                         | CROWDSTRIKE.logged_in_user | user           | Optional (str)              | Crowdstrike username                   |
|                     |                         | CROWDSTRIKE.device_type    | dev_type       | Optional (str)              | Crowdstrike device type                |
|                     |                         | CROWDSTRIKE.policy_appied  | policy         | Optional (str)              | Crowdstrike what policy is applied     |
|                     |                         | CROWDSTRIKE.first_seen     | first_seen     | Optional (str)              | Crowdstrike first seen                 |


# CLI Commands

## positional arguments: {pull,list,search,stats,find-ip}

* pull                Pull inventory from a source
* list                List assets
* search              Search assets by keyword
* stats               Show counts by source
* find-ip             Find assets by IP address


