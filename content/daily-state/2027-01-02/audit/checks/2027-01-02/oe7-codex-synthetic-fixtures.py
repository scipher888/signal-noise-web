import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'oe7-codex-synthetic-fixtures', 'artifact': 'episode', 'type': 'objection', 'story': 'Closed AI harnesses', 'quote': None}


def check(ctx):
    q = ctx.find('framing', r'on GitHub using synthetic fixtures')
    return ctx.ok('framing', q) if ctx.art_has(r'(?:Codex|jimmykane|diff uploads?).{0,200}(?:synthetic (?:fixtures|files|values|credentials)|inert (?:test )?(?:keys|credentials))') else ctx.fail('framing', q, 'State that the Codex test used synthetic material.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
