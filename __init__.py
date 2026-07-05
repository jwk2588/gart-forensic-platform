"""
GART Forensic Accounting & Legal Analysis Platform v1.0

Repurposed from GART v5.0 Quantum Synthesizer -- a 13-agent AI swarm
for legal-forensic accounting, SEC financial reporting, and
corporate governance analysis.

Total: 20 Python files, 32,166 lines of production-ready code
"""

__version__ = "1.0.0"
__author__ = "GART Team"
__all__ = [
    "ForensicSwarmOrchestrator",
    "WolfAgent", "TigerAgent", "HivemindAgent",
    "AlphaAgent", "BravoAgent", "CharlieAgent",
    "DeltaAgent", "EchoAgent",
    "OscarAgent", "PapaAgent", "QuebecAgent",
    "EvidenceRegistry", "TierProtocol",
    "RegulatorSafeConverter", "ChronologyAtlas",
    "MaterialityFramework", "RedTeam",
    "LitigationSurvivabilityAnalyzer",
]

def __getattr__(name):
    if name == "ForensicSwarmOrchestrator":
        from .swarm_orchestrator import ForensicSwarmOrchestrator
        return ForensicSwarmOrchestrator
    elif name == "WolfAgent":
        from .agents.wolf import WolfAgent
        return WolfAgent
    elif name == "TigerAgent":
        from .agents.tiger import TigerAgent
        return TigerAgent
    elif name == "HivemindAgent":
        from .agents.hivemind import HivemindAgent
        return HivemindAgent
    elif name == "AlphaAgent":
        from .agents.alpha import AlphaAgent
        return AlphaAgent
    elif name == "BravoAgent":
        from .agents.bravo import BravoAgent
        return BravoAgent
    elif name == "CharlieAgent":
        from .agents.charlie import CharlieAgent
        return CharlieAgent
    elif name == "DeltaAgent":
        from .agents.delta import DeltaAgent
        return DeltaAgent
    elif name == "EchoAgent":
        from .agents.echo import EchoAgent
        return EchoAgent
    elif name == "OscarAgent":
        from .agents.oscar import OscarAgent
        return OscarAgent
    elif name == "PapaAgent":
        from .agents.papa import PapaAgent
        return PapaAgent
    elif name == "QuebecAgent":
        from .agents.quebec import QuebecAgent
        return QuebecAgent
    elif name == "EvidenceRegistry":
        from .evidence_registry import EvidenceRegistry
        return EvidenceRegistry
    elif name == "TierProtocol":
        from .tier_protocol import TierProtocol
        return TierProtocol
    elif name == "RegulatorSafeConverter":
        from .regulator_safe_converter import RegulatorSafeConverter
        return RegulatorSafeConverter
    elif name == "ChronologyAtlas":
        from .chronology_atlas import ChronologyAtlas
        return ChronologyAtlas
    elif name == "MaterialityFramework":
        from .materiality_framework import MaterialityFramework
        return MaterialityFramework
    elif name == "RedTeam":
        from .red_team import RedTeam
        return RedTeam
    elif name == "LitigationSurvivabilityAnalyzer":
        from .litigation_survivability import LitigationSurvivabilityAnalyzer
        return LitigationSurvivabilityAnalyzer
    raise AttributeError(f"module '{__name__}' has no attribute '{name}'")
