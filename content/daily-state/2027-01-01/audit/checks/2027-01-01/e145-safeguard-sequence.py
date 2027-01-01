import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e145-safeguard-sequence', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Anthropic privacy', 'quote': 'safeguards appear quietly only after outsiders inspect the disk'}


def check(ctx):
    q = ctx.find('spacexsi2', r'inspecting Dec 30 Claude Desktop code revealed a titleCarriesUserContent safeguard not clearly present during Bellamy.s Sept 11 beacon')
    return ctx.fail('spacexsi2', q, 'Observation dates do not establish when or how the safeguard was introduced.') if q else ctx.need('spacexsi2', None, 'Verify safeguard history.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
