"""SubnetFit — Bittensor miner hardware fit scoring (v0.1 prototype).

Reuses LocalMind's AI Readiness idea: score hardware 0-100 against a
workload profile, explain the bottleneck, recommend the upgrade that
unlocks the most score per dollar. Profiles are archetypes of subnet
miner workloads (inference, training, storage, data, agent/API) —
verify per-subnet minimums on the subnet's own docs before registering.
Stdlib only.
"""
from dataclasses import dataclass, asdict

@dataclass
class Hardware:
    gpu_vram_gb: float = 0
    gpu_tflops: float = 0        # FP16 approx
    ram_gb: float = 16
    cpu_cores: int = 4
    storage_gb: float = 500
    bandwidth_mbps: float = 100
    uptime_pct: float = 95

# archetype: (min, good) per dimension + weight
PROFILES = {
    "inference-llm": {  # e.g. text-generation subnets
        "label": "LLM Inference miner",
        "dims": {"gpu_vram_gb": (16, 48, .35), "gpu_tflops": (30, 150, .25),
                 "ram_gb": (32, 128, .10), "bandwidth_mbps": (100, 1000, .15),
                 "uptime_pct": (95, 99.5, .15)}},
    "training": {
        "label": "Training / fine-tune miner",
        "dims": {"gpu_vram_gb": (40, 80, .40), "gpu_tflops": (150, 900, .30),
                 "ram_gb": (64, 256, .10), "storage_gb": (1000, 8000, .10),
                 "uptime_pct": (95, 99.5, .10)}},
    "storage": {
        "label": "Storage miner",
        "dims": {"storage_gb": (2000, 40000, .40), "bandwidth_mbps": (200, 2000, .30),
                 "ram_gb": (16, 64, .15), "uptime_pct": (97, 99.9, .15)}},
    "data-scraping": {
        "label": "Data / scraping miner",
        "dims": {"bandwidth_mbps": (100, 1000, .35), "ram_gb": (16, 64, .20),
                 "cpu_cores": (4, 16, .20), "storage_gb": (500, 4000, .10),
                 "uptime_pct": (95, 99.5, .15)}},
    "agent-api": {
        "label": "Agent / API miner (CPU-friendly)",
        "dims": {"cpu_cores": (4, 16, .30), "ram_gb": (16, 64, .25),
                 "bandwidth_mbps": (50, 500, .25), "uptime_pct": (95, 99.5, .20)}},
}

def _dim_score(value, lo, hi):
    if value <= 0: return 0.0
    if value < lo: return round(40 * value / lo, 1)          # below minimum: capped
    if value >= hi: return 100.0
    return round(40 + 60 * (value - lo) / (hi - lo), 1)      # minimum = 40, good = 100

def score(hw: Hardware, profile: str) -> dict:
    p = PROFILES[profile]
    dims, total, blockers = {}, 0.0, []
    for name, (lo, hi, w) in p["dims"].items():
        v = getattr(hw, name)
        s = _dim_score(v, lo, hi)
        dims[name] = {"value": v, "min": lo, "good": hi, "score": s, "weight": w}
        total += s * w
        if v < lo: blockers.append(f"{name} {v} < minimum {lo}")
    total = round(total, 1)
    verdict = ("ready" if total >= 70 and not blockers else
               "marginal" if total >= 45 else "not-ready")
    worst = min(dims, key=lambda k: dims[k]["score"])
    return {"profile": profile, "label": p["label"], "score": total,
            "verdict": verdict, "blockers": blockers,
            "bottleneck": worst, "dims": dims}

def rank(hw: Hardware) -> list:
    return sorted((score(hw, p) for p in PROFILES), key=lambda r: -r["score"])

if __name__ == "__main__":
    import argparse, json
    a = argparse.ArgumentParser(description="Score hardware fit for Bittensor subnet miner archetypes")
    for f in Hardware.__dataclass_fields__:
        a.add_argument(f"--{f.replace('_','-')}", type=float, default=None)
    args = a.parse_args()
    hw = Hardware(**{k: v for k, v in vars(args).items() if v is not None})
    print(json.dumps({"hardware": asdict(hw), "ranking": rank(hw)}, indent=2))
