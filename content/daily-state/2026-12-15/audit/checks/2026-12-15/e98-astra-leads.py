import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e98-astra-leads', 'artifact': 'episode', 'type': 'comparison', 'story': 'DeepSeek Flash', 'quote': 'GPT-6.3 Astra leads at sixty-four point seven for twenty-seven dollars and sixteen cents'}


def check(ctx):
    return ctx.require('pawelhuryn', r'GPT-6\.3 Astra \(max\): 64\.7 for \$27\.16\b', r'Fable 5\.2 \(xhigh\): 49 for', r'GPT-6\.2 Sol \(xhigh\): 49 for', r'Flash 1214 \(max\): 49 for', r'Flash 1214 \(high\): 47\.3 for', r'Opus 5\.5 \(max\): 41\.7 for', note='Lead is confined to the listed runs.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
