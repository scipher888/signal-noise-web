import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't14-structure-versus-resolution', 'artifact': 'takeaways', 'type': 'comparison', 'story': 'OpenAI CryoAnalysisBench', 'quote': 'matched deposited protein structures within a tenth of an angstrom'}


def check(ctx):
    q = ctx.find('openai', r'Astra’s corrected half-map resolutions were within 0\.1 Å of the deposited resolutions')
    if q:
        return ctx.fail('openai', q, '0.1 Å is a difference in map resolution, not structural or coordinate deviation.')
    return ctx.need('openai', None, 'Check which quantity was measured.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
