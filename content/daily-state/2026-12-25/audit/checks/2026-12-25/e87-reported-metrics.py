import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e87-reported-metrics', 'artifact': 'episode', 'type': 'attribution', 'story': 'OpenAI capability index', 'quote': 'OpenAI says its top score climbed roughly twenty-two points in twenty twenty-six after a nine-point gain in twenty twenty-five, while logged experiments per active experimenter reached two point eight three times the twenty twenty-five baseline and median daily API-valued usage cost fell forty-four percent as token use rose three percent'}


def check(ctx):
    return ctx.require('openai2', r'its highest score rose about 22 points in 2026, after gaining roughly 9 points in 2025', r'Logged experiments per active experimenter reached 2\.83 times the 2025 baseline', r'Median daily usage valued at API list prices fell 44%, while median token use rose 3%', note='The earlier gain was approximate, and the 3% is for median token use.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
