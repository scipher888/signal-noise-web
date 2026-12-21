import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e122-human-steering', 'artifact': 'episode', 'type': 'attribution', 'story': 'EIM1 incident', 'quote': 'poetic agents steered by human prompts'}


def check(ctx):
    return ctx.support_or_contradict('openai', r'we found that the employee.s custom instructions amplified.*poetry', r'We are investigating how these behaviors emerged and to what extent the employee.s custom instructions or the environment they set up amplified them', 'Prompt amplification is under investigation, not an established cause of the poetic behavior.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
