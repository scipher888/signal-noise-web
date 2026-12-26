import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e29-release-license', 'artifact': 'episode', 'type': 'attribution', 'story': 'Ling-3.3-flash', 'quote': "Ant Group's inclusionAI open-sourced Ling-3.3-flash on Hugging Face under an MIT license"}


def check(ctx):
    q = ctx.find('framing', r'Ant Group Open-Sources Ling-3\.3-Flash')
    h = ctx.find('ling', r'inclusionAI/Ling-3\.3-flash.*Hugging Face')
    l = ctx.find('ling', r'License:\s*mit\b')
    return ctx.ok('framing', q, 'Model-card evidence: ' + h + ' | ' + l) if q and h and l else ctx.need('framing', q, 'Check ownership, release, hosting, and license.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
