import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'ot3-secondary-study-details', 'artifact': 'takeaways', 'type': 'objection', 'story': 'Monitor study', 'quote': None}


def check(ctx):
    q = ctx.find('framing', r'Secondary coverage detailing proxy-monitor models')
    if not ctx.art_has(r'(?i)GPT-5\.6 (?:Luna|Sol)|(?:5,?500|21,?800) (?:training )?runs|proxy monitors? (?:including|such as) Qwen'): return ctx.ok('framing', q, 'No secondary-only proxy identity or run count invoked.')
    has = ctx.art_has(r'(?is)(?:The Decoder|secondary (?:coverage|reporting)).{0,150}(?:proxy|Luna|Sol\b|run counts|training runs)|(?:proxy models|run counts).{0,100}(?:The Decoder|secondary coverage)')
    return ctx.ok('framing', q) if has else ctx.fail('framing', q, 'Attribute detailed proxy identities or run counts to secondary coverage.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
