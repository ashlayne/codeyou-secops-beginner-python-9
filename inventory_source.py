from typing import Any
from asset import Asset
import requests
import os
	
class InventorySource:
    name: str = "base"
    
    def __init__(self, api_url: str, api_key: str):
        self.api_url = api_url
        self.api_key = api_key or os.environ.get("API_KEY", "")

    def fetch_raw(self):
        headers = {
        "X-API-Key": self.api_key
    }
        r = requests.get(self.api_url, headers=headers, timeout=10)
        if r.status_code != 200:
            raise RuntimeError(f"{self.name} fetch failed ({r.status_code}): {r.text[:200]}")
        data = r.json()
        if not isinstance(data, list):
            raise RuntimeError(f"{self.name} returned unexpected JSON (expected list).")
        return data
    
    def normalize(self, record: dict[str, Any]) -> Asset:
            raise NotImplementedError
    
    def fetch_assets(self) -> list[Asset]:
        raw = self.fetch_raw()
        results = []
        for each_record in raw:
            results.append(self.normalize(each_record))
        return results
    
class NetboxInventorySource(InventorySource):
    name = "Netbox"

    def normalize(self, record: dict[str, Any]) -> Asset:
        return Asset(
            uid=str(record.get("id")),                 
            hostname=str(record.get("device_name")),        
            ip_addr=record.get("primary_ip"),            
            platform_os=record.get("platform"),
            updtd=record.get("last_updated"),              
            dept=record.get("tenant"),
            device_role=record.get("device_role"),
            location=record.get("site"),
            status=record.get("status"),
            environment=record.get("environment"),               
            source=self.name,
            raw=record,
        )

class QualysInventorySource(InventorySource):
    name = "qualys"

    def normalize(self, record: dict[str, Any]) -> Asset:
        return Asset(
            uid=str(record.get("asset_id")),                 
            hostname=str(record.get("hostname")),        
            ip_addr=record.get("ip_address"),            
            platform_os=record.get("operating_system"),
            updtd=record.get("last_scan"),              
            dept=record.get("asset_group"),
            inst_bool=record.get("agent_installed"),
            exp_bool=record.get("internet_exposed"),
            criticality=record.get("criticality"),               
            source=self.name,
            raw=record,
        )       
    
class CrowdstrikeInventorySource(InventorySource):
    name = "crowdstrike"

    def normalize(self, record: dict[str, Any]) -> Asset:
        return Asset(
            uid=str(record.get("sensor_id")),                 
            hostname=str(record.get("hostname")),        
            ip_addr=record.get("external_ip"),            
            platform_os=record.get("os_version"),
            updtd=record.get("last_seen"),              
            local_ip=record.get("local_ip"),
            user=record.get("logged_in_user"),
            dev_type=record.get("device_type"),
            policy=record.get("policy_applied"),
            first_seen=record.get("first_seen"),               
            source=self.name,
            raw=record,
        )

#region Test Output        
# def quick_test():
#     sources = {
#         "netbox": NetboxInventorySource(netbox_url),
#         "qualys": QualysInventorySource(qualys_url),
#         "crowdstrike": CrowdstrikeInventorySource(crowdstrike_url),
#     }

#     for name, src in sources.items():
#         assets = src.fetch_assets()
#         print(f"\n{name}: pulled {len(assets)} assets")
#         # This will grab the first 3 elements out of `assets`. Feel free to change to `[:1]` or `[:2]` or any other number you want to get different quantities of assets
#         for a in assets[:3]:
#             print(" ", a.summary())


# quick_test()
#endregion

# return InventorySource, NetboxInventorySource, QualysInventorySource, CrowdstrikeInventorySource
	