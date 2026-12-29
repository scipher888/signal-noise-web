import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e04-disclosure-boycott', 'artifact': 'episode', 'type': 'attribution', 'story': 'Umber Finch', 'quote': "Anthropic's new Umber Finch disclosure amid a developer boycott"}


def check(ctx):
    q = ctx.find('anthropic', r'Having this file on your computer does not mean that the device check ran')
    if q and ctx.find('steinegger', r'Users cancelled subscriptions under the #declaude banner'):
        return ctx.ok('anthropic', q, 'The vendor disclosure addresses Umber Finch, and OfficeChai reports #declaude cancellations.')
    return ctx.need('anthropic', q, 'Need both the disclosure and reporting on the boycott.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
