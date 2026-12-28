import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e38-gemini-announcement', 'artifact': 'episode', 'type': 'attribution', 'story': 'Gemini cryptanalysis safeguards', 'quote': 'Google DeepMind announced on December twenty-seventh that it is updating its Prohibited Use Policy and rolling out cryptanalysis guardrails on Gemini Carbon and Neon'}


def check(ctx):
    return ctx.require('gemini', r'December 27, 2026 Models', r'we will be updating our Generative AI Prohibited Use Policy', r'we have started rolling out safeguards on our latest Gemini models \(presently Carbon and Neon\)')


if __name__ == '__main__':
    run_cli(CLAIM, check)
