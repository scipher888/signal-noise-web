import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e63-readme-inequalities', 'artifact': 'episode', 'type': 'attribution', 'story': 'BSD preprint', 'quote': 'The readme states the paper proves both rank inequalities separately using earlier OpenAI preprints on symmetric powers and Tate-Shafarevich groups'}


def check(ctx):
    return ctx.require('openai', r'The paper proves both inequalities separately, using results from the papers on symmetric powers and Tate[–-]Shafarevich groups', note='Verifies the README’s description, not the proof.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
