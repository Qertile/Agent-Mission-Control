"""The old name of peer_send.py (it was Bluetooth only once), kept so commands written with it
still work: python "Session HUD/bt_send.py" "<tab name>" "<message>"."""
import sys

import peer_send

if __name__ == '__main__':
    sys.exit(peer_send.main())
