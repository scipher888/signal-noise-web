import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't13-team-gaia', 'artifact': 'takeaways', 'type': 'attribution', 'story': "PewDiePie's Ajax-9B release", 'quote': "reporting a GAIA jump from 26.2% to 54.7% in his team's self-reported benchmarks"}


def check(ctx):
    q = ctx.find('pewdiepie2', r'26\.2 → 54\.7%')
    return ctx.ok('pewdiepie2', q, 'Scan framing identifies this as author-reported and not independently replicated.') if q and ctx.find('pewdiepie2', r'GAIA score, from the untuned base in the stock OpenClaw harness to Ajax') and ctx.find('framing', r'Author-reported benchmark breakdown; not independently replicated') else ctx.need('pewdiepie2', q, 'Need the GAIA metric, both endpoints, and team attribution.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
