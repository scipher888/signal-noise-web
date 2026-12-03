import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e49-ceo-warning', 'artifact': 'episode', 'type': 'attribution', 'story': 'Reaction on X', 'quote': "Cloudflare's chief came back with a sober reversal, warning engineers not to ignore or underestimate the news while confirming he could not share details yet"}


def check(ctx):
    return ctx.need('binji_x', ctx.find('binji_x', r'Cloudflare CEO came back and said do not ignore this, do not underestimate it.*we can.t give you all the details yet'), 'The warning and limits on disclosure are reported; an engineers-only audience and the characterization as a reversal are not established.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
