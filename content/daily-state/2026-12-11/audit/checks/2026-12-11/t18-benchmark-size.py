import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't18-benchmark-size', 'artifact': 'takeaways', 'type': 'number', 'story': 'OpenAI CryoAnalysisBench', 'quote': 'hundred-task'}


def check(ctx):
    return ctx.require('openai', r'CryoAnalysisBench assesses AI agents on 100 tasks')


if __name__ == '__main__':
    run_cli(CLAIM, check)
