import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e56-advanced-voice', 'artifact': 'episode', 'type': 'qualifier', 'story': 'GPT-Live-1.2', 'quote': 'Replacing the retired Advanced Voice mode'}


def check(ctx):
    return ctx.require('openai', r'These features are no longer powered by Advanced Voice, which we retired earlier this month')


if __name__ == '__main__':
    run_cli(CLAIM, check)
