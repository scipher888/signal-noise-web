import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'oe6-podcast-strategy-caveat', 'artifact': 'episode', 'type': 'objection', 'story': 'AI geopolitics', 'quote': None}


def check(ctx):
    q = ctx.find('framing', r'forecasts and strategic claims remain unverified opinions')
    if not ctx.art_has(r'(?is)(?:treaty|treaties|strategic claims|US[-– ]China|zero.sum).{0,300}(?:unverified (?:opinions|judgments|claims)|(?:their|the researchers.) (?:view|opinion|judgment)|(?:speculative|subjective) (?:claims|judgments)|not (?:verified|established) facts)'):
        return ctx.fail('framing', q, 'Mark the researchers’ strategic claims as judgments rather than established consequences.')
    return ctx.ok('framing', q)


if __name__ == '__main__':
    run_cli(CLAIM, check)
