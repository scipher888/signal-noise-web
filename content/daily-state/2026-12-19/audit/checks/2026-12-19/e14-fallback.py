import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e14-fallback', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Anthropic pretraining restrictions', 'quote': 'Blocked requests show a notice and fall back to an earlier model'}


def check(ctx):
    return ctx.support_or_contradict('anthropic', r'visible.*automatically fall back.*for all users', r'Blocked work will fall back to an earlier Claude model automatically in our apps, and API developers can opt in', 'Automatic fallback applies in apps; API developers must opt in.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
