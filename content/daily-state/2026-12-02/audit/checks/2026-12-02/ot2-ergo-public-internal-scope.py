import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'ot2-ergo-public-internal-scope', 'artifact': 'takeaways', 'type': 'objection', 'story': 'Amazon Ergo', 'quote': None}


def check(ctx):
    q = ctx.find('framing', r'public leaderboard rows alongside internal FMR-Bench runs')
    public = ctx.art_has(r'\b(?:three|3) of (?:four|4) public coding (?:tests|benchmarks)\b')
    internal = ctx.art_has(r'\binternal (?:Amazon |FMR-Bench )?(?:benchmarks?|runs|tests)\b')
    broader = ctx.art_has(r'\ball (?:seven|7)\b|\b(?:four|4) (?:global )?wins\b|\branks first\b')
    if not public or (broader and not internal):
        return ctx.fail('framing', q, 'Scope the Kimi comparison to public tests and disclose internal runs if citing the broader ranking.')
    return ctx.ok('framing', q)


if __name__ == '__main__':
    run_cli(CLAIM, check)
