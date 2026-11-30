import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't08-rebuild-state', 'artifact': 'takeaways', 'type': 'comparison', 'story': 'Bottega', 'quote': 'by rebuilding state from app windows instead of compacting chat'}


def check(ctx):
    s = ctx.find('bottega', r'each app.s window drawn from that state')
    return ctx.fail('bottega', s, 'Direction reversed: app state persists; the screen is rebuilt from it, not state from windows.') if s else ctx.require('bottega', r'state (?:is )?rebuilt from (?:app )?windows')


if __name__ == '__main__':
    run_cli(CLAIM, check)
