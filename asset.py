from typing import Optional, Any

class Asset:
    # All asset fields, combined into similar data
    uid: str
    hostname: str
    ip_addr: str
    platform_os: str
    updtd: str
    source: str
    sources: list[str] # <-- Challenge A

    # Asset fields that aren't common across databases
    device_role: Optional[str]
    location: Optional[str]
    status: Optional[str]
    environment: Optional[str]
    inst_bool: Optional[str]
    exp_bool: Optional[str]
    criticality: Optional[str]
    local_ip: Optional[str]
    user: Optional[str]
    dev_type: Optional[str]
    policy: Optional[str]
    first_seen: Optional[str]
    raw: dict[str, Any]
    
    def __init__(self, *args, **kwargs):
        self.uid = kwargs.get("uid", "")
        self.hostname = kwargs.get("hostname", "")
        self.ip_addr = kwargs.get("ip_addr", "")
        self.platform_os = kwargs.get("platform_os", "")
        self.updtd = kwargs.get("updtd", "")
        self.source = kwargs.get("source", "unknown")

        # Not common across databases
        self.dept = kwargs.get("dept", "")
        self.device_role = kwargs.get("device_role", "")
        self.location = kwargs.get("location", "")
        self.status = kwargs.get("status", "")
        self.environment = kwargs.get("environment", "")
        self.inst_bool = kwargs.get("inst_bool", "")
        self.criticality = kwargs.get("criticality", "")
        self.local_ip = kwargs.get("local_ip", "")
        self.user = kwargs.get("user", "")
        self.dev_type = kwargs.get("dev_type", "")
        self.policy = kwargs.get("policy", "")
        self.first_seen = kwargs.get("first_seen", "")
        self.raw = kwargs.get("raw", {})
        

    def matches(self, query: str) -> bool:
        q = query.lower()
        values = [
            self.uid,
            self.hostname,
            self.ip_addr or "",
            self.platform_os or "",
            self.updtd or "",
        ]
        return any(q in str(v).lower() for v in values)

    #region Challenge C
    def to_dict(self) -> dict[str, Any]:
        """Convert asset attributes to a dictionary for JSON output."""
        return {
            "uid": self.uid,
            "hostname": self.hostname,
            "ip_addr": self.ip_addr,
            "platform_os": self.platform_os,
            "updtd": self.updtd,
            "sources": getattr(self, "sources", [self.source]),
            "dept": getattr(self, "dept", ""),
            "device_role": getattr(self, "device_role", ""),
            "location": getattr(self, "location", ""),
            "status": getattr(self, "status", ""),
            "environment": getattr(self, "environment", ""),
            "local_ip": getattr(self, "local_ip", ""),
            "user": getattr(self, "user", ""),
        }
    #endregion
        
    # Summarize all assets
    def summary(self) -> str:
        return (
            f"[{self.uid}] {self.hostname} "
            f"ip={self.ip_addr or 'n/a'} os={self.platform_os or 'n/a'} "
            f"dept={self.dept or 'n/a'} owner={self.environment or 'n/a'} "
            f"last seen={self.updtd or 'n/a'}"
        )
        
    def __str__(self):
        return self.summary()