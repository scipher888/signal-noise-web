import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't06-electricity-direct-water', 'artifact': 'takeaways', 'type': 'number', 'story': 'OpenAI resource use', 'quote': 'a median ChatGPT or Codex query uses 0.33 watt-hours and 0.002 milliliters of direct data-center water'}


def check(ctx):
    return ctx.require('openai', r'water and power it takes to answer a ChatGPT or Codex query', r'Median: 0\.33 watt-hours', r'Water consumed at the data center:', r'Median: 0\.002 milliliters', note='Supported as separate metric medians, not as one observed query.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
