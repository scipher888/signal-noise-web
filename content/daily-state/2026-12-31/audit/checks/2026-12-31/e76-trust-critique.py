import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e76-trust-critique', 'artifact': 'episode', 'type': 'attribution', 'story': 'Claude telemetry', 'quote': 'Critics argue covert tracking and uneven rules break trust'}


def check(ctx):
    return ctx.need('layton_gott', ctx.find('layton_gott', r'between the whole spyware situation'), 'The sources give individual criticisms; whether this is a fair synthesis of critics’ trust argument requires judgment.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
