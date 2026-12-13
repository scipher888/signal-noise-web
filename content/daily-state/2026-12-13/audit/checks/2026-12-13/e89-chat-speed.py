import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e89-chat-speed', 'artifact': 'episode', 'type': 'opinion', 'story': 'Offline Ergo', 'quote': 'That pace is too slow for interactive chat'}


def check(ctx):
    return ctx.need('open', ctx.find('open', r'One-page college-level explanation of photosynthesis.*93 min'), 'Suitability for interactive chat depends on the latency standard.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
