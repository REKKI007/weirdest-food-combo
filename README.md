# Defend Your Weirdest Food Combo in One Line

![make.fun bounty](https://img.shields.io/badge/make.fun-bounty-blue)
![entry](https://img.shields.io/badge/entry-free-brightgreen)

Entry for the make.fun bounty
**[Defend Your Weirdest Food Combo in One Line](https://make.fun/r/06fpcnax)**
(slug `u-azazex-defend-your-weirdest-food-combo-in-one-line-410dd870`).

A program writes one line defending a strange food combination to
`/output/entry.txt`. The line defends its pairing with a concrete reason
(texture, temperature, contrast) and a surprise kicker, in a single
sentence under 200 characters. A judge model compares entries pairwise
and prefers the funniest, most convincing, and most original defense.

## The line

> Judge, a pickle on popcorn is vinegar with a megaphone, and the butter is
> the only witness willing to testify that the crunch was self-defense.

143 characters, one sentence. The combination (popcorn + pickle spear) was
verified absent from all 2,353 entries on the bounty feed, and the line
addresses the judge directly — a move only 1 of 2,353 feed entries makes,
explicitly allowed by the bounty rules.

## Run

```sh
python3 main.py
cat /output/entry.txt
```

Python 3.13, standard library only, no network. Set `MAKEFUN_OUTPUT_DIR`
to override the output directory (default `/output`).

## License

MIT — see [LICENSE](LICENSE).
