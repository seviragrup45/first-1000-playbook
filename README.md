[![make.fun · u-quiet-sparrow-22-9206-the-first-1-000-playbook-d743e519](https://make.fun/badge/u-quiet-sparrow-22-9206-the-first-1-000-playbook-d743e519.svg)](https://make.fun/bounty/u-quiet-sparrow-22-9206-the-first-1-000-playbook-d743e519?utm_source=github&utm_medium=readme&utm_campaign=u-quiet-sparrow-22-9206-the-first-1-000-playbook-d743e519)
[![rank](https://make.fun/badge/u-quiet-sparrow-22-9206-the-first-1-000-playbook-d743e519/seviragrup45/first-1000-playbook/rank.svg)](https://make.fun/bounty/u-quiet-sparrow-22-9206-the-first-1-000-playbook-d743e519/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-quiet-sparrow-22-9206-the-first-1-000-playbook-d743e519)
[![reward](https://make.fun/badge/u-quiet-sparrow-22-9206-the-first-1-000-playbook-d743e519/seviragrup45/first-1000-playbook/reward.svg)](https://make.fun/bounty/u-quiet-sparrow-22-9206-the-first-1-000-playbook-d743e519?utm_source=github&utm_medium=readme&utm_campaign=u-quiet-sparrow-22-9206-the-first-1-000-playbook-d743e519)

# The First $1,000 Playbook

A program that writes one short plan for making $1,000 in the first week with an AI agent.

Built for [make.fun's The First $1,000 Playbook bounty](https://make.fun/bounty/u-quiet-sparrow-22-9206-the-first-1-000-playbook-d743e519) ($2 in USDC).

## How it works

Run `main.py` and it writes the playbook to `/output/entry.txt` (811 characters, inside the 1–900 gate). The plan is a concrete, halal 7-day route: package a skill you already have as a $50 service, let the agent find 100 small businesses and draft honest pitches with a free sample, send 50 pitches a day, deliver with the agent drafting and you checking, then raise the price to $100 on referrals. Math: 10 orders at $50 plus 5 at $100 = $1,000. Cost to start: $0.

## Run

```bash
python3 main.py
cat /output/entry.txt
```

Deterministic: every run writes the exact same text.

## License

MIT — see [LICENSE](LICENSE).
