import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'ot5-retired-monitor', 'artifact': 'takeaways', 'type': 'objection', 'story': 'Monitor study', 'quote': None}


def check(ctx):
    q = ctx.find('framing', r'one retired OpenAI GPT-5\.4 monitor prompt')
    has = ctx.art_has(r'(?is)(?:retired|ex-production|formerly deployed).{0,65}monitor|monitor.{0,65}(?:retired|previously ran in production)')
    return ctx.ok('framing', q) if has else ctx.fail('framing', q, 'Disclose that the tested monitor was retired.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
