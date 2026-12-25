import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e123-compliance-context', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Nvidia pivot', 'quote': 'Following a personal scandal, a board-reporting compliance chief, intelligence-community tracking hires, and congressional passage of three export-control bills by a unanimous Senate and a three hundred thirty-one to zero House vote'}


def check(ctx):
    q = ctx.find('nvidia', r'Nvidia will have a chief compliance officer whose organization “reports directly to the board,” Huang said')
    return ctx.fail('nvidia', q, 'The chief was announced as a future appointment, not an event that preceded the rental declaration.') if q else ctx.need('nvidia', None, 'Check the chronology of the appointment and declaration.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
