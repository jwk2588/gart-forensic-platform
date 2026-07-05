# GART Forensic Accounting & Legal Analysis Platform v1.0

**Repurposed from GART v5.0 Quantum Synthesizer** — A 13-agent AI swarm for legal-forensic accounting, SEC financial reporting, and corporate governance analysis.

> Built for the DraftKings forensic accounting investigation covering Crown monetary value, CFTC violations, VIE consolidation, ASC 606 failures, BDO audit failures, SOX false attestations, Calendar-Bleed Engine, and NJ Spigot Stub.

---

## Architecture

### 13-Agent Swarm

The platform inherits GART v5.0's mediator-pattern swarm architecture with 13 specialized agents:

```
+---------------------------------------------------------+
|           ForensicSwarmOrchestrator (Mediator)           |
|  +----------+ +----------+ +----------+ +----------+  |
|  | Inception | | Kill Shot| | Agent    | | Task     |  |
|  | Protocol  | | Analyzer | | Registry | | Router   |  |
|  +----------+ +----------+ +----------+ +----------+  |
+---------------------------------------------------------+
       |      |      |      |      |      |      |
   +---+   +--+   +--+   +--+   +--+   +--+   +--+
   v       v      v      v      v      v       v
  WOLF   TIGER  HIVE  ALPHA BRAVO CHARLIE DELTA
(Litigation)(Acctg)(Synth)(Legal)(Ledger)(Reg)(Docs)
   +       +      +      +      +      +      +
  ECHO   OSCAR  PAPA  QUEBEC FOXTRT  GOLF
(Sim)   (ASC606)(SOX) (State) (QA) (Coord)
```

### Agent Roster

| # | Agent | Role | File | Lines |
|---|-------|------|------|------:|
| 1 | **WOLF** | Litigation strategy, kill-shot identification | `agents/wolf.py` | 1,864 |
| 2 | **TIGER** | Forensic accounting (ASC 606/810/815/830) | `agents/tiger.py` | 1,932 |
| 3 | **HIVEMIND** | Cross-agent synthesis, contradiction detection | `agents/hivemind.py` | 1,609 |
| 4 | **ALPHA** | Legal research, case law, motion drafting | `agents/alpha.py` | 1,432 |
| 5 | **BRAVO** | Shadow ledger tracing, breakage analysis | `agents/bravo.py` | 1,417 |
| 6 | **CHARLIE** | Regulatory scanning (SEC, CFTC, MGCB) | `agents/charlie.py` | 1,703 |
| 7 | **DELTA** | Document ingestion, evidence registry | `agents/delta.py` | 2,237 |
| 8 | **ECHO** | Monte Carlo simulation, moat score | `agents/echo.py` | 1,784 |
| 9 | **OSCAR** | ASC 606 expansion, material-right analysis | `agents/oscar.py` | 1,652 |
| 10 | **PAPA** | Internal-control analysis, SOX/ICFR | `agents/papa.py` | 1,721 |
| 11 | **QUEBEC** | State asymmetry, chronology reconstruction | `agents/quebec.py` | 1,531 |

### Infrastructure Modules

| Module | File | Lines | Purpose |
|--------|------|------:|---------|
| **Swarm Orchestrator** | `swarm_orchestrator.py` | 2,746 | 13-agent orchestration with inception protocol |
| **Evidence Registry** | `evidence_registry.py` | 1,972 | EV-### system, chain of custody, FRE admissibility |
| **Tier Protocol** | `tier_protocol.py` | 1,160 | T1/T2/T3 confidence classification |
| **Regulator-Safe Converter** | `regulator_safe_converter.py` | 1,398 | 500+ enforcement-to-review term mappings |
| **Chronology Atlas** | `chronology_atlas.py` | 1,545 | Timeline reconstruction with dependencies |
| **Materiality Framework** | `materiality_framework.py` | 1,316 | Quantitative + qualitative materiality (SAB 99) |
| **Red Team** | `red_team.py` | 1,306 | Adversarial vulnerability review |
| **Litigation Survivability** | `litigation_survivability.py` | 1,407 | Iqbal/Twombly, discovery resistance, FRE |

**Total: 20 Python files, 32,166 lines of production-ready code**

---

## Key Capabilities

### 1. Inception Protocol (Cross-Agent Reasoning)

Agent-A can modify Agent-B's reasoning process through controlled meta-prompt injection:

```python
inception_result = await orchestrator.dispatch_inception(
    source_agent="WOLF",
    target_agent="TIGER",
    critique="Re-evaluate breakage assumption under ASC 606-10-55-46"
)
```

### 2. Game Genie Cheat Codes

| Code | Effect |
|------|--------|
| `GC_WOLF_PREDATOR` | Extreme adversarial stance -- simulates DK's best defense |
| `GC_TIGER_DEEPSCAN` | Extended analysis across 5 additional FASB codifications |
| `GC_HIVEMIND_CONVERGENCE` | Full-corpus cross-check; downgrades Queen Score on inconsistency |
| `GC_SWARM_OVERCLOCK` | Doubles parallel execution threads |
| `GC_ECHO_OMEGA` | 10,000 adversarial simulations producing Monte Carlo risk map |

### 3. Evidence Tier Protocol (T1/T2/T3)

| Tier | Confidence | Basis | Human Override |
|------|-----------|-------|---------------|
| **T1** | >= 0.75 | Confirmed, publicly verifiable | Not required |
| **T2** | >= 0.50 | Likely, inference-based | Recommended |
| **T3** | < 0.50 | Theoretical, framework sound | Required |

### 4. Regulator-Safe Language Converter

| Enforcement Term | Review-Ready Term |
|-----------------|-------------------|
| "fraud" | "accounting irregularity" |
| "consciousness of guilt" | "indicator of knowledge" |
| "false attestation" | "certification with potential deficiency" |
| "kill shot" | "high-confidence finding" |
| "scheme" | "practice" |

---

## Quick Start

```python
from forensic_platform import ForensicSwarmOrchestrator

orchestrator = ForensicSwarmOrchestrator()
orchestrator.bootstrap_all_agents()

kill_shots = await orchestrator.run_kill_shot_analysis(target="DraftKings")
for ks in kill_shots:
    print(f"{ks.category}: {ks.name} (score: {ks.score:.2f})")
```

---

## Research Foundation

- **FASB Proposed ASU 2024-XX** -- VIE accounting acquirer determination
- **PCC Public Meeting Memo No. 7** -- Variable Interest Entities (March 2025)
- **82+ uploaded documents** in DraftKings investigation corpus
- **66 evidence items** catalogued (EV-318 through EV-383)
- **47 Tier 1 findings** across 9 legal theories
- **14 Silver Bullets** identified

---

## Classification

Internal Working System -- Attorney Work Product -- FRE 408 Protected
