import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't05-electricity-median', 'artifact': 'takeaways', 'type': 'number', 'story': 'OpenAI resource use', 'quote': 'a median ChatGPT or Codex query uses 0.33 watt-hours'}


def check(ctx):
    return ctx.require('openai', r'water and power it takes to answer a ChatGPT or Codex query', r'Median: 0\.33 watt-hours')


if __name__ == '__main__':
    run_cli(CLAIM, check)
