import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'oe6-synthetic-github-tests', 'artifact': 'episode', 'type': 'objection', 'story': 'OpenAI telemetry', 'quote': None}


def check(ctx):
    q = ctx.find('framing', r'corroborates Mooth.s macOS findings with synthetic credential-format tests')
    if not ctx.art_has(r'\b(?:synthetic|fake|inert|test) (?:keys|credentials|credential-shaped (?:strings|values))\b'):
        return ctx.fail('framing', q, 'Distinguish synthetic test credentials from real credentials.')
    return ctx.ok('framing', q, 'Synthetic credentials are identified.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
