import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e94-auditor-credit', 'artifact': 'episode', 'type': 'opinion', 'story': 'METR Anthropic audit', 'quote': 'Anthropic genuinely deserves credit for letting external auditors look inside'}


def check(ctx):
    return ctx.need('metr', ctx.find('metr', r'Anthropic provided the access we described as necessary'), 'Access is documented; whether it deserves credit is an opinion.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
