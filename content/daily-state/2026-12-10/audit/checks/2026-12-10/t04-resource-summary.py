import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't04-resource-summary', 'artifact': 'takeaways', 'type': 'attribution', 'story': 'OpenAI resource use', 'quote': 'OpenAI reports a median ChatGPT or Codex query uses 0.33 watt-hours and 0.002 milliliters of direct data-center water, while indirect U.S. power-plant water is 0.91 milliliters at the median and heavy jobs pull average electricity to 2.9 watt-hours'}


def check(ctx):
    return ctx.require('openai', r'water and power it takes to answer a ChatGPT or Codex query', r'Median: 0\.33 watt-hours', r'Water consumed at the data center:', r'Median: 0\.002 milliliters', r'Water consumed to generate electricity \(U\.S\. sites only\)', r'Median: 0\.91 milliliters', r'Average: 2\.9 watt-hours', r'The median and average electricity numbers are far apart because a small share of long, demanding jobs', note='These are separate medians, not necessarily measurements from one request.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
