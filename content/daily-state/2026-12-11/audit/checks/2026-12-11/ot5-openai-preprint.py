import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'ot5-openai-preprint', 'artifact': 'takeaways', 'type': 'objection', 'story': 'OpenAI CryoAnalysisBench', 'quote': None}


def check(ctx):
    q = ctx.find('openai', r'Read the preprint')
    return ctx.ok('openai', q) if ctx.art_has(r'\bpreprint\b|not (?:yet )?peer[- ]reviewed') else ctx.fail('openai', q, 'Identify the OpenAI study as a preprint or not yet peer reviewed.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
