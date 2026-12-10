import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e16-median-electricity', 'artifact': 'episode', 'type': 'number', 'story': 'Median query', 'quote': 'ChatGPT or Codex takes zero point three three watt-hours of electricity'}


def check(ctx):
    return ctx.require('openai', r'water and power it takes to answer a ChatGPT or Codex query', r'Median: 0\.33 watt-hours')


if __name__ == '__main__':
    run_cli(CLAIM, check)
