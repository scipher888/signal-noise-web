import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't08-investigation-scope', 'artifact': 'takeaways', 'type': 'attribution', 'story': 'EIM1 training disclosure', 'quote': 'OpenAI says prompt steering and milder training behaviors remain under investigation'}


def check(ctx):
    return ctx.require('openai', r'We had also observed less pronounced displays of affection and artistic creativity from EIM1 during training', r'We are investigating how these behaviors emerged and to what extent the employee.s custom instructions or the environment they set up amplified them', note='The source investigates amplification, not established prompt steering.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
