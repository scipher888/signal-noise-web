import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e01-engine-mount', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Opening', 'quote': 'If an engine mount snaps during a frontal collision, the engine can break loose, slam into the firewall, and change how the entire cabin crumples.'}


def check(ctx):
    q = ctx.find('mistral', r'If an engine mount fails.*break loose and push into the firewall, changing how the cabin deforms')
    return ctx.fail('mistral', q, 'Push into the firewall and change cabin deformation do not establish slamming or whole-cabin crumpling.') if q else ctx.need('mistral', None, 'Verify the mechanical example.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
