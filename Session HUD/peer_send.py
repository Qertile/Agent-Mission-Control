"""Sends a message to a tab of the AMC on the other computer, over Tailscale or Bluetooth.

    python "Session HUD/peer_send.py" "<tab name>" "<message>"
    python "Session HUD/peer_send.py" "<computer>/<tab name>" "<message>"

The second form goes to a computer in one of this computer's groups (⚙ → Remote Access →
Groups, amc_groups.py), by its name there; the first to the other computer in use.

The message goes to this computer's AMC (Session HUD/inbox/, as amc_send.py), which sends it
over Tailscale to the computer in use in ⚙ → Remote Access ("peer" in
hud-config.json: its address and its remote access token), and over Bluetooth to the paired
computer in use ("bluetooth": {"peer": "<its address>"}) when that is not set or not reached. The
AMC there types it into that tab, waking it first if it is hibernating, headed with who sent
it and the command to answer with. Prints "sent" or what went wrong; the exit code is 0 only
when it was sent.
"""

import sys

import amc_send


def main():
    if len(sys.argv) != 3 or not sys.argv[2].strip():
        print(__doc__.strip().splitlines()[2].strip(), file=sys.stderr)
        return 2
    return amc_send.drop({'to': sys.argv[1], 'text': sys.argv[2], 'bt': True}, wait=200)


if __name__ == '__main__':
    sys.exit(main())
