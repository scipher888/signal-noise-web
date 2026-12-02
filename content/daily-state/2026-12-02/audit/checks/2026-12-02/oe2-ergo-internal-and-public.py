import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'oe2-ergo-internal-and-public', 'artifact': 'episode', 'type': 'objection', 'story': 'Ergo', 'quote': None}


def check(ctx):
    q = ctx.find('framing', r'public leaderboard rows alongside internal FMR-Bench runs')
    if not ctx.art_has(r'\b(?:three|3) internal Amazon benchmarks\b|\binternal (?:Amazon |FMR-Bench )?(?:benchmarks?|runs|tests)\b') or not ctx.art_has(r'\bpublic (?:coding )?(?:benchmarks?|tests|leaderboard rows)\b|\bFrontierSWE v2\b'):
        return ctx.fail('framing', q, 'Distinguish Amazon’s internal runs from public benchmark evidence.')
    return ctx.ok('framing', q)


if __name__ == '__main__':
    run_cli(CLAIM, check)
