import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e01-bare-terminal', 'artifact': 'episode', 'type': 'comparison', 'story': 'Freehand', 'quote': 'Give a frontier coding model a bare terminal and let it delete its own stale notes, and it outperforms the elaborate twenty-tool agent harnesses built by its own creators.'}


def check(ctx):
    q = ctx.find('freehand', r'Gemini CLI enables 16 built-in tools')
    if q:
        return ctx.fail('freehand', q, 'The tool count is not twenty across rivals, and the experiment compares complete harnesses, not just terminal access and note deletion.')
    return ctx.need('freehand', None, 'Verify the tool inventories and intervention scope.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
