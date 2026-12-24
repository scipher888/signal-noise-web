import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e43-creative-leap', 'artifact': 'episode', 'type': 'opinion', 'story': 'GPT-Ada showcase', 'quote': 'Supporters view editable 3D scene control as a major creative leap'}


def check(ctx):
    return ctx.need('openai', ctx.find('openai', r'artists can edit each of these elements independently'), 'Editable control is documented; magnitude and supporter consensus are judgments.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
