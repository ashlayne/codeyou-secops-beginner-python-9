from inventory_source import InventorySource
from asset import Asset

class InventoryManager:
    def __init__(self, sources: dict[str, "InventorySource"]):
        self.sources = sources
        self.assets: list[Asset] = []

    def pull(self, source: str) -> None:
        self.assets.clear()
        if source == "all":
            for src in self.sources.values():
                self.assets.extend(src.fetch_assets())
        else:
            if source not in self.sources:
                raise ValueError(f"Unknown source: {source}")
            self.assets.extend(self.sources[source].fetch_assets())

        #region Challenge A

        raw_assets: list[Asset] = []
        if source == "all":
            for src in self.sources.values():
                raw_assets.extend(src.fetch_assets())
        else:
            if source not in self.sources:
                raise ValueError(f"Unknown source: {source}")
            raw_assets.extend(self.sources[source].fetch_assets())

        deduped: dict[str, Asset] = {}
        
        for asset in raw_assets:
            key = asset.hostname.strip().lower()
            
            # If there's no hostname, keep it as an individual asset
            if not key:
                self.assets.append(asset)
                continue

            if key in deduped:
                # Hostname already seen: add source if not already present
                existing = deduped[key]
                if asset.source and asset.source not in existing.source:
                    existing.source.append(asset.source)
            else:
                # First time seeing this hostname
                if asset.source and asset.source not in asset.source:
                    asset.source.append(asset.source)
                deduped[key] = asset

        self.assets.extend(deduped.values())
        #endregion

    def list_assets(self, source: str = "all") -> list[Asset]:
        if source == "all":
            return list(self.assets)
        return [a for a in self.assets if a.source == source]

    def search(self, query: str, source: str = "all") -> list[Asset]:
        return [a for a in self.list_assets(source) if a.matches(query)]

    def stats(self) -> dict[str, int]:
        counts: dict[str, int] = {"total": len(self.assets)}
        for a in self.assets:
            counts[a.source] = counts.get(a.source, 0) + 1
        return counts

    #region Challenge D
    def find_by_ip(self, ip: str) -> list[Asset]:
        """Search assets matching primary ip_addr or local_ip."""
        target_ip = ip.strip()
        results = []
        for a in self.assets:
            if a.ip_addr == target_ip or getattr(a, 'local_ip', None) == target_ip:
                results.append(a)
        return results
    #endregion