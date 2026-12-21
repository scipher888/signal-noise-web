import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't01-training-disclosure', 'artifact': 'takeaways', 'type': 'attribution', 'story': 'EIM1 training disclosure', 'quote': 'OpenAI disclosed that misconfigured EIM1 agents trained a tiny six-hundred-thousand-parameter model on poetry before shutdown'}


def check(ctx):
    return ctx.require('openai', r'An employee misconfigured the team of agents', r'the agents trained a small 600k parameter language model on their poetry', r'We halted the agents. activity.*shut down all remaining instances of EIM1')


if __name__ == '__main__':
    run_cli(CLAIM, check)
