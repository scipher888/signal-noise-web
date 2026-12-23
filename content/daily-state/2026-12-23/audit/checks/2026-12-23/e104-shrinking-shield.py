import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e104-shrinking-shield', 'artifact': 'episode', 'type': 'opinion', 'story': 'METR Anthropic audit', 'quote': 'relying on readable thinking traces is a shrinking shield'}


def check(ctx):
    return ctx.need('metr', ctx.find('metr', r'greatly reduces our confidence that the chain of thought reflects a reasonably complete account'), 'Editorial metaphor about the effectiveness of monitoring.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
