#region imports
import requests
from typing import Any, Optional
import os
from enum import Enum
from inventory_source import NetboxInventorySource, QualysInventorySource, CrowdstrikeInventorySource
from inventory_manager import InventoryManager
import argparse
import json
#endregion

#region Script Source JSON Constants
NETBOX_API_URL = "https://my.api.mockaroo.com/ironclad/netbox/inventory.json"
QUALYS_API_URL = "https://my.api.mockaroo.com/ironclad/qualys/inventory.json"
CROWDSTRIKE_API_URL = "https://my.api.mockaroo.com/ironclad/crowdstrike/inventory.json"
#endregion

MOCKAROO_API = os.environ.get("API_KEY")

#region Fetch Info from JSONs
def fetch_json(url: str) -> list[dict[str, Any]]:
    headers = {
        "X-API-Key": os.environ.get("API_KEY")
    }
    r = requests.get(url, headers=headers, timeout=10)
    if r.status_code != 200:
        raise RuntimeError(f"GET failed ({r.status_code}): {r.text[:200]}")
    data = r.json()
    if not isinstance(data, list):
        raise RuntimeError("Expected a list of records from the API.")
    # ensure dict-like records
    for i, rec in enumerate(data[:3]):
        if not isinstance(rec, dict):
            raise RuntimeError(f"Record {i} is not an object/dict.")
    return data
#endregion

#region Dataset Preview Code
# def preview_dataset(name: str, url: str) -> None:
#     data = fetch_json(url)
#     print(f"\n=== {name} PREVIEW ===")
#     print(f"Records: {len(data)}")
#     print("First record:")
#     print(data[0])
#     print("Fields:")
#     for k in data[0].keys():
#         print(" -", k)
#endregion

#region Inventory Source Exports
# inventory_source(
#     netbox_url=NETBOX_API_URL, 
#     qualys_url=QUALYS_API_URL, 
#     crowdstrike_url=CROWDSTRIKE_API_URL
# )
#endregion

#region CLI Builder
def build_manager() -> InventoryManager:
    sources = {
        "netbox": NetboxInventorySource(NETBOX_API_URL, MOCKAROO_API),
        "qualys": QualysInventorySource(QUALYS_API_URL, MOCKAROO_API),
        "crowdstrike": CrowdstrikeInventorySource(CROWDSTRIKE_API_URL, MOCKAROO_API),
    }
    return InventoryManager(sources)

def cmd_pull(args) -> None:
    mgr = build_manager()
    mgr.pull(args.source)
    s = mgr.stats()
    print("Pulled inventory.")
    print("Stats:", s)


def cmd_list(args) -> None:
    mgr = build_manager()
    mgr.pull(args.source)  # simple: list always pulls fresh
    for a in mgr.list_assets(args.source):
        print(a.summary())

def cmd_search(args) -> None:
    mgr = build_manager()
    mgr.pull(args.source)
    results = mgr.search(args.query, args.source)
    print(f"Results: {len(results)}")
    for a in results[: args.limit]:
        print(a.summary())

def cmd_stats(args) -> None:
    mgr = build_manager()
    mgr.pull(args.source)
    print("Stats:", mgr.stats())

def cmd_find_ip(args): # <-- Challenge D addition
    manager = build_manager()
    manager.pull("all")  # Pull all assets first to search across sources
    matches = manager.find_by_ip(args.ip)
    
    if not matches:
        print(f"No assets found matching IP: {args.ip}")
        return

    print(f"\nFound {len(matches)} asset(s) with IP {args.ip}:")
    for asset in matches:
        print(" ", asset.summary())
#endregion

#region Challenge C
    def print_formatted(data: Any, fmt: str) -> None: 
        """Format and print asset lists, stats, or dictionaries."""
        if fmt == "json":
            if isinstance(data, list):
                # If data is a list of Asset objects, convert each to a dict
                json_ready = [a.to_dict() if hasattr(a, "to_dict") else a for a in data]
                print(json.dumps(json_ready, indent=2))
            else:
                print(json.dumps(data, indent=2))
        else:
            # Default 'table' view
            if isinstance(data, list):
                if not data:
                    print("No records found.")
                    return
                
                # Simple text table
                header = f"{'UID':<15} {'HOSTNAME':<25} {'IP ADDR':<18} {'OS':<15}"
                print(header)
                print("-" * len(header))
                for item in data:
                    if hasattr(item, "uid"):
                        print(f"{item.uid:<15} {item.hostname:<25} {item.ip_addr or 'N/A':<18} {item.platform_os or 'N/A':<15}")
                    else:
                        print(item)
            elif isinstance(data, dict):
                print(f"{'KEY':<25} {'VALUE':<10}")
                print("-" * 37)
                for k, v in data.items():
                    print(f"{k:<25} {v:<10}")

    def cmd_list(args):
        manager = build_manager()
        manager.pull("all")
        assets = manager.list_assets(args.source)
        print_formatted(assets, args.format)

    def cmd_search(args):
        manager = build_manager()
        manager.pull("all")
        results = manager.search(args.query, args.source)[:args.limit]
        print_formatted(results, args.format)

    def cmd_stats(args):
        manager = build_manager()
        manager.pull("all")
        print_formatted(manager.stats(), args.format)

    def cmd_find_ip(args):
        manager = build_manager()
        manager.pull("all")
        matches = manager.find_by_ip(args.ip)
        print_formatted(matches, args.format)
    #endregion

def main():
    #region Dataset Previews
    # preview_dataset("NETBOX", NETBOX_API_URL)
    # preview_dataset("QUALYS", QUALYS_API_URL)
    # preview_dataset("CROWDSTRIKE", CROWDSTRIKE_API_URL)

    # print("\n=== RUNNING INVENTORY SOURCE ===")
    # # Make sure this line is present to kick off the asset printing!
    # MOCKAROO_API = os.environ.get("API_KEY")
    # # inventory_source(NETBOX_API_URL, QUALYS_API_URL, CROWDSTRIKE_API_URL, MOCKAROO_API)   

    # NetboxSrc, QualysSrc, CrowdstrikeSrc = inventory_source(
    #     NETBOX_API_URL, QUALYS_API_URL, CROWDSTRIKE_API_URL
    

    # manager = InventoryManager({
    #      "netbox": NetboxInventorySource(NETBOX_API_URL, MOCKAROO_API),
    #      "qualys": QualysInventorySource(QUALYS_API_URL, MOCKAROO_API),
    #      "crowdstrike": CrowdstrikeInventorySource(CROWDSTRIKE_API_URL, MOCKAROO_API)
    #  })

    # manager.pull("all")
    # print(f"\nPulled Assets Stats: {manager.stats()}")

    # print("\nSample Assets:")
    # for asset in manager.list_assets()[:3]:
    #     print(" ", asset.summary())
	#endregion
	
    p = argparse.ArgumentParser(prog="ironclad-inventory", description="Ironclad Unified Inventory CLI")
    sub = p.add_subparsers(dest="cmd", required=True)

    p_pull = sub.add_parser("pull", help="Pull inventory from a source")
    p_pull.add_argument("--source", choices=["netbox", "qualys", "crowdstrike", "all"], default="all")
    p_pull.set_defaults(func=cmd_pull)

    p_list = sub.add_parser("list", help="List assets")
    p_list.add_argument("--source", choices=["netbox", "qualys", "crowdstrike", "all"], default="all")
    p_list.add_argument("--format", choices=["table", "json"], default="table", help="Output format")
    p_list.set_defaults(func=cmd_list)

    
    p_search = sub.add_parser("search", help="Search assets by keyword")
    p_search.add_argument("--source", choices=["netbox", "qualys", "crowdstrike", "all"], default="all")
    p_search.add_argument("--query", required=True)
    p_search.add_argument("--limit", type=int, default=50)
    p_search.add_argument("--format", choices=["table", "json"], default="table", help="Output format")
    p_search.set_defaults(func=cmd_search)

    p_stats = sub.add_parser("stats", help="Show counts by source")
    p_stats.add_argument("--source", choices=["netbox", "qualys", "crowdstrike", "all"], default="all")
    p_stats.add_argument("--format", choices=["table", "json"], default="table", help="Output format")
    p_stats.set_defaults(func=cmd_stats)

    # p_find_ip parser - Challenge D
    p_find_ip = sub.add_parser("find-ip", help="Find assets by IP address")
    p_find_ip.add_argument("--ip", required=True, help="IP address to search for")
    p_find_ip.add_argument("--format", choices=["table", "json"], default="table", help="Output format")
    p_find_ip.set_defaults(func=cmd_find_ip)

    args = p.parse_args()
    args.func(args)
    
if __name__ == '__main__':
	main()	