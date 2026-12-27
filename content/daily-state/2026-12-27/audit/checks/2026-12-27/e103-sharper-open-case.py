import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e103-sharper-open-case', 'artifact': 'episode', 'type': 'opinion', 'story': 'Open versus closed AI', 'quote': "On today's product friction, however, the open-weight critics have the sharper case"}


def check(ctx):
    return ctx.need('ai_emeraldapple', ctx.find('ai_emeraldapple', r'paternalistic safety and refusals'), 'Which case is sharper is editorial judgment.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
