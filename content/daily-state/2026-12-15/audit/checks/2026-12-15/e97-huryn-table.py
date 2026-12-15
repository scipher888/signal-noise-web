import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e97-huryn-table', 'artifact': 'episode', 'type': 'attribution', 'story': 'DeepSeek Flash', 'quote': "Huryn's table shows GPT-6.3 Astra leads at sixty-four point seven for twenty-seven dollars and sixteen cents while GPT-6.2 Sol nearly matches Flash at three dollars and eighty-nine cents"}


def check(ctx):
    return ctx.require('pawelhuryn', r'GPT-6\.3 Astra \(max\): 64\.7 for \$27\.16\b', r'GPT-6\.2 Sol \(xhigh\): 49 for \$3\.89\b', r'DeepSeek V4\.1 Flash 1214 \(max\): 49 for \$3\.25\b', note='Astra leads the listed scores; Sol ties on score and is $0.64 more expensive.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
