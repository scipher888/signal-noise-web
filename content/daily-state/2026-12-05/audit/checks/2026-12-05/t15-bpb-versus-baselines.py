import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't15-bpb-versus-baselines', 'artifact': 'takeaways', 'type': 'comparison', 'story': 'Atlantic-CC dataset', 'quote': 'trims best observed bits per byte by 5.3 to 9.1 percent beyond baselines'}


def check(ctx):
    return ctx.require('atlantic', r'(?=.*best observed bits per byte)(?=.*5\.3\s*%?\s*(?:[–-]|to)\s*9\.1\s*%)(?=.*baseline)(?=.*(?:lower|reduc|improv))', note='The supplied source does not report this result or comparison baseline.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
