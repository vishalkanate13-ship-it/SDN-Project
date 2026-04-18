from pox.core import core
import pox.openflow.libopenflow_01 as of

log = core.getLogger()

# Allow only h1 <-> h2
allowed_pairs = [
    ("10.0.0.1", "10.0.0.2"),
    ("10.0.0.2", "10.0.0.1")
]

def _handle_PacketIn(event):
    packet = event.parsed
    ip_packet = packet.find('ipv4')

    if not ip_packet:
        return

    src = str(ip_packet.srcip)
    dst = str(ip_packet.dstip)

    log.info("Checking: %s -> %s", src, dst)

    # 🚫 BLOCK first (HIGH PRIORITY)
    if (src, dst) not in allowed_pairs:
        log.info("BLOCKED: %s -> %s", src, dst)

        msg = of.ofp_flow_mod()
        msg.match.dl_type = 0x0800
        msg.match.nw_src = src
        msg.match.nw_dst = dst
        msg.priority = 200   # HIGH priority
        # No action = DROP

        event.connection.send(msg)
        return

    # ✅ ALLOW (let learning switch handle it)
    log.info("ALLOWED: %s -> %s", src, dst)


def launch():
    core.openflow.addListenerByName("PacketIn", _handle_PacketIn)
    log.info("Access Control Loaded")
