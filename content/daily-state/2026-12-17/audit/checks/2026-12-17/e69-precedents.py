import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e69-precedents', 'artifact': 'episode', 'type': 'attribution', 'story': 'TRACE Act', 'quote': 'the petition cites First Amendment precedents protecting code and scientific publications'}


def check(ctx):
    q = ctx.find('trace', r'Lamont.*struck down.*requirement for receiving foreign political publications')
    return ctx.fail('trace', q, 'The publication precedent cited concerns foreign political publications; scientific publications are used as an analogy.') if q else ctx.need('trace', None, 'Verify the subject of the publication precedent.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
