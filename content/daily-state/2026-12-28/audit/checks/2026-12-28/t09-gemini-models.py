import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't09-gemini-models', 'artifact': 'takeaways', 'type': 'attribution', 'story': 'Gemini cryptanalysis guardrails', 'quote': 'Google DeepMind added cryptanalysis guardrails to Gemini Carbon and Neon'}


def check(ctx):
    return ctx.require('gemini', r'we have started rolling out safeguards on our latest Gemini models \(presently Carbon and Neon\)', note='Rollout had started; this does not establish completion.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
