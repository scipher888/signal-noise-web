import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e06-report-release', 'artifact': 'episode', 'type': 'attribution', 'story': 'Report release', 'quote': 'Yesterday, OpenAI published a technical report explaining why those estimates sit so far apart, and where the real resource costs actually hide'}


def check(ctx):
    for alias, pattern in [('openai', r'December 9, 2026'), ('openai2', r'we’ve published a full technical report on the energy, water, and greenhouse gas emissions'), ('openai', r'different studies measure different things'), ('openai', r'indirect use.*?water power plants consume')]:
        if not ctx.find(alias, pattern):
            return ctx.need(alias, None, 'Publication date, publisher, or explanation not established.')
    return ctx.ok('openai2', ctx.find('openai2', r'we’ve published a full technical report'), 'OpenAI’s December 9 companion article explains the measurement differences and indirect costs; yesterday is relative to the December 10 edition.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
