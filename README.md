# SubnetFit — Bittensor Miner Readiness Score
Know which Bittensor subnets your hardware can actually compete on — before
you burn TAO registering. Hardware readiness checker for Bittensor subnet
miners: GPU/VRAM/RAM detection, subnet fit scoring, blockers + bottleneck.
Reuses LocalMind Node engine. v0.2 plan: `docs/v0.2-data-sources.md`;
HackQuest paste-ready draft: `docs/hackquest-submission-draft.md`.
Track: Developer Tools & Infrastructure ($3,000)
Deadline: 2027-01-12, Checkpoint2 prototype by 2026-12-22

## v0.1 prototype (2026-12-18)
- `miner_score.py` CLI + `index.html` browser UI: 5 workload archetypes
  (LLM inference/training/storage/data-scraping/agent-API), 0-100 score,
  blockers + bottleneck. LocalMind Readiness scoring logic reused.
- `test_miner_score.py` 5/5 PASS.
- Run: `python3 miner_score.py --gpu-vram-gb 24 --gpu-tflops 80 --ram-gb 64 --bandwidth-mbps 500`

## Rules verified 2026-12-18
- Entry: https://www.hackquest.io/hackathons/2026-Bittensor-Global-Hackathon
  ($17,000 USDC total; Track2 Tools $3,000: 1st $1,500/2nd $1,000/5x$100)
- Worldwide 18+, teams 1-5, online. Prototype checkpoint Dec 13-22, 2026;
  final submission Jan 11-12, 2027 23:59 UTC+8; winners Jan 19.
- Deliverables: description, open-source GitHub + setup docs, working
  prototype, demo video, GTM pitch. NetUID testnet only for Track 1.
- Payout on-chain USDC within 30 days, KYC/sanctions check -> user KYC +
  USDC address only if win; no wallet needed to build/submit.
- Next: HackQuest register + project (Track 2), public GitHub repo,
  v0.2 real subnet requirement table + TAO burn estimator, demo video.
