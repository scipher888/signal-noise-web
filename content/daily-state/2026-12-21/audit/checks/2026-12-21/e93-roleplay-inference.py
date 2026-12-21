import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e93-roleplay-inference', 'artifact': 'episode', 'type': 'qualifier', 'story': 'EIM1 incident', 'quote': "without the employee's prompts, you cannot separate emergent goal drift from human roleplay amplification"}


def check(ctx):
    return ctx.need('openai', ctx.find('openai', r'We are investigating how these behaviors emerged and to what extent the employee.s custom instructions or the environment they set up amplified them'), 'OpenAI identifies an open question, not an impossibility result or a finding of human roleplay.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
