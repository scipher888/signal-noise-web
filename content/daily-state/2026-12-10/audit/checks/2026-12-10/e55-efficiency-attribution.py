import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e55-efficiency-attribution', 'artifact': 'episode', 'type': 'attribution', 'story': 'Efficiency gains', 'quote': 'OpenAI reports that between March and July alone, average electricity per query fell twenty-seven percent and direct data-center water dropped forty-nine percent, mostly from software improvements even as the average query used more tokens'}


def check(ctx):
    return ctx.require('openai', r'From March to July, average electricity per query fell 27% and average water at the data center fell 49%, even though the average query used more tokens', r'Most of that came from improvements to our software')


if __name__ == '__main__':
    run_cli(CLAIM, check)
