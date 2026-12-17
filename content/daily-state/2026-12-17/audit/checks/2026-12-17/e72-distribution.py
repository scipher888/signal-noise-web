import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e72-distribution', 'artifact': 'episode', 'type': 'attribution', 'story': 'TRACE Act', 'quote': 'decentralized advocates say weights will move over Nostr and BitTorrent'}


def check(ctx):
    q = ctx.find('nostrface', r'pull over nostr \+ bittorrent')
    return ctx.fail('nostrface', q, 'One advocate recommends these channels; the post does not establish a prediction by multiple advocates.') if q else ctx.need('nostrface', None, 'Verify speakers and whether they predict or recommend distribution.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
