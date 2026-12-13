import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e94-sunday-signoff', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Daily State of AI', 'quote': 'the Daily State of AI for Sunday'}


def check(ctx):
    return ctx.need('framing', ctx.find('framing', r'/2026-12-13/'), 'Need episode metadata confirming the Sunday edition.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
