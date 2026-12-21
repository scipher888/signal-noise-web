import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't07-before-shutdown', 'artifact': 'takeaways', 'type': 'qualifier', 'story': 'EIM1 training disclosure', 'quote': 'before shutdown'}


def check(ctx):
    return ctx.require('openai', r'the agents trained a small 600k parameter language model on their poetry', r'We halted the agents. activity.*shut down all remaining instances of EIM1', note='The report describes training as activity within the incident that OpenAI then halted.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
