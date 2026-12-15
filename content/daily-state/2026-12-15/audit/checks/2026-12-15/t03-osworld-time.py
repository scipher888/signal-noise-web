import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't03-osworld-time', 'artifact': 'takeaways', 'type': 'number', 'story': 'Skydive rollout', 'quote': 'two-minute OSWorld 2.1 task times on GPT-6.1 Terra'}


def check(ctx):
    return ctx.require('openai', r'we evaluated it on OSWorld 2\.1', r'same model \(GPT[-‑]6\.1 Terra\).*Skydive takes around 2 minutes per task', note='Two minutes is the rounded benchmark result, not an exact time for every task.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
