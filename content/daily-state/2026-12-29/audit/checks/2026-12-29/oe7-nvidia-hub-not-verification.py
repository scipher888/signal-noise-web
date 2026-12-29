import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'oe7-nvidia-hub-not-verification', 'artifact': 'episode', 'type': 'objection', 'story': 'Nvidia rumor', 'quote': None}


def check(ctx):
    q = ctx.find('framing', r'does NOT verify the viral X rumor')
    return ctx.ok('framing', q) if ctx.art_has(r'(?:Hugging Face|official Nvidia (?:hub|page))[^.!?]{0,140}(?:zero confirmation|no confirmation|does not (?:verify|confirm)|doesn.t (?:verify|confirm))') else ctx.fail('framing', q, 'Clarify that Nvidia’s official model hub does not verify the rumored frontier release.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
