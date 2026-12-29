import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e85-ten-percent-risk', 'artifact': 'episode', 'type': 'number', 'story': 'Open versus closed', 'quote': 'ten percent takeover risk estimate'}


def check(ctx):
    q = ctx.find('snowden', r'Christiano put that risk at about 10% over the next year')
    return ctx.fail('snowden', q, 'The numeric qualifier and one-year horizon are missing; the risk refers to AI trying to take over.') if q else ctx.need('snowden', None, 'Need the source estimate and its qualifiers.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
