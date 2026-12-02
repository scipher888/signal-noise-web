import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'tc01-citation', 'artifact': 'takeaways', 'type': 'citation', 'story': 'takeaway 1', 'quote': None}
URL = 'https://huggingface.co/Amazon-FMR/Ergo'
ALLOWED = ['https://arxiv.org/abs/2611.37942', 'https://aws.amazon.com/products/ergo/', 'https://deepmind.google/models/gemma/cellgemma/', 'https://huggingface.co/Amazon-FMR/Ergo', 'https://huggingface.co/google/cellgemma-e4b', 'https://x.com/GoogleDeepMind/status/2127810443485851867', 'https://x.com/natolambert/status/2127927365929972024', 'https://x.com/nmatt0/status/2127887962679697664', 'https://x.com/ramez/status/2127986763235041293', 'https://x.com/ramez/status/2127999275598749796', 'https://x.com/singularityhack/status/2127851545601404993']


def check(ctx):
    if URL and URL in ALLOWED:
        return ctx.ok(None, None, 'Takeaway 1 cites ' + URL + ', which is listed in the episode sources.json.')
    return ctx.fail(None, None, 'Takeaway 1 cites %s, which is not in the episode sources.json.' % (URL or 'no URL'))


if __name__ == '__main__':
    run_cli(CLAIM, check)
